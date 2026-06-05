# Fase 1 - Extração Básica

## Propósito
Estabelecer o fluxo principal focado na captura e processamento de dados contidos em certificados brutos.

## Objetivo da Atividade
Mapear e extrair as informações fundamentais de cada certificado localizado na pasta `/certificados`, preparando-os para a auditoria de regras da UNITINS.

## Passos do Workflow
1. O script `fase1_extrator.py` varre a pasta `certificados`.
2. Para cada PDF, o texto é lido utilizando a biblioteca `PyPDF2`.
3. Expressões regulares (Regex) são aplicadas para identificar: Nome do Aluno, Nome do Evento, Instituição, Carga Horária e Data.
4. O resultado de cada arquivo é salvo em um arquivo de texto `descricoes_extraidas.txt` contendo a descrição estruturada.
5. Incertezas são tratadas (por exemplo, se um campo não for encontrado, ele será marcado como "Não identificado").

## Execução
Execute no terminal: `python fase1_extrator.py`

## Entrega
Arquivo `descricoes_extraidas.txt` contendo a saída processada de todos os certificados lidos.
