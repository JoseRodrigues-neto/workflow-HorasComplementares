# PRD (Documento de Requisitos do Produto) - CertiFlow (Padrão UNITINS)

## Visão Geral do Projeto
O **CertiFlow** é um pipeline inteligente projetado para automatizar a leitura, validação, agrupamento e cálculo de horas de certificados acadêmicos para fins de atividades complementares, seguindo rigorosamente a **Resolução CONSUNI/N.057/2025 da UNITINS**. O objetivo é criar um workflow onde um conjunto de certificados dispostos em uma pasta (`/certificados`) sejam lidos, validados, processados (cálculos de horas) e apresentados em um relatório estruturado.

---

## Fase 1 - Workflows (Extração Básica)

* **Propósito de desenvolvimento da fase:** Estabelecer o fluxo principal focado na captura e processamento de dados contidos em certificados brutos.
* **Objetivo da atividade:** Mapear e extrair as informações fundamentais de cada certificado localizado na pasta `/certificados`, preparando-os para a auditoria de regras da UNITINS.
* **Passos esperados do workflow:**
    1. Obter ou referenciar os arquivos de entrada (PDF/Imagens) na pasta `/certificados`.
    2. Ler os certificados com apoio humano e/ou assistido por IA (OCR/Visão Computacional).
    3. Identificar informações-chave: Nome do Aluno, Nome do Evento, Instituição Emissora, Carga Horária, Data de Realização e Tipo de Atividade.
    4. Registrar dados extraídos e possíveis incertezas (ex: rasuras, datas ilegíveis, data anterior ao ingresso).
    5. Produzir uma descrição textual organizada com os dados identificados.
* **Entrega clara da fase:**
    * Documentação do workflow em `fases/fase-1-extracao.md`.
* **Demonstração mínima esperada:**
    * Leitura bem-sucedida de pelo menos 2 certificados, gerando a descrição textual estruturada com as informações exigidas.
* **Validação simplificada:**
    * Comparação visual entre o texto gerado e o documento original para confirmar se os dados (Nome, Evento, Horas) conferem.
* **Itens fora do escopo:**
    * Validação profunda das regras matemáticas da UNITINS nesta etapa; interface gráfica de usuário; automação completa sem nenhuma supervisão inicial.
* **Critérios de conclusão:**
    * Extração consistente dos campos obrigatórios em certificados legíveis.
    * Incertezas sinalizadas corretamente.

---

## Fase 2 - Workflows + Contratos (Estruturação e Validação UNITINS)

* **Propósito de desenvolvimento da fase:** Implementar a governança de dados criando contratos (Schemas) em YAML que reflitam as regras exatas de classificação da UNITINS e estruturar a saída em JSON.
* **Objetivo da atividade:** Converter a descrição textual da Fase 1 para um formato estruturado (JSON) e validá-la contra um contrato YAML que incorpora os grupos de atividades (I - Ensino, II - Pesquisa e III - Extensão).
* **Passos esperados do workflow:**
    1. Obter a descrição textual gerada na Fase 1.
    2. Produzir um contrato YAML exigindo a classificação de cada certificado em um dos 3 grupos da Resolução (Art. 13).
    3. Produzir um arquivo JSON com a lista de certificados processados.
    4. Validar o arquivo JSON contra o contrato YAML, rejeitando dados inválidos (ex: sem carga horária ou sem data).
* **Entrega clara da fase:**
    * Arquivo `certificados_extraidos.json` contendo os dados estruturados.
    * Arquivo `contrato_certificado.yaml` com as regras e tipagens.
    * Documentação `fases/fase-2-contratos.md` com a descrição do workflow e validação.
* **Demonstração mínima esperada:**
    * Processamento do texto da Fase 1 convertendo-o em um JSON válido.
    * Demonstração de rejeição de um JSON formatado incorretamente pelo YAML.
* **Validação simplificada:**
    * Utilização de validador JSON/YAML básico para atestar que a estrutura do JSON respeita rigorosamente o contrato.
* **Itens fora do escopo:**
    * Cálculos matemáticos de limites e tetos de horas; mock complexo de sistema acadêmico nesta etapa.
* **Critérios de conclusão:**
    * Coerência entre a saída da Fase 1, o contrato YAML e o JSON gerado.
    * Saída JSON deve ser inteiramente válida segundo o contrato.

---

## Fase 3 - Tool Calling (Processamento e Consolidação)

