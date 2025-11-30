# Arquivo: bubble_sort_logic.py

def bubble_sort_generator(arr, ordem='crescente'):
    """
    Implementação do Bubble Sort como um generator que aceita a ordem 
    (crescente/decrescente) para fornecer os passos de ordenação para a visualização.
    """
    n = len(arr)
    # Define a condição de comparação: True se for decrescente.
    comparacao_inversa = (ordem.lower() == 'decrescente')
    
    # 1. Estado Inicial
    yield {'estado': list(arr), 'comparando': (-1, -1), 'ordenados_ate': n, 'ordem': ordem}
    
    # 2. Loop principal
    for i in range(n - 1):
        swapped = False
        
        for j in range(n - 1 - i):
            
            # --- PONTO DE COMPARAÇÃO ---
            yield {'estado': list(arr), 'comparando': (j, j + 1), 'ordenados_ate': n - i, 'ordem': ordem}

            deve_trocar = False
            
            if comparacao_inversa:
                # Ordem Decrescente: Troca se o da esquerda for MENOR que o da direita
                if arr[j] < arr[j + 1]:
                    deve_trocar = True
            else:
                # Ordem Crescente: Troca se o da esquerda for MAIOR que o da direita
                if arr[j] > arr[j + 1]:
                    deve_trocar = True

            if deve_trocar:
                # Troca os elementos
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                
                # --- PONTO DE TROCA/PRÓXIMO ESTADO ---
                yield {'estado': list(arr), 'comparando': (j, j + 1), 'ordenados_ate': n - i, 'ordem': ordem}

        # Otimização O(n)
        if not swapped:
            yield {'estado': list(arr), 'comparando': (-1, -1), 'ordenados_ate': 0, 'ordem': ordem}
            break
            
    # 3. Estado final
    yield {'estado': list(arr), 'comparando': (-1, -1), 'ordenados_ate': 0, 'ordem': ordem}