"""V79: 64 pontos de estudo com fonte conferida, caso e pergunta de recuperação.
São complementos editoriais de escopo declarado, não certificação integral.
Toda a camada é de leitura: não altera aulas, matrículas ou respostas.
"""
from pathlib import Path
import json

DATE = "2026-12-21"
SCOPE = "Ponto específico conferido em fonte primária ou documentação oficial; exemplo e verificação autorais. Não certifica a aula integral."
ROOT = Path(__file__).parent
REFERENCES = {
    "LGPD": "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm",
    "LIC": "https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm",
    "LAI": "https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm",
    "CF": "https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm",
    "ANPD": "https://www.gov.br/anpd/pt-br/canais_atendimento/cidadao-titular-de-dados/denuncia-peticao-de-titular-referente-lgpd",
    "ANPDI": "https://www.gov.br/anpd/pt-br/anpd/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis",
    "AUD": "https://csrc.nist.gov/pubs/sp/800/53/a/r5/final",
    "COBIT": "https://www.isaca.org/resources/isaca-journal/issues/2025/volume-2/the-governance-game-of-chess-mapping-isoiec-27001-2022-to-cobit",
    "COBIT2": "https://www.isaca.org/resources/news-and-trends/industry-news/2020/evaluating-business-service-continuity-and-availability-using-cobit-2019",
    "PDTI": "https://www.gov.br/governodigital/pt-br/estrategias-e-governanca-digital/sisp/guia-do-gestor/pdtic",
    "INC": "https://www.peoplecert.org/browse-mock-exams/it-governance-and-service-management/ITIL-1/ITIL%204%20Practitioner%20Incident%20Management%20Mock%20exam-3685",
    "PROB": "https://www.peoplecert.org/professionals/certifications/browse-certifications/it-governance-and-service-management/ITIL-1/itil4-practices-monitoring-and-event-management-3686",
    "REQ": "https://www.peoplecert.org/browse-certifications/it-governance-and-service-management/ITIL-1/itil4-practices-service-request-management-3690",
    "CHANGE": "https://www.peoplecert.org/browse-certifications/it-governance-and-service-management/ITIL-1/itil-4-practitioner-change-enablement-3794",
    "CONFIG": "https://www.peoplecert.org/browse-certifications/it-governance-and-service-management/ITIL-1/itil-4-practitioner-service-configuration-management-3800",
    "SRE": "https://sre.google/sre-book/service-level-objectives/",
    "PMI": "https://www.pmi.org/pt-br/pmiheadless/home/standards/work-breakdown-structures-third-edition",
    "SCRUM": "https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf",
    "KANBAN": "https://kanbanguides.org/wp-content/uploads/2021/10/Kanban-Guide-PT-BR.pdf",
    "MAL": "https://csrc.nist.gov/pubs/sp/800/83/r1/final",
    "CISA": "https://www.cisa.gov/sites/default/files/publications/CISA_MS-ISAC_Ransomware%20Guide_S508C.pdf",
    "SIGN": "https://csrc.nist.gov/pubs/fips/186-5/final",
    "HASH": "https://csrc.nist.gov/pubs/fips/180-4/upd1/final",
    "AES": "https://csrc.nist.gov/pubs/fips/197/final",
    "GCM": "https://csrc.nist.gov/pubs/sp/800/38/d/final",
    "RISK": "https://csrc.nist.gov/pubs/sp/800/30/r1/final",
    "CSF": "https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf",
    "IR": "https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf",
    "MFA": "https://pages.nist.gov/800-63-4/sp800-63b.html",
    "CIA": "https://csrc.nist.gov/glossary/term/information_security",
    "CTRL": "https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf",
    "TLS": "https://www.rfc-editor.org/rfc/rfc8446.html",
    "IDENTITY": "https://www.rfc-editor.org/rfc/rfc9525.html",
    "CONT": "https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final",
    "ZT": "https://csrc.nist.gov/pubs/sp/800/207/final",
    "FW": "https://csrc.nist.gov/pubs/sp/800/41/r1/final",
    "IDS": "https://csrc.nist.gov/pubs/sp/800/94/final",
    "OWASP": "https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/",
}


def targets():
    rows = json.loads((ROOT / "access_alvos_fontes_v79.json").read_text(encoding="utf-8"))
    if len(rows) != 64 or len({r["t"] for r in rows}) != 64:
        raise ValueError("Manifesto V79 inválido.")
    return rows


def build():
    manifest = targets()
    result = {}
    seen = set()
    for name in ("gestao", "legis", "seguranca"):
        for raw in (ROOT / f"access_fontes_v79_{name}.txt").read_text(encoding="utf-8").splitlines():
            if not raw.strip():
                continue
            idx_s, codes, ref, title, explanation, question, answer = (x.strip() for x in raw.split("|"))
            idx = int(idx_s)
            if not 1 <= idx <= len(manifest) or idx in seen:
                raise ValueError(f"Alvo V79 duplicado/ausente: {idx}")
            if len(explanation) < 130 or len(answer) < 20 or not question.endswith("?"):
                raise ValueError(f"Revisão incompleta: {title}")
            urls = [REFERENCES[code] for code in codes.split(",")]
            if not all(url.startswith("https://") for url in urls):
                raise ValueError("Referência V79 inválida.")
            seen.add(idx)
            result[manifest[idx-1]["t"]] = {
                "title": title, "reference": ref, "urls": urls,
                "explanation": explanation, "question": question, "answer": answer,
                "date": DATE, "scope": SCOPE,
            }
    if len(result) != 64 or seen != set(range(1, 65)):
        raise ValueError("Revisão V79 incompleta.")
    return result


NOTES_V79 = build()
