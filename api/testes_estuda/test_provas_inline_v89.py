"""V89: questão oficial renderizada diretamente na tela."""
import fitz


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


def test_fallback_exibe_pagina_sem_inventar_conteudo():
    from question_render import render_document_question
    doc = fitz.open()
    doc.new_page(width=600, height=800)
    image, view = render_document_question(doc, 7, 1, 10)
    assert image.startswith(bytes((137,)) + b"PNG")
    assert view == "estimated-page"


def test_endpoint_de_imagem_usa_catalogo_e_bloqueia_numero_invalido(monkeypatch):
    import api_provas_access
    import test_api

    monkeypatch.setattr(api_provas_access, "render_question_png",
                        lambda paper, number, full_page=False: (b"\\x89PNG\\r\\nmock", "question"))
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
