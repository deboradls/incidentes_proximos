import time
import random
import math
import matplotlib.pyplot as plt

#calculo de distância
def dist(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

# 1. Algoritmo Ingênuo O(n^2)
def brute_force(points):
    min_d = float('inf')
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            d = dist(points[i], points[j])
            if d < min_d:
                min_d = d
    return min_d

# 2. Algoritmo Divisão e Conquista O(n log n)
def closest_recursive(points_sorted_x):
    n = len(points_sorted_x)
    if n <= 3:
        return brute_force(points_sorted_x)
    
    mid = n // 2
    left = points_sorted_x[:mid]
    right = points_sorted_x[mid:]
    
    d = min(closest_recursive(left), closest_recursive(right))
    
    mid_x = points_sorted_x[mid][0]
    strip = [p for p in points_sorted_x if abs(p[0] - mid_x) < d]
    strip.sort(key=lambda p: p[1])
    
    for i in range(len(strip)):
        for j in range(i + 1, min(i + 7, len(strip))):
            d = min(d, dist(strip[i], strip[j]))
    return d

# 3. Metodologia Experimental Ajustada
def medir_tempos_correto():
    # Tamanhos conforme sugestão: 100 até 2000
    tamanhos = range(100, 10100, 200) #38 minutos
    tempos_brute = []
    tempos_dc = []
    
    for n in tamanhos:
        tempos_b = []
        tempos_d = []
        
        # Executar 10 vezes para cada n [cite: 26]
        for _ in range(10): 
            pontos = [(random.uniform(0, 1000), random.uniform(0, 1000)) for _ in range(n)]
            
            # Medir Brute Force
            inicio = time.time()
            res_b = brute_force(pontos)
            tempos_b.append(time.time() - inicio)
            
            # Medir Divisão e Conquista
            pontos.sort()
            inicio = time.time()
            res_d = closest_recursive(pontos)
            tempos_d.append(time.time() - inicio)
            
            # Verificação de correção (essencial) 
            assert math.isclose(res_b, res_d, rel_tol=1e-9), f"Erro na entrada de tamanho {n}!"
            
        tempos_brute.append(sum(tempos_b) / 10) # Média [cite: 27]
        tempos_dc.append(sum(tempos_d) / 10)    # Média [cite: 27]
        
    return tamanhos, tempos_brute, tempos_dc

# 4. Geração do Gráfico
tamanhos, t_brute, t_dc = medir_tempos_correto()

# Mostrar resultados no terminal
for n, b, d in zip(tamanhos, t_brute, t_dc):
    print(f"n={n:5d} | Ingênuo={b:.6f}s | Divisão e Conquista={d:.6f}s")

plt.figure(figsize=(10, 6))
plt.plot(tamanhos, t_brute, 'o-', label='Ingênuo O(n²)')
plt.plot(tamanhos, t_dc, 's-', label='Divisão e Conquista O(n log n)')
plt.xlabel('Tamanho da Entrada (n)')
plt.ylabel('Tempo Médio de Execução (s)')
plt.title('Comparação Experimental: Incidentes Mais Próximos')
plt.legend()
plt.grid(True)
plt.show()