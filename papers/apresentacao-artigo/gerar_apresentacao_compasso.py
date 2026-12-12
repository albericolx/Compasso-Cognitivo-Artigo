"""
Gera a apresentacao editavel em PowerPoint (.pptx, 16:9) do Artigo Cientifico
"Compasso Cognitivo", seguindo o mesmo template visual e estrutural (6 Marcos
das orientacoes AI4Good · UFRPE 2026.2) usado em Sentinela Clandestino.

Saida:
  papers/apresentacao-artigo/Compasso_Cognitivo_Apresentacao_Artigo.pptx
"""

import os
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

# Paleta visual identica ao template aprovado (dark tech elegante)
BG_DARK = RGBColor(9, 13, 22)          # #090d16
CARD_BG = RGBColor(19, 27, 46)         # #131b2e
CARD_ALT = RGBColor(26, 36, 59)        # #1a243b
BORDER = RGBColor(38, 53, 84)          # #263554
WHITE = RGBColor(248, 250, 252)        # #f8fafc
MUTED = RGBColor(148, 163, 184)        # #94a3b8
CYAN = RGBColor(56, 189, 248)          # #38bdf8
EMERALD = RGBColor(16, 185, 129)       # #10b981
EMERALD_L = RGBColor(110, 231, 183)    # #6ee7b7
AMBER = RGBColor(245, 158, 11)         # #f59e0b
RED = RGBColor(239, 68, 68)            # #ef4444
RED_L = RGBColor(252, 165, 165)        # #fca5a5
PURPLE = RGBColor(168, 85, 247)        # #a855f7
PURPLE_L = RGBColor(216, 180, 254)     # #d8b4fe

FONT = "Segoe UI"


def set_slide_bg(slide, color=BG_DARK):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_header(slide, tag_text, title_text, subtitle_text, slide_num, total_slides=9):
    # Tag pill
    tag = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(0.32), Inches(4.8), Inches(0.34))
    tag.fill.solid()
    tag.fill.fore_color.rgb = RGBColor(22, 38, 68)
    tag.line.color.rgb = CYAN
    tag.line.width = Pt(1)
    tf = tag.text_frame
    tf.word_wrap = False
    tf.margin_left = Inches(0.12)
    tf.margin_top = Inches(0.02)
    p = tf.paragraphs[0]
    p.text = tag_text.upper()
    p.font.name = FONT
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = CYAN

    # Slide counter (top right)
    num_box = slide.shapes.add_textbox(Inches(11.3), Inches(0.32), Inches(1.5), Inches(0.34))
    np_ = num_box.text_frame.paragraphs[0]
    np_.text = f"Slide {slide_num} / {total_slides}"
    np_.alignment = PP_ALIGN.RIGHT
    np_.font.name = FONT
    np_.font.size = Pt(10.5)
    np_.font.bold = True
    np_.font.color.rgb = MUTED

    # Title
    tbox = slide.shapes.add_textbox(Inches(0.55), Inches(0.72), Inches(12.2), Inches(0.55))
    tp = tbox.text_frame.paragraphs[0]
    tp.text = title_text
    tp.font.name = FONT
    tp.font.size = Pt(24)
    tp.font.bold = True
    tp.font.color.rgb = WHITE

    # Subtitle
    sbox = slide.shapes.add_textbox(Inches(0.55), Inches(1.24), Inches(12.2), Inches(0.38))
    sp = sbox.text_frame.paragraphs[0]
    sp.text = subtitle_text
    sp.font.name = FONT
    sp.font.size = Pt(12.5)
    sp.font.color.rgb = MUTED

    # Footer bar
    fbox = slide.shapes.add_textbox(Inches(0.55), Inches(7.08), Inches(12.2), Inches(0.3))
    fp = fbox.text_frame.paragraphs[0]
    fp.text = "Compasso Cognitivo · Tecnologias na Educação · UFRPE 2026.2 · José Albérico, Igor Santos, Luis Gomes e Cauã Lira · 09/12/2026"
    fp.font.name = FONT
    fp.font.size = Pt(9.5)
    fp.font.color.rgb = MUTED


