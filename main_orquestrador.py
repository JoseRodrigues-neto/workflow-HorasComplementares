import os
import sys
import subprocess

# Importar as fases do projeto
try:
    import fase1_extrator
    import fase2_validador
    import tools_certificados_unitins as tools_mcp
except ImportError as e:
    print(f"Erro ao importar módulos das fases: {e}")
    sys.exit(1)

ARQUIVO_JSON = 'certificados_extraidos.json'
RELATORIO_FINAL = 'relatorio_anexo_I_preenchido.md'
RELATORIO_FINAL_PDF = 'relatorio_anexo_I_preenchido.pdf'

def main():
    print("[Agente Orquestrador] Iniciando Processo de Auditoria de Certificados UNITINS")
    print("=" * 70)
    
    # 1. Fase 1: Extração
    print("\n[Etapa 1] Acionando a ferramenta de Extração (Fase 1)...")
    fase1_extrator.main()
    
    # 2. Fase 2: Validação e Contratos
    print("\n[Etapa 2] Acionando a ferramenta de Validação (Fase 2)...")
    fase2_validador.main()
    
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

    # Chamar md_to_pdf.py para gerar o PDF correspondente
    if os.path.exists("md_to_pdf.py"):
        print("Convertendo Markdown para PDF...")
        subprocess.run(["python", "md_to_pdf.py", RELATORIO_FINAL, RELATORIO_FINAL_PDF])
        print(f"Relatório PDF ({RELATORIO_FINAL_PDF}) gerado com sucesso!")
    
    print("=" * 70)
    print("[Agente Orquestrador] Missão Concluída!")
    print(f"   O relatório final com as informações processadas está disponível em: {RELATORIO_FINAL_PDF}")

if __name__ == "__main__":
    main()

