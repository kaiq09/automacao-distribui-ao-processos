# ⚙️ Automação de Triagem e Distribuição de Processos

## 🎯 O Problema
Na rotina administrativa da Secretaria de Saúde, lidar com o alto volume de processos (como judicialização de medicamentos) exige precisão e agilidade. A distribuição manual dessas demandas para a equipe operacional através de planilhas extensas consumia horas de trabalho braçal e abria margem para erros humanos.

## 💡 A Solução
Desenvolvi um script em Python focado em otimização de fluxo de trabalho. O sistema consome a base de dados geral do setor, identifica o responsável por cada processo e, de forma automatizada, gera arquivos `.csv` individuais e segmentados para cada membro da equipe. 

O que levava horas de filtragem manual agora é executado em milissegundos, permitindo que a equipe foque na análise dos processos em vez de perder tempo com triagem de dados.

## 🛠️ Tecnologias Utilizadas
- **Python 3:** Lógica de programação e controle de fluxo (`for`, `if/else`).
- **Biblioteca `csv`:** Leitura (DictReader) e escrita (DictWriter) nativa de arquivos de dados.
- **Manipulação de Dados:** Uso de dicionários e listas para tratamento e separação das informações na memória antes da exportação.

## 🚀 Como funciona
1. O script lê o arquivo principal de dados.
2. Mapeia a equipe cadastrada no sistema.
3. Varre todas as linhas e separa os processos correspondentes a cada responsável.
4. Gera arquivos individuais (ex: `tarefas_denise.csv`, `tarefas_cristina.csv`) prontos para uso da operação.

> **Nota de Segurança:** Por lidar com dados sensíveis da Saúde Pública, os arquivos CSV reais contendo informações de pacientes são estritamente confidenciais e **não** são enviados para este repositório. O código aqui demonstra apenas a lógica da automação utilizando dados fictícios (mockados).