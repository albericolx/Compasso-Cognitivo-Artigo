# Registro de Tarefas e Pendências (ISSUES.md)
> Backlog de tarefas ativas, débitos técnicos e notas de acompanhamento.

## Tarefas em Aberto

| ID | Prioridade | Descrição | Componente | Responsável |
|---|---|---|---|---|
| `#05` | Média | Permissão de escrita no GitHub (`grupo-zeta/prob-tech-fit-cp01`) para usuário `albericolx` ou publicação via fork | `infra` / `git` | Aluno / Equipe |
| `#03` | Baixa | Atualizar credencial de acesso Git nativo do Overleaf ou sincronizar via pacote ZIP | `papers/` / `overleaf` | Aluno / Agente |

---

## Tarefas Concluídas Recentemente

| ID | Data | Descrição | Status |
|---|---|---|---|
| `#T11` | 2026-11-11 | Elaboração do artefato `va2/cmp.md` (Competidores e Contribuição) no padrão do guia `lucassf.pages.dev`, formulação da contribuição científica e redação das seções de Introdução e Trabalhos Relacionados em LaTeX (SBC) com compilação local 100% livre de erros e exportação Overleaf (`papers/overleaf-export.zip`) | Concluído |
| `#T10` | 2026-11-11 | Implementação 100% fiel dos mockups Stitch para **Mentoria Cognitiva** (3 KPIs, diagnóstico do pesquisador com callouts coloridos, gauge circular de prontidão 74%, 3 gargalos de dispersão, plano de ação em 3 etapas, linha de tendência 7 dias e banner de autorregulação) e **Sessão de Hiperfoco** (timer SVG 00:12:37, ritmo estável, apoio respiratório 4-4-4, janela ativa, radar visual/câmera e copiloto Llama 3 8B), integradas na branch `feature/compasso-novas-telas-v2` e espelhadas em `compasso/Telas novas/` | Concluído |
| `#T09` | 2026-11-11 | Implementação das novas telas Stitch v2 na branch `feature/compasso-novas-telas-v2`, preservando todas as versões anteriores (`web/telas_anteriores/`, `web/versao_anterior.html`, `web/backup_v1/`, `Telas novas/versao_anterior/`), com seletor rápido de versões e sincronização de reclassificação no LocalStorage e SQLite | Concluído |
| `#T08` | 2026-11-09 | Nova interface unificada moderna integrada na branch `feature/compasso-novas-telas` com backup completo em `compasso/web/backup_v1/`, radar visual dinâmico, alternância de câmera e binding em tempo real | Concluído |
| `#T07` | 2026-11-09 | Otimização do sensor de detecção de smartphone (aceleração 4.5x com `imgsz=320`, sensibilidade `conf=0.18`, histerese temporal de 2s e priorização de alerta no feed e estado cognitivo) | Concluído |
| `#T06` | 2026-11-08 | Empacotamento de distribuição (`requirements.txt`, script multiplataforma de inicialização, ZIP portátil e túnel HTTPS Cloudflare) | Concluído |
| `#T05` | 2026-11-08 | Mecanismo de auto-reconexão e tolerância a bloqueio de hardware da webcam (conflitos com gravadores de tela como ActivePresenter) | Concluído |
| `#T04` | 2026-11-08 | Cadência de digitação e cliques em tempo real com hooks de baixo nível do Windows (`WH_KEYBOARD_LL` e `WH_MOUSE_LL`) | Concluído |
| `#T03` | 2026-11-08 | Restauração dos comandos da Aba de Mentoria Cognitiva com motor de Copilot IA local | Concluído |
| `#T02` | 2026-11-08 | Exportação de Relatório PDF de diagnóstico e gargalos cognitivos via ReportLab nativo | Concluído |
| `#T01` | 2026-11-08 | Gráficos verticais de bem-estar digital (estilo Samsung) e seletor de períodos (Hoje, 7D, 30D, Mês, Todo o Histórico) | Concluído |

---

## Histórico de Decisões & Notas da Disciplina
- **2026-11-09**: Implementação da nova interface unificada moderna (Plus Jakarta Sans, Tailwind, radar visual e abas dinâmicas) isolada na branch `feature/compasso-novas-telas`, com backup completo das telas anteriores em `compasso/web/backup_v1/`.
- **2026-11-08**: Consolidação do protótipo Compasso Cognitivo v4.2 com telemetria multimodal (MediaPipe Tasks + YOLO11n + Windows Hooks) e túnel público ativo para avaliação da equipe. Próxima etapa focada na expansão da tela de Mentoria Cognitiva.
- **2026-08-28**: Criação do Workspace OS baseado no modelo `lsfcin/workspace`, com suporte a múltiplos harnesses, LaTeX estruturado modularmente e ferramentas de busca acadêmica.
