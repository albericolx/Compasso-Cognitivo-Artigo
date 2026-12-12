# Especificações de Escrita Acadêmica (`papers/SPECS.md`)
> Padrões de rigor metodológico, estilo de escrita e formatação em LaTeX.

## 1. Rigor e Evidência
- **Citações Reais**: Nenhuma referência deve ser inventada. Use o DOI oficial, links do arXiv ou registros do Google Scholar / Semantic Scholar.
- **Estrutura Argumentativa**:
  - Introdução deve apresentar o problema educacional, motivação, questão de pesquisa e contribuição pretendida.
  - Fundamentação deve contextualizar o uso da tecnologia no processo pedagógico.
  - Metodologia deve detalhar o público-alvo (alunos/professores), instrumentos de coleta e método analítico.
  - Resultados devem apresentar dados concretos e discussão pedagógica fundamentada.

## 2. Padrões de LaTeX
- Usar codificação UTF-8 (`\usepackage[utf8]{inputenc}`).
- Comentários no início de cada arquivo de seção (`% Descrição da seção`).
- Figuras e tabelas devem ter legenda explicativa e serem sempre referenciadas no texto (`Figura~\ref{fig:...}`).
- Citações com `\cite{chave}` ou `\citeonline{chave}` de acordo com o estilo bibliográfico.