* **Propósito de desenvolvimento da fase:** Adicionar chamadas a scripts Python via Tool Calling (MCP) para calcular as horas, aplicar os tetos/travas do regulamento da UNITINS e consolidar os dados validados.
* **Objetivo da atividade:** Criar scripts Python, expostos via um servidor MCP local, para ler o JSON validado, processar regras matemáticas (limites máximos) e padronizar o resultado final (Anexo I).
* **Ferramentas Python esperadas:**
    * `classificar_e_agrupar_certificados`: Agrupa por aluno e por grupo (Ensino, Pesquisa, Extensão).
    * `calcular_horas_unitins`: Aplica restrições legais (ex: teto de 120h para congressos).
    * `gerar_relatorio_anexo_I`: Formata os dados calculados no modelo tabular do Anexo I da resolução.
* **Servidor MCP esperado:**
    * Servidor local `mcp_certiflow` expondo as funções.
* **Passos esperados do workflow:**
    1. Leitura do arquivo `certificados_extraidos.json` da Fase 2.
    2. Acionamento das ferramentas via Tool Calling para classificação e cálculo.
    3. Tratamento de erros previsíveis.
    4. Geração do relatório consolidado padronizado em Markdown.
* **Entrega clara da fase:**
    * Documentação `fases/fase-3-tool-calling-python-mcp.md`.
    * Script Python `tools_certificados_unitins.py` e `mcp_certiflow`.
    * O relatório gerado: `relatorio_anexo_I_preenchido.md`.
* **Demonstração mínima esperada:**
    * Execução de consulta usando as ferramentas MCP que aplique corretamente um corte de carga horária (ex: submissão de 150h em congresso deve ser limitada ao teto de 120h).
* **Validação simplificada:**
    * Conferência manual e direta se a soma de horas no relatório final respeita perfeitamente os limites e categorias da resolução UNITINS.
* **Itens fora do escopo:**
    * Agente autônomo orquestrando a solução por completo (isso ocorre na próxima fase).
* **Critérios de conclusão:**
    * O script Python deve aplicar de forma precisa os cortes matemáticos.
    * Exposição das funções via MCP funcionando sem interrupções críticas.

---

## Fase 4 - Agentes e Orquestração

* **Propósito de desenvolvimento da fase:** Elaborar a configuração de um agente autônomo capaz de orquestrar todo o pipeline, desde a ingestão da pasta `/certificados` até o relatório final consolidado.
* **Objetivo da atividade:** Configurar um agente instruído a processar os certificados de forma integrada, utilizando as ferramentas MCP para validar, calcular e apresentar o relatório sem intervenção passo a passo do usuário.
* **Missão exemplo:** "Você é um auditor acadêmico de horas complementares. Acesse a pasta /certificados, extraia os dados de cada PDF/imagem, valide-os contra o contrato da UNITINS, utilize as ferramentas matemáticas para aplicar os tetos de horas e gere o relatório final do aluno."
* **Controles esperados:**
    * Limites de passos ou iterações (impedindo loops no agente).
    * Restrição de acesso apenas à pasta de certificados definida.
* **Passos esperados do workflow:**
    1. Consulta e leitura automática de múltiplos arquivos na pasta `/certificados` via ferramentas.
    2. Orquestração fluida das chamadas ao MCP para processamento e cálculos (Fase 3).
    3. Geração autônoma do relatório final consolidado (`roteiro_certificados.md` ou similar).
    4. Registro formal de incertezas caso algum certificado apresente inconformidades ou rasuras.
* **Entrega clara da fase:**
    * Arquivo `fases/fase-4-agentes-orquestracao.md`.
    * Arquivo `roteiro_certificados.md` (Relatório gerado pelo agente).
* **Demonstração mínima esperada:**
    * Execução do agente lendo uma pasta com um lote de certificados variados e entregando o relatório pronto.
* **Validação simplificada:**
    * Atestar que o relatório gerado pelo agente orquestrador concorda com o resultado esperado do cálculo manual e reflete as ferramentas chamadas.
* **Itens fora do escopo:**
    * Integração com sistema web ou portal acadêmico; envio automático de e-mails para a secretaria.
* **Critérios de conclusão:**
    * Clareza incontestável na definição da missão do agente.
    * Coerência entre as ferramentas MCP permitidas, os limites estipulados e a saída final.
    * Explicação e tratamento adequado para lidar com incertezas e limites em documentos ilegíveis.