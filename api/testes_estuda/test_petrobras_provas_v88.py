"""V88: demais cadernos Petrobras úteis ao plano de TI."""


def test_catalogo_petrobras_2023_1_e_2021_ti():
    import test_api
    from conteudo.provas_access_oficiais import PAPERS

    expected = {
        "petrobras-2023-1-conhecimentos-basicos": (40, 1, 0),
        "petrobras-2021-conhecimentos-basicos": (50, 3, 0),
        "petrobras-2021-ti-infraestrutura": (70, 2, 50),
    }
    catalog = test_api.c.get("/api/provas-access", headers=test_api.ALUNO).get_json()["papers"]
    for slug, (total, annulled, offset) in expected.items():
        source = next(p for p in PAPERS if p["slug"] == slug)
        shown = next(p for p in catalog if p["slug"] == slug)
        assert len(source["answer_key"]) == total
        assert source["answer_key"].count("X") == annulled
        assert shown["total"] == total and shown["annulled_count"] == annulled
        assert shown.get("item_offset", 0) == offset
        assert shown["choices"] == ["C", "E"] and shown["scoring"] == "cebraspe"
        assert "cebraspe.org.br" in source["exam"] and "GAB_DEFINITIVO" in source["key_url"]


def test_petrobras_2021_infra_numeracao_e_nota_liquida():
    import test_api
    from conteudo.provas_access_oficiais import PAPERS

    paper = next(p for p in PAPERS if p["slug"] == "petrobras-2021-ti-infraestrutura")
    # Itens originais 59 e 78 correspondem às posições internas 9 e 28.
    assert paper["answer_key"][8] == "X" and paper["answer_key"][27] == "X"
    aid = test_api.c.post(f"/api/provas-access/{paper['slug']}/start",
                          json={}, headers=test_api.ALUNO).get_json()["id"]
    responses = {"1": "E", "2": "C"}
    test_api.c.patch(f"/api/provas-access/attempts/{aid}",
                     json={"responses": responses}, headers=test_api.ALUNO)
    result = test_api.c.post(f"/api/provas-access/attempts/{aid}/finish",
                             json={}, headers=test_api.ALUNO).get_json()["result"]
    # 1 certa, 1 errada e 2 anuladas automáticas: 1 - 1 + 2 = 2.
    assert result["points"] == 2 and result["annulled"] == 2
    assert result["blank_valid"] == 66
