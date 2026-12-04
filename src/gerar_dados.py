import random

# Gerar dados de produção de leite para 10 vacas, 3 ordenhas cada

vacas = list(range(1, 11))     
registros = []

for vaca in vacas:
    for ordenha in range(1, 4):          
        producao = round(random.uniform(14, 19), 1)  # Produção aleatória em cada ordenha, entre 14 e 19 litros (didático)      
        registro = {
            "id_vaca": vaca,
            "ordenha": ordenha,
            "producao_l": producao,
        }
        registros.append(registro) 

# Exibir os resultados
print(f"Quantidade de vacas no rebanho: {len(vacas)}")
print(f"Total de registros gerados: {len(registros)}")

# Calcular a soma da produção de leite
soma_producao = sum(registro["producao_l"] for registro in registros)

# Calcular a média da produção por vaca e a quantidade total de leite produzido
print(f"Média da produção por vaca: {(soma_producao / len(vacas)):.1f} litros")
print(f"Soma total da produção de leite: {soma_producao:.1f} litros") 