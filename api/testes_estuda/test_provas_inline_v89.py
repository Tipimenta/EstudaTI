"""V89: questão oficial renderizada diretamente na tela."""
import pymupdf as fitz
import pytest


def _sample_pdf():
    doc = fitz.open()
    page = doc.new_page(width=600, height=800)
    page.insert_text((55, 80), "1. Primeira questao do caderno")
    page.insert_text((75, 110), "(A) alternativa um")
    page.insert_text((75, 135), "(B) alternativa dois")
    page.insert_text((55, 210), "2. Segunda questao do caderno")
    page.insert_text((75, 240), "(A) outra alternativa")
    return doc


def test_recorte_da_questao_preserva_imagem_e_limites():
    from question_render import render_document_question
    doc = _sample_pdf()
    image, view = render_document_question(doc, 1, 1, 2)
    assert image.startswith(bytes((137,)) + b"PNG") and len(image) > 1000
    assert view == "question"


def test_recusa_pagina_estimada_quando_numero_nao_identificado():
    from question_render import QuestionRenderError, render_document_question
    doc = fitz.open()
    doc.new_page(width=600, height=800)
    with pytest.raises(QuestionRenderError):
        render_document_question(doc, 7, 1, 10)


def test_access_ignora_instrucoes_de_capa_e_separa_colunas():
    from question_render import build_question_index, render_document_question
    doc = fitz.open()
    cover = doc.new_page(width=595, height=842)
    cover.insert_text((35, 80), "1. Leia as instrucoes")
    page = doc.new_page(width=595, height=842)
    page.insert_text((35, 80), "Questão 01")
    page.insert_text((35, 110), "(A) alternativa")
    page.insert_text((309, 80), "Questão 02")
    markers, columns = build_question_index(doc, 1, 2, "access")
    assert columns and [m.page for m in markers] == [1, 1]
    image, view = render_document_question(doc, 2, 1, 2, paper_format="access")
    assert view == "question"
    assert fitz.Pixmap(image).width < 600
    image, view = render_document_question(doc, 1, 1, 2, previous_page=True, paper_format="access")
    assert view == "previous-page" and fitz.Pixmap(image).width > 1000
    doc.new_page(width=595, height=842)
    image, view = render_document_question(doc, 2, 1, 2, next_page=True, paper_format="access")
    assert view == "next-page"


def test_cebraspe_reconhece_item_isolado_e_recorte_curto_sem_proximo():
    from question_render import build_question_index, render_document_question
    doc = fitz.open()
    page = doc.new_page(width=595, height=842)
    for num, x, y in [(51, 28, 80), (52, 28, 102), (53, 303, 80)]:
        page.insert_text((x, y), str(num), fontname="hebo")
        page.insert_text((x+18, y), "Afirmação", fontsize=8)
    # Número integrante de texto, não um novo marcador.
    page.insert_text((28, 150), "52 metros de cabo", fontname="helv")
    markers, columns = build_question_index(doc, 51, 53, "cebraspe")
    assert columns and [m.number for m in markers] == [51, 52, 53]
    image, view = render_document_question(doc, 51, 51, 53, paper_format="cebraspe")
    assert view == "question" and fitz.Pixmap(image).height < 60


def test_sequencia_duplicada_e_rejeitada():
    from question_render import QuestionRenderError, build_question_index
    doc = fitz.open()
    page = doc.new_page()
    for y in (80, 120):
        page.insert_text((35, y), "Questão 01")
    with pytest.raises(QuestionRenderError):
        build_question_index(doc, 1, 1, "access")


def test_endpoint_de_imagem_usa_catalogo_e_bloqueia_numero_invalido(monkeypatch):
    import api_provas_access
    import test_api

    monkeypatch.setattr(api_provas_access, "render_question_png",
                        lambda paper, number, full_page=False, previous_page=False, next_page=False: (b"\\x89PNG\\r\\nmock", "question"))
    paper = api_provas_access.PAPERS[0]
    route = f"/api/provas-access/{paper['slug']}/questions/1/image"
    response = test_api.c.get(route)
    assert response.status_code == 200
    assert response.mimetype == "image/png"
    assert response.headers["X-Estuda-Question-View"] == "question"
    invalid = test_api.c.get(f"/api/provas-access/{paper['slug']}/questions/999/image")
    assert invalid.status_code == 404


def test_catalogo_avisa_que_questoes_abrem_na_tela():
    import test_api
    data = test_api.c.get("/api/provas-access", headers=test_api.ALUNO).get_json()
    assert data["papers"] and all(p["inline_questions"] for p in data["papers"])
