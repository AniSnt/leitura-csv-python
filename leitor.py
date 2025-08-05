
import csv

# Caminho para o arquivo CSV
arquivo_csv = 'dados.csv'

# Abrir e ler o CSV
with open(arquivo_csv, newline='', encoding='utf-8') as csvfile:
    leitor = csv.reader(csvfile)
    
    # Pega o cabeçalho (opcional)
    cabecalho = next(leitor)
    print("Cabeçalho:", cabecalho)

    # Lê as linhas
    for linha in leitor:
        print("Linha:", linha)
