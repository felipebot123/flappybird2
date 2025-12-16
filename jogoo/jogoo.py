import pygame
import sys
import random

pygame.init()

# =========================
# CONFIGURAÇÕES GERAIS
# =========================
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
FPS = 60

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Quiz Challenge - Jogo de Perguntas")

clock = pygame.time.Clock()

# =========================
# TEMPOS (AJUSTADOS)
# =========================
TEMPO_ESPERA_RESPOSTA = FPS * 2   # 2 segundos para feedback
TEMPO_FEEDBACK_VISIVEL = FPS * 2

# =========================
# CORES (COMPLETO)
# =========================
WHITE = (255, 255, 255)
BLACK = (30, 30, 30)
BLUE = (60, 120, 220)
GREEN = (50, 180, 80)
RED = (220, 70, 70)
YELLOW = (255, 200, 50)
PURPLE = (160, 80, 220)
ORANGE = (255, 140, 50)
GRAY = (190, 190, 190)
LIGHT_BLUE = (220, 235, 255)
LIGHT_GREEN = (220, 255, 220)
LIGHT_RED = (255, 220, 220)
LIGHT_YELLOW = (255, 255, 200)
DARK_BLUE = (30, 60, 120)
DARK_GREEN = (30, 130, 60)
DARK_RED = (180, 40, 40)

# CORES ADICIONAIS QUE ESTAVAM FALTANDO
GOLD = (255, 215, 0)        # Cor dourada
MAGENTA = (200, 80, 160)    # Cor magenta
CYAN = (0, 180, 180)        # Cor ciano

# =========================
# FONTES (AJUSTADAS)
# =========================
title_font = pygame.font.SysFont("arial", 48, bold=True)
subtitle_font = pygame.font.SysFont("arial", 32)
question_font = pygame.font.SysFont("arial", 28)
option_font = pygame.font.SysFont("arial", 22)
info_font = pygame.font.SysFont("arial", 18)
feedback_font = pygame.font.SysFont("arial", 42, bold=True)
score_font = pygame.font.SysFont("arial", 30, bold=True)
small_font = pygame.font.SysFont("arial", 16)

# =========================
# FUNÇÃO TEXTO QUEBRADO
# =========================
def draw_wrapped_text(surface, text, font, color, rect, align="left", max_lines=None):
    words = text.split(" ")
    lines = []
    current = ""

    for word in words:
        test = f"{current} {word}" if current else word
        if font.size(test)[0] <= rect.width - 40:
            current = test
        else:
            lines.append(current)
            current = word

    if current:
        lines.append(current)

    if max_lines:
        lines = lines[:max_lines]

    y = rect.top + 15
    for line in lines:
        render = font.render(line, True, color)
        if align == "center":
            x = rect.centerx - render.get_width() // 2
        else:
            x = rect.left + 20
        surface.blit(render, (x, y))
        y += font.get_height() + 5

    return y

# =========================
# CLASSES
# =========================
class Pergunta:
    def __init__(self, texto, opcoes, correta, categoria, dificuldade, explicacao=""):
        self.texto = texto
        self.opcoes = opcoes
        self.correta = correta
        self.categoria = categoria
        self.dificuldade = dificuldade
        self.explicacao = explicacao

class Fase:
    def __init__(self, numero, nome, qtd_perguntas, tempo_limite, cor):
        self.numero = numero
        self.nome = nome
        self.qtd_perguntas = qtd_perguntas
        self.tempo_limite = tempo_limite
        self.cor = cor
        self.perguntas = []
        self.pergunta_atual = 0
        self.acertos = 0
        self.concluida = False

    def add_pergunta(self, pergunta):
        self.perguntas.append(pergunta)

    def get_pergunta_atual(self):
        if self.pergunta_atual < len(self.perguntas):
            return self.perguntas[self.pergunta_atual]
        return None

    def responder(self, indice):
        pergunta = self.get_pergunta_atual()
        if not pergunta:
            return False
        
        acertou = (indice == pergunta.correta)
        if acertou:
            self.acertos += 1
        
        self.pergunta_atual += 1
        if self.pergunta_atual >= len(self.perguntas):
            self.concluida = True
        
        return acertou

