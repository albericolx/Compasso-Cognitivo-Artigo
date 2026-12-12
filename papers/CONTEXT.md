# Módulo de Artigos e Relatórios (`papers/`)
> Redação de relatórios técnicos e artigo científico em LaTeX com suporte e sincronização Overleaf.

Esta pasta organiza a produção acadêmica da disciplina de Tecnologia na Educação.

## Estrutura
* [`SPECS.md`](SPECS.md): Normas de rigor científico, formatação e convenções de escrita em LaTeX.
* [`artigo-final/`](artigo-final/): Projeto LaTeX principal estruturado em seções modulares, estilizado no padrão da SBC (Sociedade Brasileira de Computação).

## Como Trabalhar no Artigo
1. **Edição modular**: Não edite tudo em um único arquivo gigante. As seções estão divididas em `artigo-final/sections/`.
2. **Citações e Referências**: Toda citação utiliza chaves definidas no arquivo `artigo-final/references.bib` (ex: `\cite{autor2025}`). Utilize o assistente `py core/tools/academic_search.py` para obter referências reais.
3. **Compilação**: Para compilar o PDF localmente, execute `py core/tools/compile_paper.py`.
4. **Overleaf**: Para sincronizar com o Overleaf, veja as instruções em `core/tools/overleaf_sync.py`.
