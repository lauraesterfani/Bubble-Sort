# Arquivo: visualizador_pygame.py (VERSÃO FINAL E FUNCIONAL COM POSICIONAMENTO GARANTIDO)

import pygame
import time
from bubble_sort_logic import bubble_sort_generator

# --- Configurações Básicas ---
pygame.init()

# Cores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 99, 71)      
BLUE = (100, 149, 237)   
GREEN = (60, 179, 113)   

# Dimensões e Fontes
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Bubble Sort - Demonstração Personalizada")
font_small = pygame.font.SysFont("monospace", 16)
font_medium = pygame.font.SysFont("monospace", 24, bold=True)
font_large = pygame.font.SysFont("monospace", 36, bold=True)

# Parâmetros de Visualização
MAX_HEIGHT = SCREEN_HEIGHT - 100 
SPEED = 0.05 
CLOCK = pygame.time.Clock()

# Variáveis de Estado Global
NUM_ELEMENTS_INPUT = 6 
current_input_text = ""
chosen_order = "crescente" 
current_screen = "WELCOME" 

# Variáveis do Algoritmo
arr = []
BAR_WIDTH = 0
step_generator = None
current_step = None
sorting = False
time_start = 0.0
time_end = 0.0

# --- Funções de Desenho ---

def draw_button(screen, text, rect, color, text_color=BLACK):
    """Desenha um botão retangular."""
    pygame.draw.rect(screen, color, rect, border_radius=10)
    text_surf = font_medium.render(text, True, text_color)
    text_rect = text_surf.get_rect(center=rect.center)
    screen.blit(text_surf, text_rect)
    return rect

def draw_text(screen, text, font, color, center_x, center_y):
    """Desenha texto em uma posição centralizada."""
    text_surf = font.render(text, True, color)
    text_rect = text_surf.get_rect(center=(center_x, center_y))
    screen.blit(text_surf, text_rect)

# --- 1. Tela WELCOME ---

