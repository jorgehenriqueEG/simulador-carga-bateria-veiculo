def calcular_tempo_carga(capacidade_kwh, atual_kwh, potencia_kw, eficiencia):
    if atual_kwh >= capacidade_kwh:
        return 0.0
    
    energia_necessaria = capacidade_kwh - atual_kwh
    potencia_efetiva = potencia_kw * eficiencia
    
    if potencia_efetiva <= 0:
        return float('inf')
    
    tempo_horas = energia_necessaria / potencia_efetiva
    return round(tempo_horas, 2)

capacidade = 50.0
atual = 10.0
potencia = 7.0
eficiencia = 0.85

resultado = calcular_tempo_carga(capacidade, atual, potencia, eficiencia)

if resultado == float('inf'):
    print("Erro: Potência efetiva inválida")
else:
    print(f"Tempo de carga: {resultado} horas")