def add_card(slide, left, top, width, height, title, bullets, accent_color=CYAN, font_size=12.2):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = accent_color
    card.line.width = Pt(1.25)
    card.adjustments[0] = 0.04

    tf = card.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.22)
    tf.margin_right = Inches(0.20)
    tf.margin_top = Inches(0.16)
    tf.margin_bottom = Inches(0.12)

    p0 = tf.paragraphs[0]
    p0.text = title
    p0.font.name = FONT
    p0.font.size = Pt(14.5)
    p0.font.bold = True
    p0.font.color.rgb = accent_color
    p0.space_after = Pt(8)

    for b in bullets:
        p = tf.add_paragraph()
        p.space_after = Pt(6)
        if isinstance(b, tuple):
            lead, rest = b
            r1 = p.add_run()
            r1.text = "• " + lead + " "
            r1.font.name = FONT
            r1.font.size = Pt(font_size)
            r1.font.bold = True
            r1.font.color.rgb = WHITE

            r2 = p.add_run()
            r2.text = rest
            r2.font.name = FONT
            r2.font.size = Pt(font_size)
            r2.font.color.rgb = RGBColor(203, 213, 225)
        else:
            p.text = "• " + b
            p.font.name = FONT
            p.font.size = Pt(font_size)
            p.font.color.rgb = RGBColor(203, 213, 225)
    return card


def set_notes(slide, text):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = text


