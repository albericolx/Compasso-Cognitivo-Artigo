# Compasso Cognitivo — Artigo Científico (Padrão SBC)

**Título:** Compasso Cognitivo: Ambiente Inteligente de Hiperfoco, Telemetria Multimodal na Borda e Mentoria Metacognitiva para Aprendizagem Autorregulada

**Autores:** José Albérico Rocha da Silva, Igor Alexandre da Silva Santos, Luis Eduardo Tavares Gomes da Silva e Cauã da Cunha Lira  
**Instituição:** Departamento de Computação — Universidade Federal Rural de Pernambuco (UFRPE)  
**Disciplina:** Tecnologias na Educação (2026.2) — Prof. Lucas Silva  
**Grupo:** Grupo Zeta · Versão da Aplicação: **Compasso v4.2 PRO (Alba)**

---

## Entregas Principais

| Artefato | Arquivo / Link |
|---|---|
| **Artigo Completo em PDF (13 págs., padrão SBC)** | [Compasso_Cognitivo_Artigo_v4.2_PRO.pdf](Compasso_Cognitivo_Artigo_v4.2_PRO.pdf) |
| **Apresentação do Artigo (PowerPoint, 9 slides)** | [Compasso_Cognitivo_Apresentacao_Artigo_v4.2_PRO.pptx](Compasso_Cognitivo_Apresentacao_Artigo_v4.2_PRO.pptx) |
| **Pacote LaTeX pronto para Overleaf** | [overleaf-export.zip](overleaf-export.zip) |
| **Código-Fonte LaTeX** | [main.tex](main.tex), [eferences.bib](references.bib) (15 DOIs), [sections/](sections/), [igures/](figures/) |
| **Repositório da Aplicação (Grupo Zeta)** | https://github.com/grupo-zeta/prob-tech-fit-cp01 (branch eat/evolucao-srl-ux-acessivel) |
| **Landing Page Oficial** | https://compasso-cognitivo.netlify.app |

---

## Resumo do Trabalho

O **Compasso Cognitivo (v4.2 PRO)** é um aplicativo desktop multiplataforma (Windows e macOS) que executa telemetria multimodal **100% local na CPU** do aprendiz:

- **Visão computacional local (MediaPipe + WebGL + FACS):** mapeia **511 pontos anatômicos** em tempo real (478 pontos faciais/íris + 33 articulações corporais), 19 métricas numéricas e 5 estados expressivos, com *Eco FPS adaptativo* e zero gravação de vídeo.
- **Telemetria do sistema operacional (1 Hz):** **9 sinais agregados** (app ativo, janela, *idle*, cadência de entrada sem *keylogger*) + extensão opcional para bloqueio consentido de abas.
- **Ciclo SRL (Zimmerman) + Protocolos JITAI:** alerta anti-celular ($\ge 7\text{s}$), 4 micro-práticas guiadas de 60 segundos (Fadiga, Fragmentação, Travamento/Fuga e Recuperação Ativa), *Smart Pause* em reuniões e suporte opcional a Ollama local (gemma3:4b).
- **Validação Empírica:** 23 testes automatizados em Python, **Rodada 1** de usabilidade (*Think Aloud*, =3$) que orientou o redesign da interface **Alba** em 3 abas fixas (*1. Estudo, 2. Desempenho, 3. Melhoria*), e **Rodada 2** em uso real (68 min, 77 trocas de janela) com **3/3 alertas validados como úteis (100%)**.
