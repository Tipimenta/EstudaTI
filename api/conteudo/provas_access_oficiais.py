"""Cadernos públicos ACCESS com gabaritos por cargo e tipo conferidos no portal da banca.

O caderno permanece no PDF oficial; o Estuda digitaliza somente o cartão-resposta.
Anuladas (X) não têm resposta correta e valem ponto no escore de TREINO.
Fontes verificadas em 30/11/2026 e 01/12/2026; não são provas de Birigui.
"""
PAPERS = [
  {
    "slug": "unipampa-2026-ti-tipo1",
    "title": "UNIPAMPA 2026 — Analista de TI — Tipo 1 (branco)",
    "year": 2026,
    "kind": "UNIPAMPA 2026 — Reaplicação",
    "options": 4,
    "duration_min": 240,
    "exam": "https://anexos-r2.selecao.net.br/uploads/422/concursos/160/anexos/3f97532c-1aeb-4dc7-8d0d-b42291f57128.pdf",
    "key_url": "https://anexos-r2.selecao.net.br/uploads/422/concursos/160/anexos/96551876-0483-4c98-b9e7-9475572c8cfc.pdf",
    "official": "https://access.selecao.net.br/informacoes/160/",
    "sections": [
      [
        "Língua Portuguesa",
        1,
        10
      ],
      [
        "Legislação e Noções de Administração Pública",
        11,
        25
      ],
      [
        "Informática Básica",
        26,
        30
      ],
      [
        "Conhecimentos Específicos",
        31,
        50
      ]
    ],
    "answer_key": "DBXCACDDBDBDBBDDBAXBDCCDABBADBBADBABAAACACCDBBABCC"
  },
  {
    "slug": "ufac-2025-analista-ti-tipo1",
    "title": "UFAC 2025 — Analista de TI — Tipo 1 (branco)",
    "year": 2025,
    "kind": "UFAC 2025 — Prova objetiva",
    "options": 5,
    "duration_min": 240,
    "exam": "https://anexos.cdn.selecao.net.br/uploads/422/concursos/141/anexos/3aa55ae2-b35d-41f0-ad99-e22474103d5c.pdf",
    "key_url": "https://anexos.cdn.selecao.net.br/uploads/422/concursos/141/anexos/2ab6d768-d948-4530-9a37-c1bd77e889db.pdf",
    "correction": "https://anexos.cdn.selecao.net.br/uploads/422/concursos/141/anexos/c41844ee-48c2-4bf6-b801-5a292d532f2f.pdf",
    "official": "https://access.selecao.net.br/informacoes/141/",
    "sections": [
      [
        "Língua Portuguesa",
        1,
        10
      ],
      [
        "Informática Básica",
        11,
        15
      ],
      [
        "Geografia e História do Acre",
        16,
        20
      ],
      [
        "Legislação e Administração Pública",
        21,
        30
      ],
      [
        "Conhecimentos Específicos",
        31,
        60
      ]
    ],
    "answer_key": "CXDBAEBDEAXCDAEDDACDBDCEEEDCEXEXEDBEDACCEDABXBDEABCDCAACDDDD"
  },
  {
    "slug": "ufj-2023-analista-ti-sistemas",
    "title": "UFJ 2023 — Analista de TI — Sistemas",
    "year": 2023,
    "kind": "UFJ 2023 — Prova objetiva",
    "options": 5,
    "duration_min": 240,
    "exam": "https://anexos.cdn.selecao.net.br/uploads/422/concursos/93/anexos/lQq0IJVCswcb5eIyVJ8pKeWwYeVQR68YAbBDy0Qp.pdf",
    "key_url": "https://anexos.cdn.selecao.net.br/uploads/422/concursos/93/anexos/PkT4gK18RgCP4HhpaQ1anX4DvgveIR1w9XMiISks.pdf",
    "official": "https://access.selecao.net.br/informacoes/93/",
    "sections": [
      [
        "Língua Portuguesa",
        1,
        10
      ],
      [
        "Raciocínio Lógico",
        11,
        20
      ],
      [
        "Noções de Informática",
        21,
        25
      ],
      [
        "Legislação",
        26,
        30
      ],
      [
        "Conhecimentos Específicos",
        31,
        55
      ]
    ],
    "answer_key": "BCEACCDDEEDDDBEDXCCBBDEACECACBEXBDAECABEDBDCACABDBCEACE"
  }
]

