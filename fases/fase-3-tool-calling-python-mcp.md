# Fase 3 - Tool Calling (Processamento e Consolidação)

## Propósito
Adicionar ferramentas programáticas (scripts Python via chamadas de tools simulando MCP) para calcular as horas, aplicar os tetos e travas do regulamento da UNITINS e consolidar os dados.

## Objetivo da Atividade
Criar funções modulares em Python, agrupadas no arquivo `mcp_certiflow.py` simulando um servidor MCP. Estas ferramentas irão processar a lógica matemática e os limites de horas para atividades complementares de acordo com a UNITINS.

## Ferramentas Python Esperadas (Tools)
*   **`classificar_e_agrupar_certificados(certificados_json_path)`**: Lê o arquivo JSON, analisa e agrupa os certificados pelo aluno e pelo grupo (Ensino, Pesquisa, Extensão).
*   **`calcular_horas_unitins(agrupados)`**: Recebe os agrupamentos e aplica os cortes matemáticos. (ex: para Grupo I/Extensão aplica-se um teto global se houver ou teto por evento).
*   **`gerar_relatorio_anexo_I(dados_finais, output_path)`**: Transforma os dados processados e formatados num relatório final em Markdown.

## Passos do Workflow
1. A ferramenta `classificar_e_agrupar_certificados` obtém os dados do JSON da Fase 2.
2. A ferramenta `calcular_horas_unitins` processa os dados, criando limites fictícios mas coerentes com a resolução.
3. A ferramenta `gerar_relatorio_anexo_I` constrói o relatório com as horas aceitas vs pleiteadas.

## Entrega
*   Script `mcp_certiflow.py`.
*   O presente arquivo de documentação do workflow.
