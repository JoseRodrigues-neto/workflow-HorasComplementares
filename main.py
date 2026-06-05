import os
import sys

# Importar as fases do projeto (pacote core)
try:
    from core import extrator
    from core import validador
    from core import tools as tools_mcp
    from utils.md_to_pdf import md_to_pdf
except ImportError as e:
    print(f"Erro ao importar módulos das fases: {e}")
    sys.exit(1)

# Caminhos relativos à raiz do projeto
ARQUIVO_JSON = os.path.join('output', 'certificados_extraidos.json')
RELATORIO_FINAL = os.path.join('output', 'relatorio_anexo_I_preenchido.md')
RELATORIO_FINAL_PDF = os.path.join('output', 'relatorio_anexo_I_preenchido.pdf')

def main():
    print("[Agente Orquestrador] Iniciando Processo de Auditoria de Certificados UNITINS")
    print("=" * 70)
    
    # 1. Fase 1: Extração
    print("\n[Etapa 1] Acionando a ferramenta de Extração (Fase 1)...")
    extrator.main()
    
    # 2. Fase 2: Validação e Contratos
    print("\n[Etapa 2] Acionando a ferramenta de Validação (Fase 2)...")
    validador.main()
    
    if not os.path.exists(ARQUIVO_JSON):
        print("[Falha] Falha na orquestração: O arquivo JSON validado não foi gerado.")
        return
        
    # 3. Fase 3: Tool Calling
    print("\n[Etapa 3] Acionando ferramentas MCP de processamento (Fase 3)...")
    agrupados = tools_mcp.classificar_e_agrupar_certificados(ARQUIVO_JSON)
    if not agrupados:
        print("[Aviso] Nenhum certificado válido para processar.")
        return
        
    resultados = tools_mcp.calcular_horas_unitins(agrupados)
    tools_mcp.gerar_relatorio_anexo_I(resultados, RELATORIO_FINAL)
    
    print(f"Relatório Markdown dinâmico ({RELATORIO_FINAL}) gerado com sucesso!")

    # Converter Markdown para PDF
    print("Convertendo Markdown para PDF...")
    md_to_pdf(RELATORIO_FINAL, RELATORIO_FINAL_PDF)
    print(f"Relatório PDF ({RELATORIO_FINAL_PDF}) gerado com sucesso!")
    
    print("=" * 70)
    print("[Agente Orquestrador] Missão Concluída!")
    print(f"   O relatório final com as informações processadas está disponível em: {RELATORIO_FINAL_PDF}")

if __name__ == "__main__":
    main()
