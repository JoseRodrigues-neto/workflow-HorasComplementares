import json
import os
from datetime import datetime

def classificar_e_agrupar_certificados(json_path):
    """
    [Tool] Lê o JSON de certificados validados e os agrupa por Aluno e Grupo.
    Exclui certificados marcados como cópia.
    """
    with open(json_path, 'r', encoding='utf-8') as f:
        dados = json.load(f)
        
    agrupados = {}
    for cert in dados.get("certificados", []):
        if cert.get("is_copia", False):
            continue  # Ignora as cópias
            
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

def formatar_minutos(total_minutos):
    """Formata minutos inteiros para o formato legível Xh Ymin."""
    horas = total_minutos // 60
    minutos = total_minutos % 60
    if minutos == 0:
        return f"{horas}h"
    return f"{horas}h{minutos}min"

def calcular_horas_unitins(agrupados):
    """
    [Tool] Aplica tetos da resolução para os grupos usando minutos.
    Retorna dicionário com horas solicitadas e validadas formatadas.
    """
    resultados = {}
    
    for aluno, grupos in agrupados.items():
        resultados[aluno] = {"grupos": {}, "total_solicitado_min": 0, "total_aprovado_min": 0}
        
        for nome_grupo, certificados in grupos.items():
            soma_solicitada = sum(c["carga_minutos"] for c in certificados)
            soma_aprovada = 0
            
            # Aplicando tetos simulados da UNITINS (Regras de negócio em minutos)
            if nome_grupo == "III - Extensão e Eventos Diversos":
                # Teto global de 120h (7200 minutos) para extensão 
                soma_aprovada = min(soma_solicitada, 120 * 60)
            elif nome_grupo == "I - Ensino":
                # Teto de 90h (5400 minutos)
                soma_aprovada = min(soma_solicitada, 90 * 60)
            else:
                # Pesquisa sem teto restrito (ou teto máximo geral)
                soma_aprovada = soma_solicitada
                
            resultados[aluno]["grupos"][nome_grupo] = {
                "certificados": certificados,
                "soma_solicitada_min": soma_solicitada,
                "soma_aprovada_min": soma_aprovada
            }
            
            resultados[aluno]["total_solicitado_min"] += soma_solicitada
            resultados[aluno]["total_aprovado_min"] += soma_aprovada
            
    return resultados

def gerar_relatorio_anexo_I(resultados, output_path):
    """
    [Tool] Gera o relatório Markdown com tabelas baseadas nos cálculos.
    """
    # Para o Anexo I, costuma ser um único aluno. Pegamos o primeiro.
    if not resultados:
        return output_path
        
    aluno = list(resultados.keys())[0]
    dados = resultados[aluno]
    data_hoje = datetime.now().strftime("%d/%m/%Y")
    
    # Montar a tabela de atividades padronizada com o Anexo I
    linhas_tabela = []
    
    for nome_grupo, info in dados["grupos"].items():
        for cert in info["certificados"]:
            atividade = str(cert.get("evento", "Não informado")).replace("\n", " ")
            especificacao = nome_grupo
            periodo = str(cert.get("data_realizacao", "Não informado")).replace("\n", " ")
            
            horas_solicitadas_str = formatar_minutos(cert["carga_minutos"])
            # Para o relatório item a item, exibimos o que foi validado inicialmente. 
            # O corte ocorre no somatório do grupo. Para o anexo I unitins, normalmente 
            # só lista-se. Vamos exibir as horas normais no item.
            horas_validadas_str = horas_solicitadas_str 
            
            linha = f"| {atividade} | {especificacao} | {periodo} | {horas_solicitadas_str} | {horas_validadas_str} |"
            linhas_tabela.append(linha)
            
    tabela_markdown = "\n".join(linhas_tabela)
    total_solic_str = formatar_minutos(dados["total_solicitado_min"])
    total_aprov_str = formatar_minutos(dados["total_aprovado_min"])
    
    md_content = f"""# ANEXO I
# REQUERIMENTO DE CONTABILIZAÇÃO DE CARGA HORÁRIA PARA AS ATIVIDADES

**Nome do aluno:** {aluno}  
| Atividade | Especificação (Ensino, Pesquisa ou Extensão) | Período de realização | Total de horas (solicitadas) | Total de horas (validadas) |
 
{tabela_markdown}
| **TOTAL GERAL** | | | **{total_solic_str}** | **{total_aprov_str}** |

<br><br>

 
"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(md_content)
        
    return output_path
