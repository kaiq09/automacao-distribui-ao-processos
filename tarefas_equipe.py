import csv


equipe = ['Denise', 'Cristina', 'Angelica', 'Amanda']

try:
   
    with open('base_secretaria.csv', 'r', encoding='utf-8') as file:
        linhas = list(csv.DictReader(file))
        cabecalhos = linhas[0].keys()

  
    for pessoa in equipe:
        processos_pessoa = []
      
        for row in linhas:
            if row['responsavel'] == pessoa: 
                processos_pessoa.append(row)
      
        if processos_pessoa:
            
            nome_arquivo = f'tarefas_{pessoa.lower()}.csv'
            
            with open(nome_arquivo, 'w', newline='', encoding='utf-8') as new_file:
                writer = csv.DictWriter(new_file, fieldnames=cabecalhos)
                writer.writeheader()
                writer.writerows(processos_pessoa)
                
            print(f"Sucesso! {nome_arquivo} gerado com {len(processos_pessoa)} processos.")

except FileNotFoundError:
    print("Erro: O arquivo base_secretaria.csv não foi encontrado.")
