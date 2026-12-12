# Compasso Cognitivo — Workflow Completo, Artigo Científico e Código-Fonte (v4.2 PRO)

**Título do Artigo:** Compasso Cognitivo: Ambiente Inteligente de Hiperfoco, Telemetria Multimodal na Borda e Mentoria Metacognitiva para Aprendizagem Autorregulada  
**Autores:** José Albérico Rocha da Silva, Igor Alexandre da Silva Santos, Luis Eduardo Tavares Gomes da Silva e Cauã da Cunha Lira  
**Instituição:** Departamento de Computação — Universidade Federal Rural de Pernambuco (UFRPE)  
**Disciplina:** Tecnologias na Educação (2026.2) — Prof. Lucas Silva  
**Grupo:** Grupo Zeta · Versão da Aplicação: **Compasso v4.2 PRO (Alba)**

---

## Entregas Principais (Acesso Rápido)

| Artefato | Caminho no Repositório |
|---|---|
| **Pitch Oficial da Defesa (09/12 · 21 slides com links)** | [`Compasso_Cognitivo_Pitch_Defesa_09-12-2026_com_links.pptx`](Compasso_Cognitivo_Pitch_Defesa_09-12-2026_com_links.pptx) |
| **Artigo Científico em PDF (13 págs., padrão SBC)** | [`Compasso_Cognitivo_Artigo_v4.2_PRO.pdf`](Compasso_Cognitivo_Artigo_v4.2_PRO.pdf) |
| **Apresentação do Artigo (PowerPoint, 9 slides)** | [`Compasso_Cognitivo_Apresentacao_Artigo_v4.2_PRO.pptx`](Compasso_Cognitivo_Apresentacao_Artigo_v4.2_PRO.pptx) |
| **Pitch Deck Interativo (HTML autocontido)** | [`apresentacao-pitch/apresentacao-compasso.html`](apresentacao-pitch/apresentacao-compasso.html) |
| **Pacote LaTeX pronto para Overleaf (`.zip`)** | [`papers/overleaf-export.zip`](papers/overleaf-export.zip) |
| **Análise de Competidores (VA2 · 10 ferramentas + 10 artigos)** | [`va2/cmp.md`](va2/cmp.md) |
| **Código-Fonte da Aplicação (Compasso v4.2 PRO)** | [`code/compasso-v4.2-pro/`](code/compasso-v4.2-pro/) |
| **Repositório Oficial do Grupo Zeta** | https://github.com/grupo-zeta/prob-tech-fit-cp01 |
| **Landing Page Oficial** | https://compasso-cognitivo.netlify.app |

---

## Estrutura Completa do Workflow

```text
.
├── AGENTS.md / ROADMAP.md / ISSUES.md       # Governança multi-harness e rastreamento do projeto
├── Compasso_Cognitivo_Artigo_v4.2_PRO.pdf   # Artigo final compilado em padrão SBC (13 páginas)
├── Compasso_Cognitivo_Apresentacao_Artigo_v4.2_PRO.pptx  # Slides editáveis do artigo (6 Marcos)
├── va2/
│   └── cmp.md                               # Estudo de competidores, matriz 8 eixos e contribuição
├── papers/
│   ├── artigo-final/                        # Código-fonte LaTeX modular (main.tex, sections/01..05, references.bib, figures/)
│   ├── apresentacao-artigo/                 # Scripts Python geradores da apresentação e figuras 300 DPI
│   └── overleaf-export.zip                  # Pacote pronto para importação direta no Overleaf
├── core/
│   └── tools/                               # Scripts de busca acadêmica (DOIs), compilação LaTeX e sync Overleaf
├── apresentacao-pitch/                      # Pitch deck HTML autocontido com roteiro de fala
└── code/
    └── compasso-v4.2-pro/                   # Código-fonte completo do Compasso v4.2 PRO (Alba)
        ├── app.py, desktop_widget.py, vision_daemon.py, platform_runtime.py, context_tools.py
        ├── web/                             # Interface Alba (Névoa verde, 3 abas, MediaPipe + WebGL)
        ├── extension/                       # Extensão de navegador (Chrome / Edge / Brave)
        ├── tests/                           # Suíte automatizada (23 testes Python + testes JS)
        ├── docs/                            # Landing page interativa 3D (Netlify)
        └── divulgacao/                      # Guia técnico de pitch, roteiro YouTube e artes
```

---

## Como Executar a Aplicação Localmente (Compasso v4.2 PRO)

Requisito: **Python 3.11+** (nenhum servidor externo ou chave de API obrigatória — 100% local).

```bash
cd code/compasso-v4.2-pro
python app.py --open
```

O painel abrirá em `http://127.0.0.1:8765` (e o Estúdio Web Alba em `http://127.0.0.1:8765/site.html`).

