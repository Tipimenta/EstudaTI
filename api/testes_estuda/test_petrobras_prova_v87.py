"""V87: caderno oficial Petrobras/Cebraspe com cartão e nota líquida."""


def test_petrobras_2023_2_interativa():
    import test_api
    from conteudo.provas_access_oficiais import PAPERS

    paper = next(p for p in PAPERS if p["slug"] == "petrobras-2023-2-conhecimentos-basicos")
    assert len(paper["answer_key"]) == 40
    assert paper["answer_key"][32:34] == "XX"
    assert paper["choices"] == ["C", "E"] and paper["scoring"] == "cebraspe"

    listed = test_api.c.get("/api/provas-access", headers=test_api.ALUNO).get_json()
    shown = next(p for p in listed["papers"] if p["slug"] == paper["slug"])
    assert shown["total"] == 40 and shown["annulled_count"] == 2
    assert shown["choices"] == ["C", "E"]

    aid = test_api.c.post(f"/api/provas-access/{paper['slug']}/start",
                          json={}, headers=test_api.ALUNO).get_json()["id"]
    # Uma certa (+1), uma errada (-1), 36 em branco e duas anuladas (+2): nota 2.
    responses = {"1": paper["answer_key"][0],
                 "2": "C" if paper["answer_key"][1] == "E" else "E"}
    saved = test_api.c.patch(f"/api/provas-access/attempts/{aid}",
        json={"responses": responses, "flagged": [2]}, headers=test_api.ALUNO)
    assert saved.status_code == 200
    result = test_api.c.post(f"/api/provas-access/attempts/{aid}/finish",
        json={}, headers=test_api.ALUNO).get_json()["result"]
    assert result["points"] == 2
    assert result["correct_valid"] == 1 and result["wrong_valid"] == 1
    assert result["blank_valid"] == 36 and result["annulled"] == 2
    assert "+1 certa" in result["method"]
