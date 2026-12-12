"""
Gera as 3 figuras de alta resolucao (300 DPI) para a apresentacao do artigo
Compasso Cognitivo (padrao visual limpo em fundo branco para encaixe nos slides).
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
os.makedirs(OUT_DIR, exist_ok=True)


def fig1_arquitetura():
    fig, ax = plt.subplots(figsize=(10.5, 6.2), dpi=300)
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 6.2)
    ax.axis("off")
    fig.patch.set_facecolor("#ffffff")

    # Outer edge boundary (100% On-Device / LGPD)
    outer = patches.FancyBboxPatch(
        (0.25, 0.35), 10.0, 5.45,
        boxstyle="round,pad=0.12,rounding_size=0.18",
        facecolor="#f8fafc", edgecolor="#0f766e", linewidth=2.0, linestyle="--"
    )
    ax.add_patch(outer)
    ax.text(
        5.25, 5.62,
        "ESTAÇÃO DE TRABALHO DO APRENDIZ  ·  PROCESSAMENTO 100% LOCAL NA CPU (LGPD / ZERO NUVEM)",
        ha="center", va="center", fontsize=9.5, fontweight="bold", color="#0f766e"
    )

    def box(x, y, w, h, title, lines, fc, ec, tc="#0f172a"):
        rect = patches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle="round,pad=0.06,rounding_size=0.14",
            facecolor=fc, edgecolor=ec, linewidth=1.8
        )
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h - 0.25, title, ha="center", va="center",
                fontsize=9.2, fontweight="bold", color=ec)
        body = "\n".join(lines)
        ax.text(x + w / 2, y + (h - 0.38) / 2, body, ha="center", va="center",
                fontsize=7.8, color=tc, linespacing=1.35)

    # Column 1: Entradas Multimodais
    ax.text(1.75, 5.18, "1. ENTRADAS MULTIMODAIS", ha="center", va="center",
            fontsize=8.5, fontweight="bold", color="#334155")
    box(0.55, 3.35, 2.40, 1.55, "Visão Computacional", [
        "Webcam padrão (RGB)",
        "MediaPipe: 478 pts face/íris",
        "+ 33 articulações corporais",
        "YOLO11n: detecção celular",
        "FACS: 5 estados expressivos"
    ], "#ecfeff", "#0284c7")

    box(0.55, 1.45, 2.40, 1.55, "Telemetria do SO (1 Hz)", [
        "Hooks nativos Win/macOS",
        "App ativo e título de janela",
        "Trocas de contexto / abas",
        "Cadência motora (sem keylogger)",
        "Tempo de inatividade (idle)"
    ], "#f0fdf4", "#059669")

    # Column 2: Motor de Fusão & SRL
    ax.text(5.25, 5.18, "2. MOTOR DE DECISÃO NA BORDA", ha="center", va="center",
            fontsize=8.5, fontweight="bold", color="#334155")
    box(3.75, 2.65, 3.00, 2.25, "Fusão Multimodal & SRL / JITAI", [
        "Correlação olhar + postura + janela",
        "19 métricas visuais + 9 sinais SO",
        "Detecção em tempo real (< 50 ms)",
        "5 Gatilhos Científicos:",
        "• Anti-Celular (>= 7s)  • Fadiga",
        "• Fragmentação  • Travamento  • Recall",
        "Smart Pause (reuniões) & Lazer"
    ], "#fffbeb", "#d97706")

    box(3.75, 0.70, 3.00, 1.55, "Copiloto Local (LLM Opcional)", [
        "Ollama (Llama 3 8B / Gemma 3 4B)",
        "Execução offline (sem upload)",
        "Mentoria metacognitiva formativa",
        "Diagnóstico de gargalos +",
        "Plano de ação em 3 etapas"
    ], "#faf5ff", "#7c3aed")

    # Column 3: Saídas & Autorregulação
    ax.text(8.75, 5.18, "3. INTERVENÇÃO & REFLEXÃO", ha="center", va="center",
            fontsize=8.5, fontweight="bold", color="#334155")
    box(7.55, 3.35, 2.40, 1.55, "Presença Silenciosa", [
        "Widget circular flutuante",
        "Alertas discretos não punitivos",
        "Pausa respiratória 4-4-4",
        "Bloqueio de abas consentido",
        "Feedback: ✓ Acertou / ✕ Errou"
    ], "#fef2f2", "#dc2626")

    box(7.55, 1.45, 2.40, 1.55, "Autorreflexão & Dados", [
        "Painel em 3 abas (Foco,",
        "Desempenho, Autorreflexão)",
        "Banco SQLite 100% local",
        "Relatórios PDF / CSV / JSON",
        "Malha de privacidade (sem vídeo)"
    ], "#eff6ff", "#2563eb")

    # Arrows
    arrow_kw = dict(arrowstyle="-|>,head_length=0.55,head_width=0.35", lw=1.8, color="#475569")
    ax.annotate("", xy=(3.72, 4.05), xytext=(2.98, 4.12), arrowprops=arrow_kw)
    ax.annotate("", xy=(3.72, 3.25), xytext=(2.98, 2.25), arrowprops=arrow_kw)
    ax.annotate("", xy=(5.25, 2.28), xytext=(5.25, 2.63), arrowprops=dict(arrowstyle="<->,head_length=0.45,head_width=0.28", lw=1.6, color="#7c3aed"))
    ax.annotate("", xy=(7.52, 4.12), xytext=(6.78, 4.05), arrowprops=arrow_kw)
    ax.annotate("", xy=(7.52, 2.25), xytext=(6.78, 3.25), arrowprops=arrow_kw)
    ax.annotate("", xy=(7.52, 1.75), xytext=(6.78, 1.45), arrowprops=dict(arrowstyle="-|>,head_length=0.55,head_width=0.35", lw=1.6, color="#7c3aed"))

    # Bottom caption
    ax.text(
        5.25, 0.14,
        "Pipeline arquitetural do Compasso Cognitivo: entradas multimodais na CPU, motor SRL/JITAI e saída formativa com soberania total de dados.",
        ha="center", va="center", fontsize=8.0, style="italic", color="#475569"
    )

    out = os.path.join(OUT_DIR, "fig_arquitetura_compasso.png")
    plt.tight_layout(pad=0.2)
    plt.savefig(out, dpi=300, facecolor="#ffffff")
    plt.close(fig)
    print("Gerado:", out)


def fig2_matriz_comparativa():
    sistemas = [
        "RescueTime\n(Mark et al., 2014)",
        "Rize.io\n(Comercial)",
        "Centered\n(Comercial)",
        "Hutt et al.\n(CHI 2021)",
        "Bosch et al.\n(IEEE TLT 2016)",
        "Sharma et al.\n(LAK 2019)",
        "Compasso Cognitivo\n(Proposto)"
    ]
    criterios = [
        "Rastreamento\nde Janelas",
        "Visão Leve\n(Webcam)",
        "Detecção\nSmartphone",
        "Mentoria IA\nLinguagem",
        "Privacidade\n100% Borda",
        "Latência Real\n(< 50 ms)",
        "Baixo Uso\nCPU/Bat.",
        "Escala\nComercial"
    ]

    # 2=Sim, 1=Parcial, 0=Não, -1=Desconhecido
    data = np.array([
        [2, 0, 0, 0, 0, 2, 2, 2],   # RescueTime
        [2, 0, 0, 1, 0, 2, 2, 2],   # Rize.io
        [2, 0, 0, 1, 0, 2, 2, 2],   # Centered
        [0, 1, 0, 1, 0, 2, -1, 0],  # Hutt 2021
        [0, 2, 0, 0, 0, 1, -1, 0],  # Bosch 2016
        [0, 1, 0, 0, 0, -1, -1, 0], # Sharma 2019
        [2, 2, 2, 2, 2, 2, 1, 0],   # Compasso Cognitivo
    ])

    labels_map = {2: "Sim", 1: "Parcial", 0: "Não", -1: "N/D"}
    color_map = {
        2: "#dcfce7",   # green light
        1: "#fef3c7",   # amber light
        0: "#fee2e2",   # red light
        -1: "#f1f5f9",  # slate light
    }
    text_color_map = {
        2: "#166534",
        1: "#92400e",
        0: "#991b1b",
        -1: "#475569",
    }

    fig, ax = plt.subplots(figsize=(10.2, 5.6), dpi=300)
    fig.patch.set_facecolor("#ffffff")
    ax.set_xlim(-0.05, len(criterios) + 1.85)
    ax.set_ylim(-0.35, len(sistemas) + 1.25)
    ax.axis("off")

    ax.text(
        (len(criterios) + 1.8) / 2, len(sistemas) + 0.92,
        "Matriz Comparativa (Tabela 1 do Artigo) · 8 Eixos Técnicos e Concessões Honestas",
        ha="center", va="center", fontsize=11, fontweight="bold", color="#0f172a"
    )

    col_x0 = 1.85
    # Column headers
    for j, crit in enumerate(criterios):
        rect = patches.Rectangle((col_x0 + j, len(sistemas) - 0.1), 0.96, 0.72,
                                 facecolor="#0f172a", edgecolor="#ffffff", linewidth=1.2)
        ax.add_patch(rect)
        ax.text(col_x0 + j + 0.48, len(sistemas) + 0.26, crit,
                ha="center", va="center", fontsize=7.6, fontweight="bold", color="#f8fafc")

    # Rows
    for i, sys_name in enumerate(sistemas):
        y = (len(sistemas) - 1 - i) * 0.96
        is_us = (i == len(sistemas) - 1)
        row_fc = "#0f766e" if is_us else "#f8fafc"
        row_tc = "#ffffff" if is_us else "#0f172a"
        row_ec = "#0f766e" if is_us else "#cbd5e1"

        lbl_rect = patches.Rectangle((0.0, y), col_x0 - 0.06, 0.88,
                                     facecolor=row_fc, edgecolor=row_ec, linewidth=1.2)
        ax.add_patch(lbl_rect)
        ax.text((col_x0 - 0.06) / 2, y + 0.44, sys_name,
                ha="center", va="center", fontsize=7.8,
                fontweight="bold" if is_us else "normal", color=row_tc)

        for j in range(len(criterios)):
            val = data[i, j]
            cell_ec = "#0f766e" if is_us else "#cbd5e1"
            cell_lw = 1.8 if is_us else 0.9
            rect = patches.Rectangle((col_x0 + j, y), 0.96, 0.88,
                                     facecolor=color_map[val], edgecolor=cell_ec, linewidth=cell_lw)
            ax.add_patch(rect)
            txt = labels_map[val]
            if is_us and j == 6:
                txt = "Parcial†"
            elif is_us and j == 7:
                txt = "Não‡"
            elif i in (3, 5) and j == 1:
                txt = "Parcial*"
            ax.text(col_x0 + j + 0.48, y + 0.44, txt,
                    ha="center", va="center", fontsize=8.2,
                    fontweight="bold", color=text_color_map[val])

    ax.text(
        0.0, -0.22,
        "* Hardware de laboratório (Tobii/EEG).  † Trade-off: 12%–22% CPU em troca de 100% privacidade local.  ‡ Protótipo acadêmico em validação piloto.",
        ha="left", va="center", fontsize=7.5, style="italic", color="#475569"
    )

    out = os.path.join(OUT_DIR, "fig_matriz_comparativa.png")
    plt.tight_layout(pad=0.2)
    plt.savefig(out, dpi=300, facecolor="#ffffff")
    plt.close(fig)
    print("Gerado:", out)


def fig3_telemetria_srl():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 5.2), dpi=300,
                                   gridspec_kw={"width_ratios": [1.15, 1.0]})
    fig.patch.set_facecolor("#ffffff")

    # Left: Quantitative breakdown of captured signals (log-friendly horizontal bars)
    categorias = [
        "Pontos Anatômicos\n(478 Face/Íris + 33 Corpo)",
        "Pontos Geométricos\nde Controle (23+12)",
        "Métricas Numéricas\nde Visão por Amostra",
        "Sinais Agregados do SO\n(Win/macOS, 0 keylogger)",
        "Estados Expressivos\nFaciais (FACS)",
        "Alertas Proativos\n(4 SRL/JITAI + Celular)"
    ]
    valores = [511, 35, 19, 9, 5, 5]
    cores = ["#0284c7", "#0891b2", "#059669", "#7c3aed", "#d97706", "#dc2626"]

    y_pos = np.arange(len(categorias))[::-1]
    bars = ax1.barh(y_pos, valores, color=cores, height=0.62, edgecolor="#0f172a", linewidth=0.6)
    ax1.set_xscale("log")
    ax1.set_xlim(1, 1600)
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(categorias, fontsize=8.3, color="#0f172a", fontweight="bold")
    ax1.set_xlabel("Quantidade captada localmente (escala log)", fontsize=8.5, color="#334155")
    ax1.set_title("Camadas de Telemetria Multimodal (Compasso 4.2 Pro)",
                  fontsize=9.8, fontweight="bold", color="#0f172a", pad=10)
    ax1.grid(axis="x", linestyle="--", alpha=0.4, color="#94a3b8")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    for bar, v in zip(bars, valores):
        ax1.text(v * 1.18, bar.get_y() + bar.get_height() / 2, str(v),
                 va="center", ha="left", fontsize=9.2, fontweight="bold", color="#0f172a")

    # Right: SRL 3-phase cycle + Trade-off box
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.axis("off")
    ax2.set_title("Ciclo SRL (Zimmerman) & Protocolos JITAI",
                  fontsize=9.8, fontweight="bold", color="#0f172a", pad=10)

    fases = [
        (7.4, "1. PREVISÃO (Forethought)", "Meta do bloco, perfil de tarefa e intenção.\nZero configuração rígida de Pomodoro.", "#eff6ff", "#2563eb"),
        (4.3, "2. DESEMPENHO (Performance)", "Monitoramento silencioso a 1 Hz + visão local.\nGatilhos: Anti-Celular (7s), Fadiga (40m), Fragmentação.", "#ecfdf5", "#059669"),
        (1.2, "3. AUTORREFLEXÃO (Self-Reflection)", "Diagnóstico de gargalos, validação humana\n(✓ Acertou / ✕ Errou) e plano em 3 etapas.", "#faf5ff", "#7c3aed"),
    ]
    for y, tit, desc, fc, ec in fases:
        p = patches.FancyBboxPatch((0.4, y), 9.2, 2.2,
                                   boxstyle="round,pad=0.08,rounding_size=0.2",
                                   facecolor=fc, edgecolor=ec, linewidth=1.8)
        ax2.add_patch(p)
        ax2.text(5.0, y + 1.65, tit, ha="center", va="center",
                 fontsize=8.8, fontweight="bold", color=ec)
        ax2.text(5.0, y + 0.72, desc, ha="center", va="center",
                 fontsize=7.7, color="#1e293b", linespacing=1.35)

    # Connecting arrows between phases
    ax2.annotate("", xy=(5.0, 6.58), xytext=(5.0, 7.32),
                 arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.3", lw=1.8, color="#475569"))
    ax2.annotate("", xy=(5.0, 3.48), xytext=(5.0, 4.22),
                 arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.3", lw=1.8, color="#475569"))

    out = os.path.join(OUT_DIR, "fig_telemetria_srl.png")
    plt.tight_layout(pad=0.6)
    plt.savefig(out, dpi=300, facecolor="#ffffff")
    plt.close(fig)
    print("Gerado:", out)


if __name__ == "__main__":
    fig1_arquitetura()
    fig2_matriz_comparativa()
    fig3_telemetria_srl()
