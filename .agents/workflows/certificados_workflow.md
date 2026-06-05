---
description: 
---

# Workflow: CertiFlow - Validador UNITINS

## Propósito
Este workflow orquestra a leitura de certificados em formato PDF, a validação de regras contratuais e o cálculo de horas complementares segundo a Resolução CONSUNI/N.057/2025 da UNITINS, gerando o Anexo I preenchido automaticamente.

## Parâmetros de Entrada
- **Fonte de Dados:** Pasta `/certificados` contendo os PDFs do aluno.
- **Base de Regras:** Ficheiro `contrato_certificado.yaml` e limites definidos na resolução.

## Passo 1: Extração de Dados (Fase 1)
- **Ação:** Iniciar a leitura de todos os ficheiros `.pdf` localizados na pasta `/certificados`.
- **Processamento:** Utilizar ferramentas de extração para capturar: Nome do Aluno, Nome do Evento, Instituição, Carga Horária, Data de Realização e classificar a atividade (Ensino, Pesquisa ou Extensão).
- **Saída do Passo:** Gerar um ficheiro estruturado chamado `certificados_extraidos.json` com os dados brutos encontrados se ele ja exitir atualize ele rodando python main_orquestrador.py no terminal.

## Passo 2: Validação Estrutural e de Regras (Fase 2)
- **Ação:** Ler o ficheiro `certificados_extraidos.json`.
- **Processamento:** Validar cada entrada contra o esquema definido em `contrato_certificado.yaml`. 
- **Critérios de Rejeição:** Ignorar certificados que não possuam carga horária legível, data, ou que não se enquadrem nos 3 grupos oficiais (Art. 13). 
- **Saída do Passo:** Manter em memória apenas a lista de certificados que passaram na validação. Registe no log os que falharam.

## Passo 3: Cálculo de Horas e Geração do Anexo I (Fase 3)
- **Ação:** Processar os certificados validados usando as regras de cálculo avançadas.
- **Processamento (Tool Calling):**
  1. Agrupar as horas por categoria (Ensino, Pesquisa, Extensão).
  2. Aplicar os tetos de horas máximas (ex: máximo de 120h para eventos de extensão, 60h para monitoria).
  3. Validar o requisito obrigatório de graduação (o aluno deve ter atividades em, no mínimo, 2 grupos distintos).
- **Saída do Passo:** Preencher os dados consolidados e gerar automaticamente o documento final chamado `relatorio_anexo_I_preenchido.pdf` (e a sua versão `.md`), preservando a estrutura de tabela do Anexo I original.

## Critério de Conclusão
O workflow é considerado concluído com sucesso quando o ficheiro `relatorio_anexo_I_preenchido.pdf` estiver gerado e guardado na raiz do projeto, pronto para ser descarregado.

## por fim mostre uma tabela com as informacões e faça um pequeno relatorio sobre a situação 