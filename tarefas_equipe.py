import csv

# a lista com a sua equipe (o python vai ler um por um)
equipe = ['Denise', 'Cristina', 'Angelica', 'Amanda']

try:
    # abrimos o arquivo original uma vez só e guardamos tudo na memoria
    with open('base_secretaria.csv', 'r', encoding='utf-8') as file:
        linhas = list(csv.DictReader(file))
        cabecalhos = linhas[0].keys()

    # o python vai rodar esse bloco inteiro 4 vezes (uma pra cada pessoa)
    for pessoa in equipe:
        processos_pessoa = []
        
        # ---> SEU DESAFIO <---
        # 1. faça um 'for' para passar por cada 'row' dentro da lista 'linhas'
        # 2. faça um 'if' verificando se row['responsavel'] é igual a variável 'pessoa'
        # 3. se for, dê o .append(row) na lista 'processos_pessoa'
        for row in linhas:
            if row['responsavel'] == pessoa: # apague este pass e construa a sua logica
                processos_pessoa.append(row)
        # se achou processo pra pessoa atual do loop, ele gera o arquivo
        if processos_pessoa:
            # o f-string aqui cria o nome do arquivo automatico (ex: tarefas_denise.csv)
            nome_arquivo = f'tarefas_{pessoa.lower()}.csv'
            
            with open(nome_arquivo, 'w', newline='', encoding='utf-8') as new_file:
                writer = csv.DictWriter(new_file, fieldnames=cabecalhos)
                writer.writeheader()
                writer.writerows(processos_pessoa)
                
            print(f"Sucesso! {nome_arquivo} gerado com {len(processos_pessoa)} processos.")

except FileNotFoundError:
    print("Erro: O arquivo base_secretaria.csv não foi encontrado.")