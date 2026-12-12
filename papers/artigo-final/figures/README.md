# Figuras e Gráficos do Artigo (`papers/artigo-final/figures/`)

Coloque nesta pasta todas as imagens, diagramas e gráficos utilizados no artigo científico.

### Boas Práticas:
- Use formatos vetoriais (`.pdf`, `.eps`) ou imagens de alta resolução (`.png`, `.jpg` a 300 DPI).
- No LaTeX, inclua a figura com:
  ```latex
  \begin{figure}[htbp]
    \centering
    \includegraphics[width=0.8\textwidth]{figures/meu_grafico.png}
    \caption{Descrição detalhada da figura.}
    \label{fig:meu_grafico}
  \end{figure}
  ```
