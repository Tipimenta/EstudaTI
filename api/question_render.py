"""Renderização direta de questões dos cadernos oficiais.

Os PDFs continuam sendo a fonte de verdade. Este módulo baixa somente URLs
cadastradas no catálogo, mantém cópia temporária e entrega um recorte PNG da
questão. O recorte preserva figuras, fórmulas, tabelas e diagramação da banca.
"""
from __future__ import annotations

import hashlib
import os
import re
import tempfile
import threading
from pathlib import Path

import fitz
import requests

_CACHE = Path(tempfile.gettempdir()) / "estuda_official_papers"
_LOCK = threading.Lock()
_MAX_PDF_BYTES = 40 * 1024 * 1024
_LINE_NUMBER = re.compile(r"^\\s*(?:QUEST(?:Ã|A)O\\s+)?(\\d{1,3})(?:\\s*[.)º°:\\-–]|\\s+)", re.I)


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


def _lines(page):
    found = []
    data = page.get_text("dict", flags=fitz.TEXTFLAGS_TEXT)
    for block in data.get("blocks", []):
        if block.get("type") != 0:
            continue
        for line in block.get("lines", []):
            spans = line.get("spans", [])
            text = "".join(span.get("text", "") for span in spans).strip()
            if not text or not spans:
                continue
            box = fitz.Rect(line["bbox"])
            found.append((text, box))
    return found


def _candidates(document, valid_numbers: set[int]):
    hits = []
    for page_number, page in enumerate(document):
        for text, box in _lines(page):
            match = _LINE_NUMBER.match(text)
            if not match:
                continue
            number = int(match.group(1))
            if number not in valid_numbers:
                continue
            # Cabeçalhos, sumários e números no rodapé não são enunciados.
            if box.y0 < 35 or box.y0 > page.rect.height - 35:
                continue
            hits.append((number, page_number, box, text))
    return hits


def _select_hit(document, display_number: int, valid_numbers: set[int]):
    hits = _candidates(document, valid_numbers)
    matching = [hit for hit in hits if hit[0] == display_number]
    if not matching:
        return None, hits
    # Em provas diagramadas em colunas, o número do item começa perto da
    # margem da respectiva coluna. Referências numéricas dentro do texto
    # tendem a começar mais à direita e recebem prioridade menor.
    matching.sort(key=lambda h: (h[1], h[2].x0 % (document[h[1]].rect.width / 2), h[2].y0))
    return matching[0], hits


def render_document_question(document, display_number: int, first_number: int,
                             last_number: int, two_columns: bool = False,
                             full_page: bool = False) -> tuple[bytes, str]:
    """Renderiza uma questão; função separada para testes com PDF sintético."""
    valid = set(range(first_number, last_number + 1))
    hit, hits = _select_hit(document, display_number, valid)
    if hit is None:
        # Fallback conservador: mostra uma página completa estimada. Nunca
        # inventa nem omite silenciosamente o conteúdo.
        ratio = (display_number - first_number) / max(1, last_number - first_number + 1)
        page_number = min(len(document) - 1, max(0, int(ratio * len(document))))
        page = document[page_number]
        clip = page.rect
        view = "estimated-page"
    else:
        _, page_number, box, _ = hit
        page = document[page_number]
        if full_page:
            clip = page.rect
            view = "full-page"
        else:
            if two_columns:
                midpoint = page.rect.width / 2
                left = midpoint if box.x0 >= midpoint else 0
                right = page.rect.width if left else midpoint
            else:
                left, right = 0, page.rect.width
            next_hits = [
                candidate for candidate in hits
                if candidate[1] == page_number
                and candidate[0] == display_number + 1
                and (not two_columns or (candidate[2].x0 >= page.rect.width / 2) == (box.x0 >= page.rect.width / 2))
                and candidate[2].y0 > box.y0
            ]
            bottom = min((candidate[2].y0 for candidate in next_hits), default=page.rect.height - 28)
            top = max(32, box.y0 - 12)
            if bottom <= top + 45:
                bottom = min(page.rect.height - 28, top + 260)
            clip = fitz.Rect(left + 18, top, right - 12, bottom - 5)
            view = "question"
    matrix = fitz.Matrix(2.0, 2.0)
    pixmap = page.get_pixmap(matrix=matrix, clip=clip, alpha=False)
    return pixmap.tobytes("png"), view


def render_question_png(paper: dict, local_number: int, full_page: bool = False) -> tuple[bytes, str]:
    total = len(paper["answer_key"])
    if local_number < 1 or local_number > total:
        raise QuestionRenderError("Questão fora do caderno.")
    offset = int(paper.get("item_offset", 0))
    display_number = local_number + offset
    path = _download_pdf(paper["exam"])
    try:
        with fitz.open(path) as document:
            if document.page_count < 1:
                raise QuestionRenderError("O caderno oficial não possui páginas.")
            return render_document_question(
                document,
                display_number,
                offset + 1,
                offset + total,
                two_columns=paper.get("scoring") == "cebraspe",
                full_page=full_page,
            )
    except (fitz.FileDataError, ValueError) as exc:
        path.unlink(missing_ok=True)
        raise QuestionRenderError("O arquivo oficial não pôde ser lido.") from exc
