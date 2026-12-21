"""V81: 104 pontos de estudo com fonte conferida, caso e pergunta de recuperação.
São complementos editoriais de escopo declarado, não certificação integral.
Toda a camada é de leitura: não altera aulas, matrículas ou respostas.
"""
from pathlib import Path
import json

DATE = "2026-12-21"
SCOPE = "Ponto específico conferido em fonte oficial ou material didático acadêmico; exemplo e verificação autorais. Não certifica a aula integral."
ROOT = Path(__file__).parent
REFERENCES = {
    "MRPR": "https://portaldalegislacao-classico.presidencia.gov.br/assets/docs/manual-de-redacao.pdf",
    "VIRG": "https://www12.senado.leg.br/manualdecomunicacao/estilos/virgula",
    "CRASE": "https://www12.senado.leg.br/manualdecomunicacao/estilos/crase",
    "AO": "https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2008/decreto/d6583.htm",
    "VOLP": "https://www2.academia.org.br/nossa-lingua/busca-no-vocabulario",
    "MEC": "https://portal.mec.gov.br/arquivos/pdf/3_portugues.pdf",
    "IMP": "https://canal.cecierj.edu.br/122016/0be0dc8fc74037644da51b74521d637e.pdf",
    "GEN": "https://cejarj.cecierj.edu.br/ava_arquivos/material_impresso/fundamental/lingua_portuguesa/ceja_fundamental_lingua_portuguesa_fasciculo_12.pdf",
    "FIG": "https://cejarj.cecierj.edu.br/ava_arquivos/material_impresso/lingua_portuguesa/ceja_lingua_portuguesa_unidade_8.pdf",
    "PRON": "https://cejarj.cecierj.edu.br/ava_arquivos/material_impresso/fundamental/lingua_portuguesa/ceja_fundamental_lingua_portuguesa_fasciculo_6.pdf",
    "VERBO": "https://cejarj.cecierj.edu.br/ava_arquivos/material_impresso/fundamental/lingua_portuguesa/ceja_fundamental_lingua_portuguesa_fasciculo_2.pdf",
    "SINT": "https://cejarj.cecierj.edu.br/ava_arquivos/material_impresso/lingua_portuguesa/ceja_lingua_portuguesa_unidade_23.pdf",
    "MORF": "https://cejarj.cecierj.edu.br/ava_arquivos/material_impresso/lingua_portuguesa/ceja_lingua_portuguesa_unidade_26.pdf",
    "NUM": "https://openstax.org/books/prealgebra-2e/pages/7-key-concepts",
    "LOGIC": "https://danielmiranda.prof.ufabc.edu.br/livros/bm/capitulo-01-elementos-de-logica-e-linguagem-matematica.html",
    "EQUIV": "https://openstax.org/books/contemporary-mathematics/pages/2-5-equivalent-statements",
    "ARG": "https://openstax.org/books/introduction-philosophy/pages/5-4-types-of-inferences",
    "SETS": "https://openstax.org/books/contemporary-mathematics/pages/1-key-concepts",
    "PROB": "https://openstax.org/books/contemporary-mathematics/pages/7-key-concepts",
    "SEQ": "https://openstax.org/books/algebra-and-trigonometry-2e/pages/13-key-concepts",
    "EQ": "https://openstax.org/books/algebra-and-trigonometry-2e/pages/2-key-concepts",
    "PROP": "https://portaldaobmep.impa.br/index.php/modulo/ver?modulo=57",
    "PCT": "https://openstax.org/books/contemporary-mathematics/pages/6-1-understanding-percent",
    "RATIO": "https://openstax.org/books/contemporary-mathematics/pages/5-key-concepts",
    "REVERSE": "https://cejarj.cecierj.edu.br/ava_arquivos/material_impresso/fundamental/matematica/ceja_fundamental_matematica_fasciculo_1.pdf",
    "POLY": "https://openstax.org/books/algebra-and-trigonometry-2e/pages/5-key-concepts",
    "LINEAR": "https://openstax.org/books/algebra-and-trigonometry-2e/pages/4-key-concepts",
    "GEOANA": "https://openstax.org/books/algebra-and-trigonometry-2e/pages/2-key-equations",
    "QUADINEQ": "https://openstax.org/books/intermediate-algebra-2e/pages/9-8-solve-quadratic-inequalities",
    "TRIG": "https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-2-right-triangle-trigonometry",
    "GEOPLAN": "https://openstax.org/books/contemporary-mathematics/pages/10-formula-review",
    "GEOVOL": "https://openstax.org/books/contemporary-mathematics/pages/10-7-volume-and-surface-area",
    "MATRIX": "https://openstax.org/books/algebra-and-trigonometry-2e/pages/11-8-solving-systems-with-cramers-rule",
    "CF": "https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm",
    "EC142": "https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc142.htm",
    "EDITAL": "https://anexos-r2.selecao.net.br/uploads/422/concursos/191/anexos/8f20eda7-df3a-463a-a66d-803dfbcaeefa.pdf",
    "ONU": "https://brasil.un.org/sites/default/files/2022-05/Carta-ONU.pdf",
    "APS": "https://www.gov.br/saude/pt-br/composicao/saps/atencao-primaria",
    "DIGITAL": "https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14129.htm",
    "IPHANM": "https://www.gov.br/iphan/pt-br/patrimonio-cultural/patrimonio-material/",
    "IPHANI": "https://www.gov.br/iphan/pt-br/patrimonio-cultural/patrimonio-imaterial",
    "CERT": "https://cartilha.cert.br/fasciculos/",
    "BIRIGUI": "https://www.birigui.sp.gov.br/pagina/view/2",
    "BIRPLAN": "https://www.birigui.sp.gov.br/uploads/pagina/18541/WYx8Pz8ehS-Ikah91mXm1knHoqu5LW4A.pdf",
    "IBGEBIR": "https://www.ibge.gov.br/cidades-e-estados/sp/birigui.html",
    "IBGEST": "https://www.ibge.gov.br/estatisticas/sociais/populacao/9103-stimativas-de-populacao.html",
    "ODS": "https://brasil.un.org/sites/default/files/2020-09/agenda2030-pt-br.pdf",
    "CEMADEN": "https://educacao.cemaden.gov.br/glossario/",
    "EPE": "https://www.epe.gov.br/pt/abcdenergia/matriz-energetica-e-eletrica/",
    "IDEB": "https://www.gov.br/inep/pt-br/areas-de-atuacao/pesquisas-estatisticas-e-indicadores/ideb",
    "IPCA": "https://www.ibge.gov.br/explica/inflacao.php",
    "INMETRO": "https://www.gov.br/inmetro/pt-br/assuntos/regulamentacao/avaliacao-da-conformidade/programa-brasileiro-de-etiquetagem/sobre-a-etiqueta"
}


