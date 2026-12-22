"""Renderização direta de questões dos cadernos oficiais.

Os PDFs continuam sendo a fonte de verdade. Este módulo baixa somente URLs
cadastradas no catálogo, mantém cópia temporária e entrega um recorte PNG da
questão. O recorte preserva figuras, fórmulas, tabelas e diagramação da banca.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from functools import lru_cache

import hashlib
import os
import re
import tempfile
import threading
from pathlib import Path

import pymupdf as fitz
import requests

_CACHE = Path(tempfile.gettempdir()) / "estuda_official_papers"
_LOCK = threading.Lock()
_MAX_PDF_BYTES = 40 * 1024 * 1024
_ACCESS_NUMBER = re.compile(r"^\s*Quest(?:ã|a)o\s*(\d{1,3})\b", re.I)
_ITEM_NUMBER = re.compile(r"^\s*(\d{1,3})(?:\s|[.)]|$)")


class QuestionRenderError(RuntimeError):
    pass


def _paper_path(url: str) -> Path:
    digest = hashlib.sha256(url.encode("utf-8")).hexdigest()
    return _CACHE / f"{digest}.pdf"


def _download_pdf(url: str) -> Path:
    path = _paper_path(url)
    if path.exists() and path.stat().st_size > 1000:
        return path
    with _LOCK:
        if path.exists() and path.stat().st_size > 1000:
            return path
        _CACHE.mkdir(parents=True, exist_ok=True)
        try:
            response = requests.get(
                url,
                timeout=(8, 35),
                headers={"User-Agent": "Estuda/2.2 (+leitor de provas oficiais)"},
                stream=True,
            )
            response.raise_for_status()
            content_type = response.headers.get("content-type", "").lower()
            if "pdf" not in content_type and not url.lower().endswith(".pdf"):
                raise QuestionRenderError("A fonte oficial não retornou um PDF.")
            temporary = path.with_suffix(".part")
            size = 0
            with temporary.open("wb") as output:
                for chunk in response.iter_content(128 * 1024):
                    if not chunk:
                        continue
                    size += len(chunk)
                    if size > _MAX_PDF_BYTES:
                        raise QuestionRenderError("O caderno excede o limite de segurança.")
                    output.write(chunk)
            if size < 1000:
                raise QuestionRenderError("O caderno oficial retornou vazio.")
            os.replace(temporary, path)
        except (requests.RequestException, OSError) as exc:
            raise QuestionRenderError("Não foi possível carregar o caderno oficial agora.") from exc
        finally:
            partial = path.with_suffix(".part")
            if partial.exists():
                partial.unlink(missing_ok=True)
    return path


@dataclass(frozen=True)
class Marker:
    number: int
    page: int
    box: fitz.Rect
    font: str


def _lines(page):
    for block in page.get_text("dict", flags=fitz.TEXTFLAGS_TEXT).get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            spans = line.get("spans", [])
            if spans:
                text = " ".join(span.get("text", "") for span in spans).strip()
                if text:
                    yield text, fitz.Rect(line["bbox"]), spans[0].get("font", "")


def build_question_index(document, first_number, last_number, paper_format="auto"):
    """Só aceita uma sequência integral e inequívoca de cabeçalhos do caderno."""
    if paper_format == "auto":
        paper_format = "access" if any(
            _ACCESS_NUMBER.match(text)
            for page in document for text, _, _ in _lines(page)
        ) else "generic"
    markers = []
    for page_number, page in enumerate(document):
        candidates = []
        for text, box, font in _lines(page):
            match = (_ACCESS_NUMBER if paper_format == "access" else _ITEM_NUMBER).match(text)
            if not match or not first_number <= int(match.group(1)) <= last_number:
                continue
            if box.y0 < 25 or box.y0 > page.rect.height - 35:
                continue
            if paper_format == "cebraspe":
                # Os números dos itens ficam na margem de cada coluna.
                x = box.x0 * 595 / page.rect.width
                if min(abs(x - 28), abs(x - 303)) >= 3:
                    continue
            candidates.append(Marker(int(match.group(1)), page_number, box, font))
        if paper_format == "cebraspe" and candidates:
            # Números no texto de matemática podem começar na mesma margem.
            # A fonte dos marcadores, distinta da fonte do enunciado, é dominante.
            counts = Counter(marker.font for marker in candidates)
            dominant = counts.most_common(1)[0][0]
            candidates = [marker for marker in candidates if marker.font == dominant]
        markers.extend(candidates)
    columns = paper_format == "cebraspe" or (
        paper_format == "access" and any(
            marker.box.x0 >= document[marker.page].rect.width / 2 for marker in markers
        )
    )
    markers.sort(key=lambda marker: (marker.page,
        int(columns and marker.box.x0 >= document[marker.page].rect.width / 2),
        marker.box.y0))
    if [marker.number for marker in markers] != list(range(first_number, last_number + 1)):
        raise QuestionRenderError(
            "Não foi possível identificar com segurança a sequência de questões deste caderno."
        )
    return tuple(markers), columns


@lru_cache(maxsize=24)
def _cached_index(path, modified_ns, first_number, last_number, paper_format):
    with fitz.open(path) as document:
        return build_question_index(document, first_number, last_number, paper_format)


def _question_clip(page, marker, next_marker, columns):
    midpoint = page.rect.width / 2
    right_column = columns and marker.box.x0 >= midpoint
    if columns:
        left, right = (midpoint + 1, page.rect.width - 12) if right_column else (12, midpoint - 1)
    else:
        left, right = 12, page.rect.width - 12
    top = max(0, marker.box.y0 - 3)
    same_column = next_marker is not None and next_marker.page == marker.page and (
        not columns or (next_marker.box.x0 >= midpoint) == right_column
    )
    if same_column:
        bottom = max(marker.box.y1 + 1, next_marker.box.y0 - 1)
    else:
        # O último item da coluna pode conter figuras ou alternativas até o rodapé.
        bottom = max(marker.box.y1 + 2, page.rect.height - 18)
    return fitz.Rect(left, top, right, min(page.rect.height, bottom))


def render_document_question(document, display_number: int, first_number: int,
                             last_number: int, two_columns: bool = False,
                             full_page: bool = False, previous_page: bool = False,
                             next_page: bool = False, paper_format: str = "auto", index=None) -> tuple[bytes, str]:
    """Renderiza o item identificado, nunca uma página estimada pela posição."""
    if not first_number <= display_number <= last_number:
        raise QuestionRenderError("Questão fora do caderno.")
    markers, inferred_columns = index or build_question_index(
        document, first_number, last_number, paper_format
    )
    columns = two_columns or inferred_columns
    position = display_number - first_number
    marker = markers[position]
    page = document[marker.page]
    if previous_page:
        page = document[max(0, marker.page - 1)]
        clip, view = page.rect, "previous-page" if marker.page > 0 else "full-page"
    elif next_page:
        page = document[min(len(document) - 1, marker.page + 1)]
        clip, view = page.rect, "next-page" if marker.page + 1 < len(document) else "full-page"
    elif full_page:
        clip, view = page.rect, "full-page"
    else:
        next_marker = markers[position + 1] if position + 1 < len(markers) else None
        # Alguns cadernos mudam para uma coluna na última página.
        page_markers = [m for m in markers if m.page == marker.page]
        midpoint = page.rect.width / 2
        has_right = any(m.box.x0 >= midpoint for m in page_markers)
        spans_page = any(m.box.x0 < midpoint and m.box.x1 > midpoint + 5 for m in page_markers)
        page_columns = columns and (has_right or not spans_page)
        clip, view = _question_clip(page, marker, next_marker, page_columns), "question"
    pixmap = page.get_pixmap(matrix=fitz.Matrix(2, 2), clip=clip, alpha=False)
    return pixmap.tobytes("png"), view


def render_question_png(paper: dict, local_number: int, full_page: bool = False,
                        previous_page: bool = False, next_page: bool = False) -> tuple[bytes, str]:
    total = len(paper["answer_key"])
    if not 1 <= local_number <= total:
        raise QuestionRenderError("Questão fora do caderno.")
    offset = int(paper.get("item_offset", 0))
    path = _download_pdf(paper["exam"])
    paper_format = "cebraspe" if paper.get("scoring") == "cebraspe" else "access"
    try:
        index = _cached_index(str(path), path.stat().st_mtime_ns, offset + 1, offset + total, paper_format)
        with fitz.open(path) as document:
            return render_document_question(
                document, local_number + offset, offset + 1, offset + total,
                full_page=full_page, previous_page=previous_page, next_page=next_page,
                paper_format=paper_format, index=index,
            )
    except (fitz.FileDataError, ValueError) as exc:
        path.unlink(missing_ok=True)
        raise QuestionRenderError("O arquivo oficial não pôde ser lido.") from exc