class JogoQuiz:
    def __init__(self):
        self.estado = "menu"
        self.fases = []
        self.fase_atual = 0
        self.vidas = 3
        self.pontuacao = 0
        self.perguntas_respondidas = 0
        self.acertos_totais = 0
        
        self.feedback = ""
        self.feedback_explicacao = ""
        self.mostrar_feedback = False
        self.tempo_feedback = 0
        self.opcao_selecionada = None
        self.resposta_certa = False
        
        self.opcao_rects = []
        
        self.criar_fases()
    
    def criar_fases(self):
        # Fase 1
        fase1 = Fase(1, "Fase Inicial", 5, 30, (240, 250, 255))
        fase1.add_pergunta(Pergunta(
            "Qual é o maior planeta do sistema solar?",
            ["Terra", "Marte", "Júpiter", "Saturno"],
            2, "Ciência", 1,
            "Júpiter é o maior planeta do sistema solar."
        ))
        fase1.add_pergunta(Pergunta(
            "Em que ano o Brasil foi descoberto pelos portugueses?",
            ["1492", "1500", "1520", "1450"],
            1, "História", 1,
            "O Brasil foi descoberto em 1500."
        ))
        fase1.add_pergunta(Pergunta(
            "Qual é a capital da França?",
            ["Londres", "Berlim", "Paris", "Madri"],
            2, "Geografia", 1,
            "Paris é a capital da França."
        ))
        fase1.add_pergunta(Pergunta(
            "Quem pintou a Mona Lisa?",
            ["Van Gogh", "Picasso", "Leonardo da Vinci", "Michelangelo"],
            2, "Arte", 1,
            "Leonardo da Vinci pintou a Mona Lisa."
        ))
        fase1.add_pergunta(Pergunta(
            "Quantos jogadores tem um time de futebol em campo?",
            ["10", "11", "12", "9"],
            1, "Esportes", 1,
            "Um time de futebol tem 11 jogadores."
        ))
        
        # Fase 2 - CORRIGIDO: removido caractere estranho
        fase2 = Fase(2, "Fase Intermediária", 6, 25, (255, 250, 240))
        fase2.add_pergunta(Pergunta(
            "Qual elemento químico tem o símbolo 'O' na tabela periódica?",
            ["Ouro", "Oxigênio", "Ósmio", "Óxido"],
            1, "Ciência", 2,
            "O oxigênio tem símbolo O."
        ))
        fase2.add_pergunta(Pergunta(
            "Quem foi o primeiro presidente do Brasil após a Proclamação da República?",
            ["Getúlio Vargas", "Dom Pedro II", "Deodoro da Fonseca", "Juscelino Kubitschek"],
            2, "História", 2,
            "Deodoro da Fonseca foi o primeiro presidente."
        ))
        fase2.add_pergunta(Pergunta(
            "Qual é o maior oceano do mundo em área?",
            ["Oceano Atlântico", "Oceano Índico", "Oceano Ártico", "Oceano Pacífico"],
            3, "Geografia", 2,
            "O Oceano Pacífico é o maior oceano."
        ))
        fase2.add_pergunta(Pergunta(
            "Qual filme ganhou o Oscar de Melhor Filme em 1994?",
            ["Forrest Gump", "Pulp Fiction", "O Rei Leão", "Lista de Schindler"],
            3, "Entretenimento", 2,
            "Forrest Gump ganhou o Oscar em 1994."
        ))
        fase2.add_pergunta(Pergunta(
            "Em que ano o Brasil conquistou o pentacampeonato mundial de futebol?",
            ["1998", "2002", "2006", "2010"],
            1, "Esportes", 2,
            "O Brasil conquistou o pentacampeonato em 2002."
        ))
        fase2.add_pergunta(Pergunta(
            "Qual é a moeda oficial do Japão?",
            ["Yuan", "Won", "Yen", "Dólar"],
            2, "Conhecimentos Gerais", 2,
            "A moeda do Japão é o iene."
        ))
        
        # Fase 3
        fase3 = Fase(3, "Fase Final", 7, 20, (255, 240, 245))
        fase3.add_pergunta(Pergunta(
            "Qual é a fórmula química da água?",
            ["CO2", "NaCl", "H2O", "O2"],
            2, "Ciência", 3,
            "A fórmula química da água é H2O."
        ))
        fase3.add_pergunta(Pergunta(
            "Em que ano foi proclamada a Declaração dos Direitos do Homem e do Cidadão?",
            ["1776", "1789", "1815", "1848"],
            1, "História", 3,
            "Foi proclamada em 1789."
        ))
        fase3.add_pergunta(Pergunta(
            "Qual destes países europeus tem o formato que lembra uma bota?",
            ["Grécia", "Itália", "Espanha", "Portugal"],
            1, "Geografia", 3,
            "A Itália tem formato de bota."
        ))
        fase3.add_pergunta(Pergunta(
            "Quem escreveu a obra 'Dom Quixote de La Mancha'?",
            ["Miguel de Cervantes", "William Shakespeare", "Machado de Assis", "Victor Hugo"],
            0, "Arte", 3,
            "Miguel de Cervantes escreveu Dom Quixote."
        ))
        fase3.add_pergunta(Pergunta(
            "Quantas vezes o Brasil foi vice-campeão da Copa do Mundo de futebol?",
            ["1 vez", "2 vezes", "3 vezes", "Nunca foi vice-campeão"],
            1, "Esportes", 3,
            "O Brasil foi vice-campeão apenas em 1998."
        ))
        fase3.add_pergunta(Pergunta(
            "Qual destes NÃO é um tipo básico de nuvem?",
            ["Cúmulos", "Estratos", "Nímbos", "Aquosos"],
            3, "Conhecimentos Gerais", 3,
            "'Aquosos' não é um tipo básico de nuvem."
        ))
        fase3.add_pergunta(Pergunta(
            "Quantos ossos tem o corpo humano adulto?",
            ["206", "195", "215", "187"],
            0, "Ciência", 3,
            "O corpo humano adulto tem 206 ossos."
        ))
        
        self.fases = [fase1, fase2, fase3]
    
    def iniciar_fase(self):
        if self.fase_atual < len(self.fases):
            self.estado = "jogando"
            self.mostrar_feedback = False
            self.opcao_selecionada = None
            self.opcao_rects = []
    
    def responder_pergunta(self, indice):
        if self.estado != "jogando" or self.mostrar_feedback:
            return
        
        fase = self.fases[self.fase_atual]
        pergunta = fase.get_pergunta_atual()
        
        if not pergunta:
            return
        
        self.opcao_selecionada = indice
        self.resposta_certa = fase.responder(indice)
        
        if self.resposta_certa:
            self.feedback = "✅ VOCÊ ACERTOU!"
            self.acertos_totais += 1
            self.pontuacao += 100
        else:
            self.feedback = "❌ VOCÊ ERROU!"
            self.vidas -= 1
        
        # Mostrar resposta correta
        self.feedback_explicacao = f"Resposta correta: {pergunta.opcoes[pergunta.correta]}"
        
        self.mostrar_feedback = True
        self.tempo_feedback = TEMPO_ESPERA_RESPOSTA
        self.perguntas_respondidas += 1
        
        if self.vidas <= 0:
            self.estado = "gameover"
    
    def avancar_pergunta(self):
        fase = self.fases[self.fase_atual]
        
        if fase.concluida:
            if self.fase_atual < len(self.fases) - 1:
                self.estado = "resultado_fase"
            else:
                self.estado = "vitoria"
        else:
            self.mostrar_feedback = False
            self.opcao_selecionada = None
    
    def avancar_fase(self):
        self.fase_atual += 1
        if self.fase_atual >= len(self.fases):
            self.estado = "vitoria"
        else:
            self.iniciar_fase()
    
    def reiniciar_jogo(self):
        self.estado = "menu"
        self.fase_atual = 0
        self.vidas = 3
        self.pontuacao = 0
        self.perguntas_respondidas = 0
        self.acertos_totais = 0
        
        for fase in self.fases:
            fase.pergunta_atual = 0
            fase.acertos = 0
            fase.concluida = False
    
    def atualizar(self):
        if self.estado == "jogando" and self.mostrar_feedback:
            self.tempo_feedback -= 1
            if self.tempo_feedback <= 0:
                self.avancar_pergunta()
    
    def desenhar(self, surface):
        surface.fill(LIGHT_BLUE)
        
        if self.estado == "menu":
            self.desenhar_menu(surface)
        elif self.estado == "jogando":
            if self.mostrar_feedback:
                self.desenhar_feedback(surface)
            else:
                self.desenhar_pergunta(surface)
        elif self.estado == "resultado_fase":
            self.desenhar_resultado_fase(surface)
        elif self.estado == "gameover":
            self.desenhar_gameover(surface)
        elif self.estado == "vitoria":
            self.desenhar_vitoria(surface)
    
    def desenhar_menu(self, surface):
        # Título
        titulo = title_font.render("QUIZ CHALLENGE", True, DARK_BLUE)
        surface.blit(titulo, (SCREEN_WIDTH // 2 - titulo.get_width() // 2, 50))
        
        subtitulo = subtitle_font.render("Teste seus conhecimentos em 3 fases", True, BLUE)
        surface.blit(subtitulo, (SCREEN_WIDTH // 2 - subtitulo.get_width() // 2, 110))
        
        # Container principal
        container = pygame.Rect(80, 170, 1040, 520)
        pygame.draw.rect(surface, WHITE, container, border_radius=15)
        pygame.draw.rect(surface, DARK_BLUE, container, 3, border_radius=15)
        
        y = 200
        espaco = 110
        
        for fase in self.fases:
            fase_rect = pygame.Rect(120, y, 960, 100)
            pygame.draw.rect(surface, fase.cor, fase_rect, border_radius=10)
            pygame.draw.rect(surface, DARK_BLUE, fase_rect, 2, border_radius=10)
            
            # Número da fase
            num = title_font.render(str(fase.numero), True, DARK_BLUE)
            surface.blit(num, (150, y + 20))
            
            # Informações
            nome = score_font.render(fase.nome, True, DARK_BLUE)
            surface.blit(nome, (220, y + 15))
            
            info1 = info_font.render(f"• {fase.qtd_perguntas} perguntas", True, BLACK)
            info2 = info_font.render(f"• {fase.tempo_limite}s por pergunta", True, BLACK)
            
            surface.blit(info1, (220, y + 45))
            surface.blit(info2, (220, y + 65))
            
            # Dificuldade
            dif_text = info_font.render("Dificuldade:", True, BLACK)
            surface.blit(dif_text, (SCREEN_WIDTH - 280, y + 20))
            
            # Bolinhas de dificuldade
            dif_x = SCREEN_WIDTH - 200
            dif_cores = [GREEN, YELLOW, RED]
            for i in range(3):
                cor = dif_cores[i] if i < fase.numero else GRAY
                pygame.draw.circle(surface, cor, (dif_x + i*30, y + 50), 10)
            
            y += espaco
        
        # Instruções
        instrucoes_rect = pygame.Rect(120, y + 10, 960, 80)
        pygame.draw.rect(surface, LIGHT_BLUE, instrucoes_rect, border_radius=10)
        pygame.draw.rect(surface, BLUE, instrucoes_rect, 2, border_radius=10)
        
        instrucoes = [
            "• Clique em uma alternativa para responder • Tempo limite por pergunta",
            "• Você começa com 3 vidas • Feedback visual imediato • Boa sorte!"
        ]
        
        for i, linha in enumerate(instrucoes):
            text = small_font.render(linha, True, DARK_BLUE)
            surface.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, y + 35 + i*22))
        
        # Botão iniciar
        botao = pygame.Rect(SCREEN_WIDTH // 2 - 120, SCREEN_HEIGHT - 90, 240, 60)
        pygame.draw.rect(surface, GREEN, botao, border_radius=12)
        pygame.draw.rect(surface, DARK_BLUE, botao, 3, border_radius=12)
        
        iniciar = score_font.render("INICIAR JOGO", True, WHITE)
        surface.blit(iniciar, (SCREEN_WIDTH // 2 - iniciar.get_width() // 2, SCREEN_HEIGHT - 75))
        
        self.botao_iniciar = botao
    
    def desenhar_pergunta(self, surface):
        fase = self.fases[self.fase_atual]
        pergunta = fase.get_pergunta_atual()
        
        if not pergunta:
            return
        
        # Cabeçalho
        self.desenhar_cabecalho(surface, fase, pergunta)
        
        # Área da pergunta
        pergunta_rect = pygame.Rect(120, 120, 960, 150)
        pygame.draw.rect(surface, WHITE, pergunta_rect, border_radius=15)
        pygame.draw.rect(surface, DARK_BLUE, pergunta_rect, 3, border_radius=15)
        
        draw_wrapped_text(
            surface,
            pergunta.texto,
            question_font,
            BLACK,
            pergunta_rect,
            align="center",
            max_lines=4
        )
        
        # Info da pergunta
        info_y = pergunta_rect.bottom + 15
        
        # Categoria
        categoria_rect = pygame.Rect(120, info_y, 180, 35)
        pygame.draw.rect(surface, self.get_cor_categoria(pergunta.categoria), categoria_rect, border_radius=10)
        pygame.draw.rect(surface, DARK_BLUE, categoria_rect, 2, border_radius=10)
        
        categoria_text = info_font.render(pergunta.categoria, True, WHITE)
        surface.blit(categoria_text, (210 - categoria_text.get_width() // 2, info_y + 8))
        
        # Dificuldade
        dificuldade_rect = pygame.Rect(320, info_y, 130, 35)
        pygame.draw.rect(surface, self.get_cor_dificuldade(pergunta.dificuldade), dificuldade_rect, border_radius=10)
        pygame.draw.rect(surface, DARK_BLUE, dificuldade_rect, 2, border_radius=10)
        
        dif_textos = ["Fácil", "Médio", "Difícil"]
        dif_text = info_font.render(dif_textos[pergunta.dificuldade-1], True, WHITE)
        surface.blit(dif_text, (385 - dif_text.get_width() // 2, info_y + 8))
        
        # Número da pergunta
        num_rect = pygame.Rect(SCREEN_WIDTH - 230, info_y, 110, 35)
        pygame.draw.rect(surface, BLUE, num_rect, border_radius=10)
        pygame.draw.rect(surface, DARK_BLUE, num_rect, 2, border_radius=10)
        
        num_text = info_font.render(f"{fase.pergunta_atual + 1}/{len(fase.perguntas)}", True, WHITE)
        surface.blit(num_text, (SCREEN_WIDTH - 175 - num_text.get_width() // 2, info_y + 8))
        
        # Opções
        self.opcao_rects = []
        opcoes_y = info_y + 50
        largura_opcao = 460
        altura_opcao = 90
        espaco = 40

        for i, opcao in enumerate(pergunta.opcoes):
            coluna = i % 2
            linha = i // 2
            
            x = 120 + coluna * (largura_opcao + espaco)
            y = opcoes_y + linha * (altura_opcao + 15)
            
            rect = pygame.Rect(x, y, largura_opcao, altura_opcao)
            self.opcao_rects.append(rect)
            
            # Cor da opção
            cor_opcao = LIGHT_BLUE
            
            pygame.draw.rect(surface, cor_opcao, rect, border_radius=12)
            pygame.draw.rect(surface, DARK_BLUE, rect, 2, border_radius=12)
            
            # Letra da opção
            letra_rect = pygame.Rect(x + 15, y + 15, 30, 30)
            pygame.draw.rect(surface, WHITE, letra_rect, border_radius=15)
            pygame.draw.rect(surface, DARK_BLUE, letra_rect, 2, border_radius=15)
            
            letras = ["A", "B", "C", "D"]
            letra_text = option_font.render(letras[i], True, DARK_BLUE)
            surface.blit(letra_text, (x + 30 - letra_text.get_width() // 2, y + 20))
            
            # Texto da opção
            texto_rect = pygame.Rect(x + 60, y + 15, largura_opcao - 80, altura_opcao - 30)
            draw_wrapped_text(
                surface,
                opcao,
                small_font,
                BLACK,
                texto_rect,
                max_lines=3
            )
    
    def desenhar_feedback(self, surface):
        # Fundo baseado na resposta
        if self.resposta_certa:
            cor_fundo = LIGHT_GREEN
        else:
            cor_fundo = LIGHT_RED
        
        surface.fill(cor_fundo)
        
        # Container central
        container = pygame.Rect(200, 200, 800, 400)
        pygame.draw.rect(surface, WHITE, container, border_radius=20)
        pygame.draw.rect(surface, DARK_BLUE, container, 4, border_radius=20)
        
        # Feedback
        feedback_text = feedback_font.render(self.feedback, True, BLACK)
        surface.blit(feedback_text, (SCREEN_WIDTH // 2 - feedback_text.get_width() // 2, 250))
        
        # Explicação
        explicacao_text = question_font.render(self.feedback_explicacao, True, BLACK)
        surface.blit(explicacao_text, (SCREEN_WIDTH // 2 - explicacao_text.get_width() // 2, 320))
        
        # Estatísticas
        stats_text = info_font.render(
            f"Vidas: {self.vidas} ❤️  |  Acertos: {self.acertos_totais}/{self.perguntas_respondidas} ✅  |  Pontos: {self.pontuacao} ⭐",
            True, DARK_BLUE
        )
        surface.blit(stats_text, (SCREEN_WIDTH // 2 - stats_text.get_width() // 2, 400))
        
        # Contador
        segundos = max(0, self.tempo_feedback // FPS)
        contador_text = info_font.render(f"Próxima pergunta em: {segundos}s", True, BLACK)
        surface.blit(contador_text, (SCREEN_WIDTH // 2 - contador_text.get_width() // 2, 500))
    
    def desenhar_cabecalho(self, surface, fase, pergunta):
        # Cabeçalho
        cabecalho = pygame.Rect(0, 0, SCREEN_WIDTH, 100)
        pygame.draw.rect(surface, fase.cor, cabecalho)
        
        # Nome da fase
        fase_text = title_font.render(f"Fase {fase.numero}: {fase.nome}", True, DARK_BLUE)
        surface.blit(fase_text, (30, 20))
        
        # Informações
        colunas = [
            (f"⭐ {self.pontuacao}", BLUE, 300),
            (f"❤️ {self.vidas}", RED, 500),
            (f"✅ {self.acertos_totais}/{self.perguntas_respondidas}", GREEN, 700),
        ]
        
        for texto, cor, x in colunas:
            texto_render = score_font.render(texto, True, cor)
            surface.blit(texto_render, (x, 20))
        
        # Barra de tempo
        tempo_rect = pygame.Rect(SCREEN_WIDTH - 350, 55, 300, 25)
        pygame.draw.rect(surface, GRAY, tempo_rect, border_radius=12)
        
        tempo_label = info_font.render("⏰ TEMPO:", True, DARK_BLUE)
        surface.blit(tempo_label, (SCREEN_WIDTH - 380, 57))
        
        tempo_text = info_font.render(f"{fase.tempo_limite}s", True, WHITE)
        surface.blit(tempo_text, (SCREEN_WIDTH - 200 - tempo_text.get_width() // 2, 57))
        
        # Barra de progresso - CORRIGIDO: texto melhor organizado
        progresso = (fase.pergunta_atual + 1) / len(fase.perguntas)
        progresso_rect = pygame.Rect(30, 60, 200, 15)
        pygame.draw.rect(surface, GRAY, progresso_rect, border_radius=7)
        
        progresso_preenchido = pygame.Rect(30, 60, int(200 * progresso), 15)
        pygame.draw.rect(surface, BLUE, progresso_preenchido, border_radius=7)
        
        # Texto de progresso mais claro
        progresso_text = info_font.render(f"Progresso: {int(progresso*100)}%", True, DARK_BLUE)
        surface.blit(progresso_text, (30, 80))
    
    def desenhar_resultado_fase(self, surface):
        fase = self.fases[self.fase_atual]
        porcentagem = (fase.acertos / len(fase.perguntas)) * 100
        
        # Container
        container = pygame.Rect(100, 100, 1000, 600)
        pygame.draw.rect(surface, WHITE, container, border_radius=25)
        pygame.draw.rect(surface, DARK_BLUE, container, 5, border_radius=25)
        
        # Cabeçalho
        cabecalho = pygame.Rect(100, 100, 1000, 100)
        pygame.draw.rect(surface, fase.cor, cabecalho, border_top_left_radius=25, border_top_right_radius=25)
        
        titulo = title_font.render(f"FASE {fase.numero} CONCLUÍDA! 🎯", True, WHITE)
        surface.blit(titulo, (SCREEN_WIDTH // 2 - titulo.get_width() // 2, 130))
        
        # Medalha
        medalha_x = SCREEN_WIDTH // 2
        medalha_y = 230
        pygame.draw.circle(surface, GOLD, (medalha_x, medalha_y), 60)
        pygame.draw.circle(surface, DARK_BLUE, (medalha_x, medalha_y), 60, 4)
        
        medalha_text = title_font.render("🏆", True, DARK_BLUE)
        surface.blit(medalha_text, (medalha_x - medalha_text.get_width() // 2, medalha_y - 25))
        
        # Resultados - MELHOR ORGANIZAÇÃO
        coluna_largura = 450
        coluna1_x = 150
        coluna2_x = coluna1_x + coluna_largura
        
        resultados = [
            ("📝 Perguntas", f"{len(fase.perguntas)}"),
            ("✅ Acertos", f"{fase.acertos}"),
            ("📊 Porcentagem", f"{porcentagem:.1f}%"),
            ("⭐ Pontos da Fase", f"{fase.acertos * 100}"),
            ("🏆 Pontos Totais", f"{self.pontuacao}"),
            ("❤️ Vidas Restantes", f"{self.vidas}"),
            ("🎮 Fase", f"{fase.numero}/3"),
            ("⏰ Tempo por pergunta", f"{fase.tempo_limite}s")
        ]
        
        y = 310
        for i, (titulo, valor) in enumerate(resultados):
            coluna = i % 2
            linha = i // 2
            
            x = coluna1_x if coluna == 0 else coluna2_x
            current_y = y + linha * 60
            
            titulo_text = info_font.render(titulo, True, BLACK)
            surface.blit(titulo_text, (x, current_y))
            
            valor_text = score_font.render(valor, True, BLUE)
            surface.blit(valor_text, (x, current_y + 25))
        
        # Botão próxima fase
        botao_texto = "PRÓXIMA FASE →" if self.fase_atual < len(self.fases) - 1 else "VER RESULTADO FINAL 🏁"
        botao_cor = GREEN if self.fase_atual < len(self.fases) - 1 else GOLD
        
        botao = pygame.Rect(SCREEN_WIDTH // 2 - 180, SCREEN_HEIGHT - 120, 360, 70)
        pygame.draw.rect(surface, botao_cor, botao, border_radius=15)
        pygame.draw.rect(surface, DARK_BLUE, botao, 3, border_radius=15)
        
        botao_text = score_font.render(botao_texto, True, WHITE)
        surface.blit(botao_text, (SCREEN_WIDTH // 2 - botao_text.get_width() // 2, SCREEN_HEIGHT - 100))
        
        self.botao_proxima = botao
    
    def desenhar_gameover(self, surface):
        self.desenhar_tela_final(surface, "FIM DE JOGO", RED, "Você perdeu todas as suas vidas!", "☹️")
    
    def desenhar_vitoria(self, surface):
        self.desenhar_tela_final(surface, "PARABÉNS!", GREEN, "Você completou todas as fases!", "🏆")
    
    def desenhar_tela_final(self, surface, titulo, cor, mensagem, emoji):
        # Container
        container = pygame.Rect(80, 80, 1040, 640)
        pygame.draw.rect(surface, WHITE, container, border_radius=30)
        pygame.draw.rect(surface, DARK_BLUE, container, 6, border_radius=30)
        
        # Cabeçalho
        cabecalho = pygame.Rect(80, 80, 1040, 140)
        pygame.draw.rect(surface, cor, cabecalho, border_top_left_radius=30, border_top_right_radius=30)
        
        titulo_text = title_font.render(f"{emoji}  {titulo}  {emoji}", True, WHITE)
        surface.blit(titulo_text, (SCREEN_WIDTH // 2 - titulo_text.get_width() // 2, 110))
        
        mensagem_text = subtitle_font.render(mensagem, True, BLACK)
        surface.blit(mensagem_text, (SCREEN_WIDTH // 2 - mensagem_text.get_width() // 2, 170))
        
        # Estatísticas
        stats_rect = pygame.Rect(120, 240, 960, 200)
        pygame.draw.rect(surface, LIGHT_BLUE, stats_rect, border_radius=15)
        pygame.draw.rect(surface, BLUE, stats_rect, 2, border_radius=15)
        
        estatisticas = [
            ("🎮 Fases Completadas", f"{self.fase_atual}/3"),
            ("📝 Perguntas Totais", f"{self.perguntas_respondidas}"),
            ("✅ Acertos", f"{self.acertos_totais}"),
            ("🎯 Precisão", f"{(self.acertos_totais/self.perguntas_respondidas*100):.1f}%" if self.perguntas_respondidas > 0 else "0%"),
            ("⭐ Pontuação Final", f"{self.pontuacao}"),
            ("❤️ Vidas Finais", f"{self.vidas}")
        ]
        
        colunas = 3
        largura_coluna = 300
        
        for i, (titulo_stat, valor) in enumerate(estatisticas):
            coluna = i % colunas
            linha = i // colunas
            
            x = 140 + coluna * largura_coluna
            y = 260 + linha * 50
            
            titulo_stat_text = info_font.render(titulo_stat, True, DARK_BLUE)
            surface.blit(titulo_stat_text, (x, y))
            
            valor_text = score_font.render(valor, True, BLUE)
            surface.blit(valor_text, (x, y + 25))
        
        # Classificação
        classificacao_y = 460
        if self.pontuacao >= 2000:
            classificacao, cor_class = "🏅 MESTRE DO QUIZ ★★★★★", GOLD
        elif self.pontuacao >= 1600:
            classificacao, cor_class = "🥇 EXPERT ★★★★", PURPLE
        elif self.pontuacao >= 1200:
            classificacao, cor_class = "🥈 AVANÇADO ★★★", BLUE
        elif self.pontuacao >= 800:
            classificacao, cor_class = "🥉 INTERMEDIÁRIO ★★", GREEN
        else:
            classificacao, cor_class = "📚 INICIANTE ★", ORANGE
        
        class_rect = pygame.Rect(SCREEN_WIDTH // 2 - 280, classificacao_y, 560, 60)
        pygame.draw.rect(surface, cor_class, class_rect, border_radius=15)
        pygame.draw.rect(surface, DARK_BLUE, class_rect, 3, border_radius=15)
        
        class_text = subtitle_font.render(classificacao, True, WHITE)
        surface.blit(class_text, (SCREEN_WIDTH // 2 - class_text.get_width() // 2, classificacao_y + 15))
        
        # Botões
        botoes_y = SCREEN_HEIGHT - 120
        espaco = 220
        
        botao_reiniciar = pygame.Rect(SCREEN_WIDTH // 2 - espaco - 100, botoes_y, 200, 60)
        pygame.draw.rect(surface, GREEN, botao_reiniciar, border_radius=15)
        pygame.draw.rect(surface, DARK_BLUE, botao_reiniciar, 3, border_radius=15)
        
        reiniciar_text = score_font.render("🔄 JOGAR NOVAMENTE", True, WHITE)
        surface.blit(reiniciar_text, (SCREEN_WIDTH // 2 - espaco - 100 + 100 - reiniciar_text.get_width() // 2, botoes_y + 15))
        
        botao_menu = pygame.Rect(SCREEN_WIDTH // 2 + 100 - espaco, botoes_y, 200, 60)
        pygame.draw.rect(surface, BLUE, botao_menu, border_radius=15)
        pygame.draw.rect(surface, DARK_BLUE, botao_menu, 3, border_radius=15)
        
        menu_text = score_font.render("🏠 VOLTAR AO MENU", True, WHITE)
        surface.blit(menu_text, (SCREEN_WIDTH // 2 + 100 - espaco + 100 - menu_text.get_width() // 2, botoes_y + 15))
        
        self.botao_reiniciar = botao_reiniciar
        self.botao_menu = botao_menu
    
    def get_cor_categoria(self, categoria):
        cores = {
            "Ciência": BLUE,
            "História": GREEN,
            "Geografia": RED,
            "Entretenimento": PURPLE,
            "Esportes": ORANGE,
            "Conhecimentos Gerais": YELLOW,
            "Arte": MAGENTA,
            "Tecnologia": CYAN
        }
        return cores.get(categoria, BLUE)
    
    def get_cor_dificuldade(self, dificuldade):
        cores = {
            1: GREEN,    # Fácil
            2: YELLOW,   # Médio
            3: RED       # Difícil
        }
        return cores.get(dificuldade, GREEN)

# =========================
# LOOP PRINCIPAL
# =========================
def main():
    jogo = JogoQuiz()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos
                
                if jogo.estado == "menu":
                    if hasattr(jogo, 'botao_iniciar') and jogo.botao_iniciar.collidepoint(pos):
                        jogo.iniciar_fase()
                
                elif jogo.estado == "jogando" and not jogo.mostrar_feedback:
                    for i, rect in enumerate(jogo.opcao_rects):
                        if rect.collidepoint(pos):
                            jogo.responder_pergunta(i)
                
                elif jogo.estado == "resultado_fase":
                    if hasattr(jogo, 'botao_proxima') and jogo.botao_proxima.collidepoint(pos):
                        jogo.avancar_fase()
                
                elif jogo.estado in ["gameover", "vitoria"]:
                    if hasattr(jogo, 'botao_reiniciar') and jogo.botao_reiniciar.collidepoint(pos):
                        jogo.reiniciar_jogo()
                    elif hasattr(jogo, 'botao_menu') and jogo.botao_menu.collidepoint(pos):
                        jogo.estado = "menu"
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if jogo.estado in ["jogando", "resultado_fase"]:
                        jogo.estado = "menu"
                elif event.key == pygame.K_SPACE and jogo.estado == "menu":
                    jogo.iniciar_fase()

        jogo.atualizar()
        jogo.desenhar(screen)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()