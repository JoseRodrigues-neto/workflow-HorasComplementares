# Fase 2 - Contratos e Validação (UNITINS)

## Propósito
Implementar a governança de dados criando contratos em YAML que reflitam as regras exatas da UNITINS, convertendo o texto de entrada em JSON.

## Objetivo da Atividade
Converter a descrição textual da Fase 1 para um formato estruturado JSON e validar contra o contrato `contrato_certificado.yaml`.

## Passos do Workflow
1. O script `fase2_validador.py` lê as descrições em `descricoes_extraidas.txt`.
2. A leitura é convertida para uma lista de dicionários Python e então em formato JSON.
3. Além da conversão, as horas são normalizadas (ex: "1 hora(s) e 30 minuto(s)" convertido para valor numérico, como "1.5").
4. Os dados formatados são validados contra as regras estritas definidas em `contrato_certificado.yaml` (usando a biblioteca `jsonschema`).
5. Se o arquivo estiver correto, é gerado `certificados_extraidos.json`. Se houver dados faltantes ou errados, o script alerta o erro.

## Execução
Execute no terminal: `python fase2_validador.py`

## Entrega
* `contrato_certificado.yaml` (Schema)
* `certificados_extraidos.json` (Dados Validados)