def main():
    pasta_saida = os.path.dirname(os.path.abspath(__file__))
    raiz_ws = os.path.dirname(os.path.dirname(pasta_saida))
    caminho_pptx = os.path.join(pasta_saida, "Compasso_Cognitivo_Apresentacao_Artigo.pptx")

    logo_path = os.path.join(
        raiz_ws, "code", "prob-tech-fit-cp01-evolucao", "divulgacao", "Compasso_Instagram_Perfil_Dark.png"
    )
    fig_arq = os.path.join(pasta_saida, "figures", "fig_arquitetura_compasso.png")
    fig_mat = os.path.join(pasta_saida, "figures", "fig_matriz_comparativa.png")
    fig_srl = os.path.join(pasta_saida, "figures", "fig_telemetria_srl.png")

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1 · CAPA
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_slide_bg(s1)

    if os.path.exists(logo_path):
        s1.shapes.add_picture(logo_path, Inches(0.85), Inches(1.55), width=Inches(3.6), height=Inches(3.6))

    pill = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(4.9), Inches(1.45), Inches(6.2), Inches(0.42))
    pill.fill.solid()
    pill.fill.fore_color.rgb = RGBColor(16, 46, 38)
    pill.line.color.rgb = EMERALD
    p = pill.text_frame.paragraphs[0]
    p.text = "  TECNOLOGIAS NA EDUCAÇÃO (UFRPE) · APRESENTAÇÃO DO ARTIGO"
    p.font.name = FONT
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = EMERALD_L

    tb = s1.shapes.add_textbox(Inches(4.9), Inches(2.05), Inches(7.9), Inches(2.2))
    tf = tb.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.text = "Compasso Cognitivo"
    p1.font.name = FONT
    p1.font.size = Pt(42)
    p1.font.bold = True
    p1.font.color.rgb = WHITE

    p2 = tf.add_paragraph()
    p2.text = "Ambiente Inteligente de Hiperfoco, Telemetria Multimodal na Borda e Mentoria Metacognitiva para Aprendizagem Autorregulada"
    p2.font.name = FONT
    p2.font.size = Pt(17)
    p2.font.color.rgb = CYAN
    p2.space_before = Pt(8)

    meta = s1.shapes.add_textbox(Inches(4.9), Inches(4.55), Inches(7.9), Inches(1.9))
    mtf = meta.text_frame
    mtf.word_wrap = True
    for line, col, sz, bld in [
        ("Autores: José Albérico Rocha da Silva, Igor Alexandre da Silva Santos,", WHITE, 13.5, True),
        ("Luis Eduardo Tavares Gomes da Silva e Cauã da Cunha Lira", WHITE, 13.5, True),
        ("Universidade Federal Rural de Pernambuco (UFRPE) · Prof. Lucas Silva (2026.2)", MUTED, 12.2, False),
        ("Padrão Editorial: SBC (SBIE / WIE) · Grupo Zeta · 09/12/2026", EMERALD_L, 12, True),
    ]:
        pm = mtf.add_paragraph() if mtf.paragraphs[0].text else mtf.paragraphs[0]
        pm.text = line
        pm.font.name = FONT
        pm.font.size = Pt(sz)
        pm.font.bold = bld
        pm.font.color.rgb = col
        pm.space_after = Pt(4)

    set_notes(s1, (
        "Boa noite à banca e aos colegas. Apresentamos o artigo científico do Compasso Cognitivo — um ambiente inteligente "
        "de hiperfoco, telemetria multimodal 100% na borda e mentoria metacognitiva voltado à aprendizagem autorregulada. "
        "Nosso trabalho foi desenvolvido pelo Grupo Zeta na disciplina de Tecnologias na Educação (UFRPE 2026.2) e conecta "
        "rigor científico em Informática na Educação a um produto executável real já em uso."
    ))

    # =========================================================================
    # SLIDE 2 · MARCO 0: VEÍCULO, ARTIGO BASE E ORIGEM DAS SEÇÕES
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    set_slide_bg(s2)
    add_header(s2, "Marco 0 · Setup do Artigo", "Veículo Alvo, Artigo Base e Origem das Seções",
               "Estruturação acadêmica em padrão SBC conectada aos artefatos versionados no Git e ao protótipo 4.2 Pro", 2)

    add_card(s2, 0.55, 1.80, 5.95, 4.95, "📄 Veículo, Artigo Base e Rigor Editorial", [
        ("Veículo Alvo:", "SBC — Sociedade Brasileira de Computação (sbc.sty, formato oficial SBIE/WIE)."),
        ("Artigo Base (Concorrente Mais Próximo):", "Hutt et al. (ACM CHI 2021) — Breaking Out of the Lab: eye-tracking em sala de aula para mitigar mind wandering com feedback adaptativo."),
        ("Compilação Autônoma:", "Artigo em LaTeX (Overleaf + repositório local, 7 páginas, tabela comparativa de 8 eixos e 0 erros)."),
        ("Zero Alucinação Bibliográfica:", "10 referências científicas conferidas via DOI (ACM CHI, IEEE TLT, LAK, Frontiers, Springer BRM, Routledge)."),
    ], accent_color=CYAN)

    add_card(s2, 6.80, 1.80, 5.95, 4.95, "🗺️ Mapa do Artigo (Artefato → Seção)", [
        ("Marco 1 · Introdução:", "Fragmentação atencional (Mark et al., 2008/2014), ilusão de foco, SRL (Zimmerman/Winne) e contribuição."),
        ("Marco 2 · Trabalhos Relacionados ← va2/cmp.md:", "10 ferramentas comerciais + 10 artigos científicos sintetizados em matriz de 8 eixos com concessões honestas."),
        ("Marco 3 · Método & Arquitetura:", "Pipeline multimodal na CPU (MediaPipe/FACS + YOLO11n + hooks do SO + motor SRL/JITAI + Ollama local)."),
        ("Marco 4 · Protocolo de Avaliação:", "Validação de bancada (latência/CPU), 5 gatilhos científicos e piloto ecológico de 2 semanas com feedback humano."),
        ("Marco 5/6 · Produto Real & Submissão:", "Compasso 4.2 Pro (Windows/macOS), extensão de navegador, widget flutuante e relatórios PDF/CSV/JSON."),
    ], accent_color=EMERALD)

    set_notes(s2, (
        "Seguindo o Marco 0, formatamos o artigo no padrão oficial da Sociedade Brasileira de Computação (SBC) e adotamos "
        "Hutt et al. (CHI 2021) como nosso concorrente acadêmico mais próximo. Todas as 10 referências do artigo foram "
        "verificadas por DOI, sem alucinação bibliográfica, e cada seção nasce diretamente dos artefatos versionados do grupo."
    ))

    # =========================================================================
    # SLIDE 3 · MARCO 1: INTRODUÇÃO (4 MOVIMENTOS)
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    set_slide_bg(s3)
    add_header(s3, "Marco 1 · Introdução", "Os 4 Movimentos: Problema, Lacuna, Proposta e Contribuição",
               "Do custo invisível da fragmentação atencional à autorregulação multimodal na borda", 3)

    add_card(s3, 0.55, 1.75, 5.95, 2.40, "1. O Problema (Aprendizagem Autodirigida)", [
        ("Custo Cognitivo Real (Mark et al., CHI 2008/2014):", "Cada interrupção exige em média 23 min e 15 s para restabelecer o foco original, elevando estresse e fadiga."),
        ("Ilusão de Foco:", "Estudantes, pesquisadores e profissionais em lifelong learning perdem até 2/3 do tempo em alternância de abas neutras sem avanço conceitual."),
    ], accent_color=RED, font_size=11.8)

    add_card(s3, 6.80, 1.75, 5.95, 2.40, "2. O que se Usa Hoje e Onde Falha", [
        ("Ferramentas Comerciais:", "Bloqueadores cegos (Freedom, Forest) são punitivos; rastreadores (RescueTime, Rize.io) são retrospectivos e enviam dados privados à nuvem."),
        ("Literatura MMLA de Laboratório:", "Sistemas de alta precisão (Tobii eye-tracker, EEG) são caros e invasivos, inviáveis para o estudo autônomo cotidiano."),
    ], accent_color=AMBER, font_size=11.8)

    add_card(s3, 0.55, 4.35, 5.95, 2.45, "3. A Proposta e o Óbvio Abandonado", [
        ("Ideia Óbvia Abandonada:", "Cronômetro Pomodoro rígido (25/5 fixos) e censura autoritária — o usuário se sente vigiado e abandona o app."),
        ("Virada Pedagógica (SRL):", "Transformar sinais brutos em consciência metacognitiva no ritmo real do aprendiz, com 100% de privacidade local."),
    ], accent_color=EMERALD, font_size=11.8)

    add_card(s3, 6.80, 4.35, 5.95, 2.45, "4. Contribuição Central do Artigo", [
        ("Telemetria Multimodal na Borda:", "Correlaciona janelas e cadência motora (SO) com olhar, postura e celular em webcams comuns, 100% na CPU."),
        ("Mentoria Formativa Local (Ollama):", "Prescreve pausas respiratórias 4-4-4, travas consentidas e planos em 3 etapas com soberania total de dados (LGPD)."),
    ], accent_color=CYAN, font_size=11.8)

    set_notes(s3, (
        "Na Introdução estruturamos os 4 movimentos: partimos da evidência de Mark et al. (23 minutos e 15 segundos para "
        "retomar o foco após uma interrupção) e da ilusão de foco no estudo autodirigido. Mostramos a lacuna entre softwares "
        "comerciais invasivos/punitivos e sensores de laboratório caros. Abandonamos o bloqueio autoritário e o Pomodoro fixo "
        "para propor o Compasso Cognitivo: telemetria multimodal na borda acoplada a mentoria metacognitiva local."
    ))

    # =========================================================================
    # SLIDE 4 · MARCO 2: TRABALHOS RELACIONADOS
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    set_slide_bg(s4)
    add_header(s4, "Marco 2 · Trabalhos Relacionados", "Estado da Arte em 3 Abordagens, Diferencial e Concessões",
               "Síntese crítica da indústria e da literatura MMLA/SRL com reconhecimento explícito de trade-offs", 4)

    add_card(s4, 0.55, 1.75, 4.0, 3.20, "1. Ferramentas Comerciais", [
        ("Base:", "RescueTime (Mark et al., 2014), Rize.io, Centered."),
        ("Foco:", "Auditoria de janelas/apps, escore de foco e bloqueio de notificações."),
        ("Limitação:", "Retrospectivos, ignoram olhar/postura/celular e dependem de nuvem corporativa."),
    ], accent_color=CYAN, font_size=11.5)

    add_card(s4, 4.70, 1.75, 4.0, 3.20, "2. Visão Diagnóstica (Webcam)", [
        ("Base:", "Bosch et al. (IEEE TLT 2016) e Hutt et al. (BRM 2024)."),
        ("Foco:", "Engajamento e mind wandering via webcams padrão de consumidor."),
        ("Limitação:", "Predição diagnóstica offline/estudo de leitura, sem tutoria adaptativa nem hooks de SO."),
    ], accent_color=AMBER, font_size=11.5)

    add_card(s4, 8.85, 1.75, 3.90, 3.20, "3. MMLA Ativo de Laboratório", [
        ("Base:", "Hutt et al. (CHI 2021 — concorrente mais próximo) e Sharma et al. (LAK 2019)."),
        ("Foco:", "Intervenção em tempo real com eye-tracking Tobii e EEG."),
        ("Limitação:", "Hardware proprietário caro e invasivo; não audita multitarefa do SO."),
    ], accent_color=PURPLE, font_size=11.5)

    add_card(s4, 0.55, 5.12, 6.0, 1.72, "✅ Quadrante Único do Compasso Cognitivo", [
        ("Fusão Borda + Soberania:", "Único a fundir hooks do SO + visão em webcam comum (gaze, postura, celular) + mentoria em linguagem local, com zero envio de vídeo à nuvem."),
    ], accent_color=EMERALD, font_size=11.6)

    add_card(s4, 6.75, 5.12, 6.0, 1.72, "⚖️ Concessões Honestas (Onde Perdemos/Empatamos)", [
        ("CPU/Bateria (Parcial):", "Inferência local eleva uso de CPU para 12%–22% — trade-off assumido em prol da privacidade total."),
        ("Escala Comercial (Não):", "Protótipo de pesquisa em validação piloto, sem a base de milhares de usuários do RescueTime."),
    ], accent_color=RED, font_size=11.6)

    set_notes(s4, (
        "Agrupamos o estado da arte em três frentes: ferramentas comerciais (que ignoram o corpo e mandam dados para a nuvem), "
        "estudos de visão diagnóstica em webcam (como Bosch 2016 e Hutt 2024, que validam a viabilidade de webcams comuns mas "
        "não fecham o ciclo de intervenção) e sistemas MMLA de laboratório (Hutt 2021 e Sharma 2019, dependentes de Tobii e EEG). "
        "O Compasso ocupa um quadrante único, assumindo honestamente o trade-off de 12 a 22% de CPU e o estágio de protótipo piloto."
    ))

    # =========================================================================
    # SLIDE 5 · MARCO 3: MÉTODO E ARQUITETURA NA BORDA
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    set_slide_bg(s5)
    add_header(s5, "Marco 3 · Método e Arquitetura", "Arquitetura Multimodal na Borda (Recebe X → Faz Y → Produz W)",
               "Pipeline 100% local na CPU: visão computacional leve + telemetria do SO + motor SRL/JITAI + copiloto local", 5)

    img_bg = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(1.72), Inches(8.15), Inches(5.12))
    img_bg.fill.solid()
    img_bg.fill.fore_color.rgb = RGBColor(255, 255, 255)
    img_bg.line.color.rgb = CYAN
    img_bg.line.width = Pt(1.2)
    img_bg.adjustments[0] = 0.03

    if os.path.exists(fig_arq):
        s5.shapes.add_picture(fig_arq, Inches(0.68), Inches(1.86), width=Inches(7.88))

    add_card(s5, 8.92, 1.72, 3.85, 5.12, "⚙️ Fluxo por Componente (v4.2 PRO)", [
        ("1. Visão Local (511 pts):", "MediaPipe + WebGL (478 face/íris + 33 corpo) + FACS + Eco FPS adaptativo → 0 vídeo gravado."),
        ("2. Hooks do SO (1 Hz):", "Captura janela ativa, trocas, idle e cadência (9 sinais agregados, zero keylogger) em Win/macOS."),
        ("3. Motor SRL / JITAI:", "Anti-celular (> 7s), 4 protocolos científicos (60s) e Smart Pause automático (Meet, Zoom, Teams)."),
        ("4. IA Opcional (Ollama):", "Padrão funciona 100% sem LLM; suporta gemma3:4b / Llama 3 local se desejado."),
        ("5. Interface Alba (3 Abas):", "1. Estudo, 2. Desempenho, 3. Melhoria + Widget Relógio + Mentor Científico."),
    ], accent_color=EMERALD, font_size=10.8)

    set_notes(s5, (
        "Aqui mostramos a arquitetura completa da v4.2 PRO na borda. O sistema recebe dois fluxos simultâneos na CPU do "
        "usuário: a webcam padrão via MediaPipe + WebGL (mapeando 511 pontos anatômicos com Eco FPS adaptativo, sem gravar "
        "vídeo) e os hooks nativos do sistema operacional a 1 Hz (9 sinais agregados, zero keylogger). O motor em Python + "
        "SQLite cruza esses dados para disparar o alerta anti-celular (> 7s), 4 protocolos de micro-práticas de 60s e o "
        "Smart Pause em reuniões, com IA local opcional via Ollama (gemma3:4b)."
    ))

    # =========================================================================
    # SLIDE 6 · MARCO 4: DESENHO DA AVALIAÇÃO E PROTOCOLOS DE TESTE
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    set_slide_bg(s6)
    add_header(s6, "Marco 4 · Protocolo Experimental", "Validação em 3 Rodadas: Usabilidade, Uso Real e Piloto UFRPE",
               "Método Think Aloud na v1, validação ecológica em trabalho real na v4.2 PRO e piloto de 2 semanas", 6)

    add_card(s6, 0.55, 1.75, 4.0, 3.35, "Rodada 1 · Think Aloud (v1)", [
        ("Participantes (n = 3):", "Jaime (Arquiteto), Rodrigo (Professor) e Lucas (Desenvolvedor) — escala 1 a 5."),
        ("Gargalos Detectados:", "Cliques sem resposta visual (1,7/5), fluxo confuso (1,7/5) e fechamento fraco (2,7/5)."),
        ("Ação na v4.2 PRO:", "Redesign Alba em 3 abas fixas (Estudo, Desempenho, Melhoria) + PDF direto."),
    ], accent_color=EMERALD, font_size=11.2)

    add_card(s6, 4.70, 1.75, 4.0, 3.35, "Rodada 2 · Uso Real (v4.2 PRO)", [
        ("Sessão Real:", "68 min de trabalho real, 77 trocas de janela e 19 min de visão local sem gravar vídeo."),
        ("5 Gatilhos JITAI:", "Anti-celular (> 7s, pitch > 21°), Fadiga, Trocas excessivas, Travamento e Retomada."),
        ("Validação Humana:", "Botões Acertamos? ✓ Sim / ✕ Não em cada alerta + loop Fez sentido / Ajustar."),
    ], accent_color=CYAN, font_size=11.2)

    add_card(s6, 8.85, 1.75, 3.90, 3.35, "Rodada 3 · Piloto (Próximos 30d)", [
        ("Amostra Alvo:", "Piloto de 2 semanas com 10 a 15 pessoas da UFRPE em rotina real de estudo/trabalho."),
        ("Métricas:", "Redução de trocas de janela, foco contínuo e repetição do questionário de usabilidade."),
        ("Evolução:", "Classificação automática fora de IDEs + instalador assinado Win/macOS."),
    ], accent_color=PURPLE, font_size=11.2)

    add_card(s6, 0.55, 5.25, 12.2, 1.60, "🛡️ Ética, Origem e Proteção de Contexto (De Vigilância para Autonomia)", [
        ("Origem da Ideia:", "Nasceu de um debate em sala sobre câmeras de vigilância institucional em escolas da China — invertemos o paradigma para uso individual e 100% local."),
        ("Smart Pause & Calibração:", "Silencia avisos e libera webcam no Meet, Zoom e Teams; calibração individual em 5 alvos de olhar na tela; exportação JSON sem dados pessoais (LGPD)."),
    ], accent_color=AMBER, font_size=11.2)

    set_notes(s6, (
        "No Marco 4 apresentamos nosso protocolo em três rodadas. Na Rodada 1, aplicamos Think Aloud com três perfis reais "
        "(arquiteto, professor e desenvolvedor), onde notas baixas de 1,7/5 guiaram o redesign completo para as 3 abas fixas "
        "da v4.2 PRO. Na Rodada 2, validamos a v4.2 em 68 minutos de uso real no trabalho com votação direta Sim/Não nos "
        "alertas. E na Rodada 3 planejamos o piloto de 2 semanas com 10 a 15 pessoas da UFRPE."
    ))

    # =========================================================================
    # SLIDE 7 · MARCO 5: RESULTADOS E MATRIZ COMPARATIVA
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    set_slide_bg(s7)
    add_header(s7, "Marco 5 · Resultados e Comparação", "Matriz Comparativa (Tabela 1) e Resultados da v4.2 PRO",
               "Comparação em 8 critérios técnicos + evidências empíricas das Rodadas 1 e 2 em uso real", 7)

    img_bg2 = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(1.72), Inches(8.15), Inches(5.12))
    img_bg2.fill.solid()
    img_bg2.fill.fore_color.rgb = RGBColor(255, 255, 255)
    img_bg2.line.color.rgb = EMERALD
    img_bg2.line.width = Pt(1.2)
    img_bg2.adjustments[0] = 0.03

    if os.path.exists(fig_mat):
        s7.shapes.add_picture(fig_mat, Inches(0.65), Inches(2.02), width=Inches(7.95))

    add_card(s7, 8.92, 1.72, 3.85, 5.12, "✅ Resultados Reais (v4.2 PRO)", [
        ("Rodada 2 — 3/3 Alertas Úteis (100%):", "Em 68 min de trabalho real (77 trocas), 2 alertas anti-celular e 1 de fadiga foram validados pelo usuário."),
        ("Redesign Validado (Alba):", "Acesso rápido local em 1 clique, 3 abas fixas (Estudo, Desempenho, Melhoria) e Widget Relógio."),
        ("Micro-Práticas (60s):", "Mentor Científico com regra 20-20-20, postura e respiração 4-4-4."),
        ("Multiplataforma Portátil:", "Windows (Compasso.exe) e macOS, offline, com relatórios PDF/CSV/JSON."),
        ("Limite Descoberto (0/100):", "No perfil Programação, Planilhas/SUAP no Chrome caíram como Neutro."),
    ], accent_color=EMERALD, font_size=10.8)

    set_notes(s7, (
        "Esta matriz traduz a Tabela 1 do artigo, mostrando o quadrante único do Compasso. Ao lado destacamos os resultados "
        "concretos já obtidos na v4.2 PRO: em 68 minutos de uso real com 77 trocas de janela e 19 minutos de visão local, "
        "100% dos alertas disparados (3 de 3 — dois anti-celular e um de fadiga) foram validados como úteis pelo usuário. "
        "Também registramos com transparência o limite descoberto na classificação fora de IDEs."
    ))

    # =========================================================================
    # SLIDE 8 · MARCO 5 (CONT.): TELEMETRIA, CICLO SRL & LIMITAÇÕES HONESTAS
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    set_slide_bg(s8)
    add_header(s8, "Marco 5 · Discussão e Limitações", "Telemetria Quantitativa, Ciclo SRL e o que NÃO Permite Concluir",
               "Transparência científica: o que os testes reais comprovaram e o que precisa evoluir nos próximos 30 dias", 8)

    img_bg3 = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(1.72), Inches(7.75), Inches(5.12))
    img_bg3.fill.solid()
    img_bg3.fill.fore_color.rgb = RGBColor(255, 255, 255)
    img_bg3.line.color.rgb = CYAN
    img_bg3.line.width = Pt(1.2)
    img_bg3.adjustments[0] = 0.03

    if os.path.exists(fig_srl):
        s8.shapes.add_picture(fig_srl, Inches(0.65), Inches(2.22), width=Inches(7.55))

    add_card(s8, 8.50, 1.72, 4.25, 2.45, "📊 O que Observamos na Prática", [
        ("Alertas Precisos (3/3):", "O cruzamento de 511 pontos locais + 9 sinais do SO detectou celular e fadiga no dia real sem gravar vídeo."),
        ("Ciclo SRL Fechado:", "Curva de foco (ex.: 855 min reais), blocos de Fluxo vs. Fugas e plano Como Evitar operam na mesma tela."),
    ], accent_color=CYAN, font_size=10.9)

    add_card(s8, 8.50, 4.35, 4.25, 2.49, "⚠️ O que NÃO Permite Concluir", [
        ("Trabalho Fora de IDE (0/100):", "No perfil Programação, Planilhas e SUAP no Chrome ainda caem como Neutro — exige ampliar regras web."),
        ("Escala & Diagnóstico:", "Não é ferramenta clínica (óculos/luz afetam gaze) e ganhos longitudinais aguardam o piloto de 2 semanas (10–15 pessoas)."),
    ], accent_color=RED, font_size=10.9)

    set_notes(s8, (
        "No gráfico da esquerda resumimos as camadas captadas localmente pela v4.2 PRO: 511 pontos anatômicos, 35 pontos de "
        "controle, 19 métricas visuais, 9 sinais do SO, 5 estados FACS e 5 alertas proativos integrados ao ciclo de Zimmerman. "
        "Com honestidade científica, apontamos exatamente o que não podemos concluir ainda: a classificação fora de IDEs "
        "precisa ser expandida (Planilhas/SUAP caíram como Neutro) e o impacto longitudinal será medido no piloto de 2 semanas."
    ))

    # =========================================================================
    # SLIDE 9 · MARCO 6: SÍNTESE EM 5 MOVIMENTOS & ENTREGAS CLICÁVEIS
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    set_slide_bg(s9)
    add_header(s9, "Marco 6 · Conclusão e Entregas", "Síntese em 5 Movimentos, Produto v4.2 PRO e Demo ao Vivo",
               "Artigo SBC, Compasso 4.2 PRO (Alba) operacional, resultados das Rodadas 1–2 e plano de 30 dias", 9)

    add_card(s9, 0.55, 1.75, 6.25, 5.05, "📝 Resumo do Artigo (5 Movimentos)", [
        ("1. Problema:", "Dispersão digital, task switching (23m15s de retomada) e ilusão de foco sabotam a aprendizagem autodirigida."),
        ("2. Proposta:", "Compasso Cognitivo v4.2 PRO — copiloto local de ritmo (Alba), sem vigilância institucional e sem nuvem."),
        ("3. Método:", "511 pontos locais (MediaPipe/FACS) + 9 sinais do SO + motor SRL/JITAI (4 micro-práticas de 60s + anti-celular)."),
        ("4. Resultados:", "3 testes Think Aloud guiaram o redesign; 68 min de uso real validaram 3/3 alertas (100%) e revelaram limite fora de IDE."),
        ("5. Próximo Passo:", "Expandir classificação web, rodar piloto de 2 semanas (10–15 pessoas UFRPE) e distribuir instalador assinado."),
    ], accent_color=EMERALD, font_size=11.5)

    # Card direito do Slide 9 com HYPERLINKS REAIS CLICÁVEIS no PowerPoint
    card9 = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.05), Inches(1.75), Inches(5.70), Inches(5.05))
    card9.fill.solid()
    card9.fill.fore_color.rgb = CARD_BG
    card9.line.color.rgb = CYAN
    card9.line.width = Pt(1.25)
    card9.adjustments[0] = 0.04

    tf9 = card9.text_frame
    tf9.word_wrap = True
    tf9.vertical_anchor = MSO_ANCHOR.TOP
    tf9.margin_left = Inches(0.22)
    tf9.margin_right = Inches(0.20)
    tf9.margin_top = Inches(0.16)
    tf9.margin_bottom = Inches(0.12)

    p9_0 = tf9.paragraphs[0]
    p9_0.text = "🚀 Entregas Oficiais Clicáveis (09/12/2026)"
    p9_0.font.name = FONT
    p9_0.font.size = Pt(14.5)
    p9_0.font.bold = True
    p9_0.font.color.rgb = CYAN
    p9_0.space_after = Pt(10)

    entregas_links = [
        ("Artigo Científico no Overleaf (Padrão SBC):", "pt.overleaf.com/project/6af4baf23ec1327b78072975", "https://pt.overleaf.com/project/6af4baf23ec1327b78072975"),
        ("Repositório GitHub do Grupo Zeta:", "github.com/grupo-zeta/prob-tech-fit-cp01", "https://github.com/grupo-zeta/prob-tech-fit-cp01"),
        ("Branch Oficial v4.2 PRO (Alba + Testes):", "feat/evolucao-srl-ux-acessivel (código, guia pitch e executável)", "https://github.com/grupo-zeta/prob-tech-fit-cp01/tree/feat/evolucao-srl-ux-acessivel"),
        ("Landing Page Oficial (Netlify):", "compasso-cognitivo.netlify.app", "https://compasso-cognitivo.netlify.app"),
        ("Aplicação Local ao Vivo (Compasso 4.2 PRO):", "http://127.0.0.1:8765 (Painel Alba + Widget + Câmera Local)", "http://127.0.0.1:8765"),
        ("Estúdio Web Alba (Local):", "http://127.0.0.1:8765/site.html", "http://127.0.0.1:8765/site.html"),
    ]

    for titulo_item, texto_link, url_real in entregas_links:
        p = tf9.add_paragraph()
        p.space_after = Pt(8)
        r1 = p.add_run()
        r1.text = "• " + titulo_item + "\n   "
        r1.font.name = FONT
        r1.font.size = Pt(11.0)
        r1.font.bold = True
        r1.font.color.rgb = WHITE

        r2 = p.add_run()
        r2.text = texto_link
        r2.font.name = FONT
        r2.font.size = Pt(10.5)
        r2.font.bold = True
        r2.font.underline = True
        r2.font.color.rgb = EMERALD_L
        r2.hyperlink.address = url_real

    set_notes(s9, (
        "Encerramos no Marco 6 com a síntese em cinco movimentos: problema real da dispersão digital, proposta de copiloto "
        "local sem culpa, método multimodal na borda, resultados técnicos consolidados no Compasso 4.2 Pro e conclusão "
        "voltada ao piloto de duas semanas. Todos os links do artigo SBC, repositório do Grupo Zeta, landing page e "
        "aplicação ao vivo estão clicáveis aqui. Muito obrigado e ficamos à disposição para a demonstração ao vivo e perguntas!"
    ))

    prs.save(caminho_pptx)
    print(f"Apresentação editável salva com sucesso em: {caminho_pptx}")
    print(f"Total de slides gerados: {len(prs.slides)}")


if __name__ == "__main__":
    main()
