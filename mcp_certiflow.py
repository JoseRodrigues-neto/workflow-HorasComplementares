import json

# Simulação de um Servidor MCP Minimalista (Tool Provider)

def classificar_e_agrupar_certificados(json_path):
    """
    [Tool] Lê o JSON de certificados validados e os agrupa por Aluno e Grupo.
    """
    with open(json_path, 'r', encoding='utf-8') as f:
        dados = json.load(f)
        
    agrupados = {}
    for cert in dados.get("certificados", []):
        aluno = cert["aluno"]
        grupo = cert["grupo_atividade"]
        
        if aluno not in agrupados:
            agrupados[aluno] = {
                "I - Ensino": [],
                "II - Pesquisa": [],
                "III - Extensão e Eventos Diversos": []
            }
            
        agrupados[aluno][grupo].append(cert)
        
    return agrupados

def calcular_horas_unitins(agrupados):
    """
    [Tool] Aplica tetos fictícios e limites da resolução para os grupos.
    Ex: Teto de 40h para eventos genéricos de extensão se a carga for muito alta.
    """
    resultados = {}
    
    for aluno, grupos in agrupados.items():
        resultados[aluno] = {"grupos": {}, "total_aprovado": 0, "total_solicitado": 0}
        
        for nome_grupo, certificados in grupos.items():
            soma_solicitada = sum(c["carga_horaria"] for c in certificados)
            soma_aprovada = 0
            
            # Aplicando tetos simulados da UNITINS (Regras de negócio)
            if nome_grupo == "III - Extensão e Eventos Diversos":
                # Teto global de 120h para extensão 
                soma_aprovada = min(soma_solicitada, 10)
            elif nome_grupo == "I - Ensino":
                # Teto de 90h
                soma_aprovada = min(soma_solicitada, 90)
            else:
                soma_aprovada = soma_solicitada # Pesquisa sem teto restrito
                
            resultados[aluno]["grupos"][nome_grupo] = {
                "certificados": certificados,
                "soma_solicitada": soma_solicitada,
                "soma_aprovada": soma_aprovada
            }
            
            resultados[aluno]["total_solicitado"] += soma_solicitada
            resultados[aluno]["total_aprovado"] += soma_aprovada
            
    return resultados

def gerar_relatorio_anexo_I(resultados, output_path):
    """
    [Tool] Gera o relatório em Markdown com tabelas baseadas nos cálculos.
    """
    with open(output_path, 'w', encoding='utf-8') as f:
        for aluno, dados in resultados.items():
            f.write(f"# Anexo I - Relatório de Atividades Complementares\n\n")
            f.write(f"**Aluno(a):** {aluno}\n\n")
            
            for nome_grupo, info in dados["grupos"].items():
                f.write(f"### {nome_grupo}\n")
                if not info["certificados"]:
                    f.write("*Nenhuma atividade registrada neste grupo.*\n\n")
                    continue
                    
                f.write("| Evento | Instituição | Horas Solicitadas | Horas Validadas |\n")
                f.write("|---|---|---|---|\n")
                
                # Para simplificar, rateia o aprovado entre os eventos ou apenas joga o total na tabela
                # Como é uma simulação, vamos apenas colocar a hora pedida de cada um
                for cert in info["certificados"]:
                    # Não estamos limitando por evento, só global no grupo
                    f.write(f"| {cert['evento']} | {cert['instituicao']} | {cert['carga_horaria']}h | - |\n")
                    
                f.write(f"| **Subtotal {nome_grupo}** | | **{info['soma_solicitada']}h** | **{info['soma_aprovada']}h** |\n\n")
                
            f.write("### Resumo Final\n")
            f.write(f"- **Total de Horas Solicitadas:** {dados['total_solicitado']}h\n")
            f.write(f"- **Total de Horas Validadas/Aprovadas (pós-teto):** {dados['total_aprovado']}h\n")
            f.write("\n---\n")
            
    return output_path