def targets():
    rows = json.loads((ROOT / "access_alvos_fontes_v81.json").read_text(encoding="utf-8"))
    if len(rows) != 104 or len({r["t"] for r in rows}) != 104:
        raise ValueError("Manifesto V81 inválido.")
    return rows


def build():
    manifest = targets()
    result = {}
    seen = set()
    for name in ("portugues", "logica", "gerais"):
        for raw in (ROOT / f"access_fontes_v81_{name}.txt").read_text(encoding="utf-8").splitlines():
            if not raw.strip():
                continue
            idx_s, codes, ref, title, explanation, question, answer = (x.strip() for x in raw.split("|"))
            idx = int(idx_s)
            if not 1 <= idx <= len(manifest) or idx in seen:
                raise ValueError(f"Alvo V81 duplicado/ausente: {idx}")
            if len(explanation) < 130 or len(answer) < 20 or not question.endswith("?"):
                raise ValueError(f"Revisão incompleta: {title}")
            urls = [REFERENCES[code] for code in codes.split(",")]
            if not all(url.startswith("https://") for url in urls):
                raise ValueError("Referência V81 inválida.")
            seen.add(idx)
            result[manifest[idx-1]["t"]] = {
                "title": title, "reference": ref, "urls": urls,
                "explanation": explanation, "question": question, "answer": answer,
                "date": DATE, "scope": SCOPE,
            }
    if len(result) != 104 or seen != set(range(1, 105)):
        raise ValueError("Revisão V81 incompleta.")
    return result


NOTES_V81 = build()
