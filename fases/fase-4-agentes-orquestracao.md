# Fase 4 - Agentes e Orquestração

## Propósito
Elaborar a configuração de um agente orquestrador autônomo capaz de unificar as fases anteriores e executar todo o pipeline de forma contínua, desde a ingestão da pasta `/certificados` até o relatório final.

## Objetivo da Atividade
Através de um script mestre (simulando a mente de um Agente), automatizar os passos das fases 1, 2 e 3 sem intervenção manual e registrar os resultados finais.

## Missão do Agente
"Atuar como um Auditor de Horas Complementares. Leia todos os certificados brutos, valide os dados, processe os limites de horas pelas regras da universidade e emita o relatório Anexo I consolidado."

## Passos do Workflow
1. Iniciar o processo de Extração Visual e OCR (`fase1_extrator`).
2. Disparar a formatação e a verificação do YAML Contract (`fase2_validador`).
3. Com o JSON aprovado em mãos, orquestrar chamadas consecutivas às *tools* do MCP (`mcp_certiflow.py`):
    - `classificar_e_agrupar_certificados`
    - `calcular_horas_unitins`
    - `gerar_relatorio_anexo_I`
4. Encerrar o ciclo e apresentar os resultados no arquivo `relatorio_anexo_I_preenchido.md`.

## Execução
Execute no terminal: `python main_orquestrador.py`

## Entrega
* Relatório finalizado: `relatorio_anexo_I_preenchido.md`
* Script: `main_orquestrador.py`