def draw_welcome_screen():
    screen.fill(BLACK)
    
    draw_text(screen, "🫧 BUBBLE SORT VISUALIZER 🫧", font_large, GREEN, SCREEN_WIDTH // 2, 100)
    
    draw_text(screen, "Prepare-se para ver a mágica da ordenação!", font_medium, WHITE, SCREEN_WIDTH // 2, 250)
    draw_text(screen, "Configure sua lista de 6 dígitos e escolha a ordem.", font_medium, WHITE, SCREEN_WIDTH // 2, 280)
    
    draw_text(screen, "Clique em 'INICIAR' para começar.", font_small, WHITE, SCREEN_WIDTH // 2, 350)
    
    start_button_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 480, 200, 60)
    draw_button(screen, "INICIAR", start_button_rect, GREEN)
    
    pygame.display.flip()
    return start_button_rect

# --- 2. Tela INPUT (Configuração) ---

def draw_input_screen(input_text, order):
    screen.fill(BLACK)
    
    draw_text(screen, "Configuração: Digite 6 Dígitos", font_large, WHITE, SCREEN_WIDTH // 2, 80)
    draw_text(screen, "Digite 6 números separados por espaço (ex: 5 1 4 2 8 9):", font_medium, WHITE, SCREEN_WIDTH // 2, 180)
    
    input_box_rect = pygame.Rect(SCREEN_WIDTH // 2 - 200, 220, 400, 50)
    pygame.draw.rect(screen, WHITE, input_box_rect, 2)
    input_surf = font_medium.render(input_text, True, WHITE)
    screen.blit(input_surf, (input_box_rect.x + 10, input_box_rect.y + 15))
    
    draw_text(screen, "Escolha a Ordem:", font_medium, WHITE, SCREEN_WIDTH // 2, 330)
    
    crescente_rect = pygame.Rect(SCREEN_WIDTH // 2 - 160, 380, 150, 50)
    decrescente_rect = pygame.Rect(SCREEN_WIDTH // 2 + 10, 380, 150, 50)
    
    c_color = GREEN if order == 'crescente' else BLUE
    d_color = RED if order == 'decrescente' else BLUE
    
    draw_button(screen, "CRESCENTE", crescente_rect, c_color)
    draw_button(screen, "DECRESCENTE", decrescente_rect, d_color)
    
    visualize_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 500, 200, 60)
    is_valid = False
    
    try:
        arr_temp = [int(x) for x in input_text.split()]
        if len(arr_temp) == NUM_ELEMENTS_INPUT:
            draw_button(screen, "VISUALIZAR", visualize_rect, GREEN, text_color=WHITE)
            is_valid = True
        else:
            draw_text(screen, f"Faltam {NUM_ELEMENTS_INPUT - len(arr_temp)} dígitos.", font_small, RED, SCREEN_WIDTH // 2, 470)
    except ValueError:
        draw_text(screen, "Digite apenas números e espaços.", font_small, RED, SCREEN_WIDTH // 2, 470)
        
    pygame.display.flip()
    return crescente_rect, decrescente_rect, visualize_rect if is_valid else None, input_box_rect

# --- 3. Tela VISUALIZE (Animação e Resultado) ---

def draw_visualize_screen(current_step_data):
    screen.fill(BLACK) # Desenha o fundo preto primeiro
    
    arr_data = current_step_data['estado']
    comparando = current_step_data['comparando']
    ordenados_ate = current_step_data['ordenados_ate']
    ordem = current_step_data['ordem'].upper()
    n = len(arr_data)
    bar_width = SCREEN_WIDTH // n
    
    # Título
    draw_text(screen, f"Ordenando: {ordem}", font_medium, WHITE, SCREEN_WIDTH // 2, 30)
    
    # Lógica de Resultado
    if not sorting and time_end != 0.0:
        
        tempo_decorrido = time_end - time_start
        
        draw_text(screen, f"ORDENAÇÃO CONCLUÍDA!", font_large, GREEN, SCREEN_WIDTH // 2, 60)
        draw_text(screen, f"Resultado Final: {arr_data}", font_medium, WHITE, SCREEN_WIDTH // 2, 100)
        draw_text(screen, f"Tempo (Simulado): {tempo_decorrido:.2f}s", font_small, WHITE, SCREEN_WIDTH // 2, 130)
        
        # INFORMAÇÃO CORRIGIDA E EM DESTAQUE (Y=300, RED) - Máxima Prioridade de Renderização aqui
        draw_text(screen, "Pressione ENTER para digitar novos números.", font_medium, RED, SCREEN_WIDTH // 2, 300)
        
        restart_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 500, 200, 60)
        draw_button(screen, "REINICIAR", restart_rect, BLUE, text_color=WHITE)
        return restart_rect

    # Lógica de Animação (Só executa se não estiver na tela de Resultado Final)
    
    for i, val in enumerate(arr_data):
        # Escala a altura
        max_val_safe = max(arr_data) if arr_data else 1 
        height = (val / max_val_safe) * (MAX_HEIGHT - 100) 
        height = max(height, 5) 
        
        x = i * bar_width
        y = SCREEN_HEIGHT - height
        
        color = BLUE 
        
        # Define a cor
        if ordenados_ate == 0 or i >= ordenados_ate:
            color = GREEN
        elif i == comparando[0] or i == comparando[1]:
            color = RED
            
        # Desenha a barra e o valor
        pygame.draw.rect(screen, color, (x, y, bar_width - 1, height)) 
        val_surf = font_small.render(str(val), True, WHITE)
        screen.blit(val_surf, (x + (bar_width // 2) - val_surf.get_width() // 2, y - 20))

    pygame.display.flip()
    return None

# --- Funções Auxiliares de Estado ---

def start_visualization(vis_rect):
    """Lógica para iniciar a visualização, usada por clique ou tecla Enter."""
    global current_screen, current_input_text, arr, step_generator, current_step, sorting, time_start, time_end, chosen_order
    
    try:
        arr = [int(x) for x in current_input_text.split()]
        if len(arr) == NUM_ELEMENTS_INPUT:
            step_generator = bubble_sort_generator(list(arr), chosen_order)
            current_step = next(step_generator)
            current_screen = "VISUALIZE"
            sorting = True
            time_start = time.time()
            time_end = 0.0
    except ValueError:
        pass

def reset_visualization():
    """Lógica para reiniciar e voltar à tela de Input (Usada por clique ou tecla Enter)."""
    global current_screen, current_input_text, time_end
    current_screen = "INPUT"
    time_end = 0.0
    current_input_text = ""

# --- Loop Principal ---

def main():
    # Declarando todas as variáveis globais modificadas
    global current_screen, current_input_text, chosen_order, arr, step_generator, current_step, sorting, BAR_WIDTH, time_start, time_end
    
    running = True
    
    while running:
        CLOCK.tick(60) 

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if current_screen == "WELCOME":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    start_rect = pygame.Rect(SCREEN_WIDTH // 2 - 100, 480, 200, 60)
                    if start_rect.collidepoint(event.pos):
                        current_screen = "INPUT"
            
            elif current_screen == "INPUT":
                c_rect, d_rect, vis_rect, input_box_rect = draw_input_screen(current_input_text, chosen_order)

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if c_rect.collidepoint(event.pos):
                        chosen_order = 'crescente'
                    elif d_rect.collidepoint(event.pos):
                        chosen_order = 'decrescente'
                    
                    if vis_rect and vis_rect.collidepoint(event.pos):
                        start_visualization(vis_rect)
                
                if event.type == pygame.KEYDOWN:
                    # ENTER inicia a visualização se o input for válido
                    if event.key == pygame.K_RETURN and vis_rect: 
                        start_visualization(vis_rect)
                        
                    # Lógica de digitação
                    if input_box_rect.collidepoint(pygame.mouse.get_pos()): 
                        if event.key == pygame.K_BACKSPACE:
                            current_input_text = current_input_text[:-1]
                        else:
                            if event.unicode.isdigit() or event.unicode == ' ':
                                if len(current_input_text) < 20: 
                                    current_input_text += event.unicode
                                
            elif current_screen == "VISUALIZE":
                if event.type == pygame.KEYDOWN:
                    # ENTER reinicia após o término
                    if event.key == pygame.K_RETURN and time_end != 0.0: 
                        reset_visualization()

        # --- Lógica de Renderização ---
        if current_screen == "WELCOME":
            draw_welcome_screen()
        
        elif current_screen == "INPUT":
            draw_input_screen(current_input_text, chosen_order)

        elif current_screen == "VISUALIZE":
            restart_button = None
            if sorting:
                try:
                    current_step = next(step_generator)
                    time.sleep(SPEED)
                except StopIteration:
                    sorting = False 
                    time_end = time.time()
            
            restart_button = draw_visualize_screen(current_step)
            
            # Verifica o clique no botão REINICIAR
            if time_end != 0.0 and restart_button:
                 if event.type == pygame.MOUSEBUTTONDOWN and restart_button.collidepoint(event.pos):
                     reset_visualization()
                     
    pygame.quit()

if __name__ == "__main__":
    main()