# Caderno tipo 1 e gabarito definitivo retificado de 06/04/2026, p. 8.
PAPERS.append({
  "slug": "crm-pa-2026-analista-ti-tipo1",
  "title": "CRM-PA 2026 — Analista de TI — Tipo 1 (branco)",
  "year": 2026,
  "kind": "CRM-PA 2026 — prova objetiva",
  "options": 4,
  "duration_min": 300,
  "exam": "https://anexos.cdn.selecao.net.br/uploads/422/concursos/167/anexos/8e6e0e07-3f41-409b-96f3-c7c798264ed9.pdf",
  "key_url": "https://anexos.cdn.selecao.net.br/uploads/422/concursos/167/anexos/cf6e4969-5f63-40cf-a007-d37225d9ce2a.pdf",
  "correction": "https://anexos.cdn.selecao.net.br/uploads/422/concursos/167/anexos/b69e87d2-f863-46ab-89e0-9219e36d20a4.pdf",
  "official": "https://access.selecao.net.br/informacoes/167/",
  "sections": [
    [
      "Língua Portuguesa",
      1,
      5
    ],
    [
      "Raciocínio Lógico e Matemático",
      6,
      10
    ],
    [
      "Legislação específica do CRM-PA (fora do edital de Birigui)",
      11,
      15
    ],
    [
      "Noções de Administração Pública",
      16,
      20
    ],
    [
      "Conhecimentos Específicos",
      21,
      50
    ]
  ],
  "answer_key": "ADBXADDCABXBAXABBBCDAXBDAAACBABDACDCBCDDDBAADDXBDB"
})

# Caderno e gabarito definitivo de 02/09/2024, página 2, conferidos em 02/12/2026.
PAPERS.append({
  "slug": "apiai-2024-assistente-ti",
  "title": "Apiaí/SP 2024 — Assistente de TI",
  "year": 2024,
  "kind": "Câmara Municipal de Apiaí — prova objetiva",
  "options": 4,
  "duration_min": 240,
  "exam": "https://anexos.cdn.selecao.net.br/uploads/422/concursos/120/anexos/quCTFT4Pt5IkSJljOI076JMUGjYFlHcmadnd24JZ.pdf",
  "key_url": "https://www.apiai.sp.leg.br/arquivo/67fe43fa30848.pdf",
  "official": "https://access.selecao.net.br/informacoes/120/",
  "sections": [
    [
      "Língua Portuguesa",
      1,
      10
    ],
    [
      "Noções de Administração Pública (inclui legislação local de Apiaí)",
      11,
      20
    ],
    [
      "Raciocínio Lógico",
      21,
      25
    ],
    [
      "Conhecimentos Gerais (contexto de 2024)",
      26,
      30
    ],
    [
      "Conhecimentos Específicos",
      31,
      50
    ]
  ],
  "answer_key": "CBACABCAADCCCDDDACBDABADBACCABCBBCBCACDCBCCACAACCD"
})

# UFJ Redes, prova de 26/11/2023; gabarito definitivo retificado de 11/12/2023, página 3.
# Bloco geral compartilhado com o caderno de Sistemas; não contar como questões inéditas.
PAPERS.append({
  "slug": "ufj-2023-analista-ti-redes",
  "title": "UFJ 2023 — Analista de TI — Redes",
  "year": 2023,
  "kind": "UFJ 2023 — Prova objetiva (Redes)",
  "options": 5,
  "duration_min": 240,
  "exam": "https://anexos.cdn.selecao.net.br/uploads/422/concursos/93/anexos/42Sge43ZAiNFBpi29Fv1YzFYD2S3RLIQsDrQFGDm.pdf",
  "key_url": "https://anexos.cdn.selecao.net.br/uploads/422/concursos/93/anexos/PkT4gK18RgCP4HhpaQ1anX4DvgveIR1w9XMiISks.pdf",
  "official": "https://access.selecao.net.br/informacoes/93/",
  "sections": [
    [
      "Língua Portuguesa",
      1,
      10
    ],
    [
      "Raciocínio Lógico",
      11,
      20
    ],
    [
      "Noções de Informática",
      21,
      25
    ],
    [
      "Legislação",
      26,
      30
    ],
    [
      "Conhecimentos Específicos",
      31,
      55
    ]
  ],
  "answer_key": "BCEACCDDEEDDDBEDXCCBBDEACECACBCBECDEABADCEDCAECDABDBABE"
})


# Petrobras PSP RH 2023.2 — caderno básico e gabarito definitivo Cebraspe.
# Aplicação em 24/03/2024. Itens 33 e 34 anulados no gabarito definitivo.
PAPERS.append({
  "slug": "petrobras-2023-2-conhecimentos-basicos",
  "title": "Petrobras 2023.2 — Conhecimentos básicos — Nível técnico",
  "year": 2024,
  "kind": "Petrobras PSP RH 2023.2 — prova objetiva",
  "options": 2,
  "choices": ["C", "E"],
  "scoring": "cebraspe",
  "duration_min": 80,
  "exam": "https://cdn.cebraspe.org.br/concursos/petrobras_23_ntj/arquivos/950_PETROBRAS_23_CB1_01.PDF",
  "key_url": "https://cdn.cebraspe.org.br/concursos/petrobras_23_ntj/arquivos/GAB_DEFINITIVO_950_PETROBRAS_23_CB1_01.PDF",
  "official": "https://www.cebraspe.org.br/concursos/petrobras_23_ntj",
  "sections": [
    ["Língua Portuguesa", 1, 20],
    ["Matemática", 21, 40]
  ],
  "answer_key": "CEEECEECCCCEECEEEEECCEEEEECCCEECXXCEECCE"
})


# Petrobras PSP RH 2023.1 — conhecimentos básicos comuns a todos os cargos técnicos.
# Aplicação em 30/04/2023; item 28 anulado no gabarito definitivo.
PAPERS.append({
  "slug": "petrobras-2023-1-conhecimentos-basicos",
  "title": "Petrobras 2023.1 — Conhecimentos básicos — Nível técnico",
  "year": 2023,
  "kind": "Petrobras PSP RH 2023.1 — prova objetiva",
  "options": 2,
  "choices": ["C", "E"],
  "scoring": "cebraspe",
  "duration_min": 80,
  "exam": "https://cdn.cebraspe.org.br/concursos/petrobras_23_nm/arquivos/822_PETROBRAS_23_CB1_01.PDF",
  "key_url": "https://cdn.cebraspe.org.br/concursos/petrobras_23_nm/arquivos/GAB_DEFINITIVO_822_PETROBRAS_23_CB1_01.PDF",
  "official": "https://www.cebraspe.org.br/concursos/petrobras_23_nm",
  "sections": [
    ["Língua Portuguesa", 1, 20],
    ["Matemática", 21, 40]
  ],
  "answer_key": "EECCECCECCCEEECCCEEECCEECEEXCEEEECECCCCE"
})

# Petrobras PSP RH 2021 — bloco comum da prova de nível superior, aplicado em 20/02/2022.
# Integra o conjunto da Ênfase 5 (TI/Infraestrutura); itens 20, 43 e 47 anulados.
PAPERS.append({
  "slug": "petrobras-2021-conhecimentos-basicos",
  "title": "Petrobras 2021 — Conhecimentos básicos — Nível superior",
  "year": 2022,
  "kind": "Petrobras PSP RH 2021 — bloco comum da Ênfase 5",
  "options": 2,
  "choices": ["C", "E"],
  "scoring": "cebraspe",
  "duration_min": 100,
  "exam": "https://cdn.cebraspe.org.br/concursos/petrobras_21_ns/arquivos/658_PETROBRAS_CB1_01.PDF",
  "key_url": "https://cdn.cebraspe.org.br/concursos/petrobras_21_ns/arquivos/GAB_DEFINITIVO_658_PETROBRAS_CB1_01.PDF",
  "official": "https://www.cebraspe.org.br/concursos/petrobras_21_ns",
  "sections": [
    ["Língua Portuguesa", 1, 20],
    ["Língua Inglesa", 21, 50]
  ],
  "answer_key": "ECECCECECEECCECECEEXCECCEECCEECCEEEEECCEECXCEECXEE"
})

# Petrobras PSP RH 2021 — itens específicos 51–120 da Ênfase 5.
# O cartão usa posições internas 1–70, mas exibe a numeração original por item_offset=50.
# Itens oficiais 59 e 78 anulados.
PAPERS.append({
  "slug": "petrobras-2021-ti-infraestrutura",
  "title": "Petrobras 2021 — TI/Infraestrutura — Conhecimentos específicos",
  "year": 2022,
  "kind": "Petrobras PSP RH 2021 — Ênfase 5",
  "options": 2,
  "choices": ["C", "E"],
  "scoring": "cebraspe",
  "item_offset": 50,
  "duration_min": 140,
  "exam": "https://cdn.cebraspe.org.br/concursos/petrobras_21_ns/arquivos/658_PETROBRAS_005_01.PDF",
  "key_url": "https://cdn.cebraspe.org.br/concursos/petrobras_21_ns/arquivos/GAB_DEFINITIVO_658_PETROBRAS_005_01.PDF",
  "official": "https://www.cebraspe.org.br/concursos/petrobras_21_ns",
  "sections": [
    ["Conhecimentos específicos de TI — itens 51 a 120", 1, 70]
  ],
  "answer_key": "EEEEEE CEXCCCCEEEECCECECECCEXECCEEECCCCECEECCCEEECEECCECCECECECCEECCEEC".replace(" ", "")
})
