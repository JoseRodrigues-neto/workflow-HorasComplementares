import os
import json
import yaml
import jsonschema
import re

ARQUIVO_ENTRADA = 'descricoes_extraidas.json'
ARQUIVO_SAIDA = 'certificados_extraidos.json'
CONTRATO_YAML = 'contrato_certificado.yaml'

def extrair_minutos(texto_horas):
    """Converte strings como '3 hora(s) e 45 minuto(s)' para minutos inteiros."""
    minutos_totais = 0
    
    match_hora = re.search(r'(\d+)\s*hora', texto_horas, re.IGNORECASE)
    if match_hora:
        minutos_totais += int(match_hora.group(1)) * 60
        
    match_min = re.search(r'(\d+)\s*minuto', texto_horas, re.IGNORECASE)
    if match_min:
        minutos_totais += int(match_min.group(1))
        
    return minutos_totais if minutos_totais > 0 else 60  # fallback para 1 hora

def classificar_atividade(evento):
    """Classifica o evento em um dos 3 grupos da UNITINS com base em palavras-chave."""
    evento_lower = evento.lower()
    
    if re.search(r'(monitoria|estágio|ensino|tutoria)', evento_lower):
        return "I - Ensino"
    elif re.search(r'(iniciação científica|pesquisa|pibic|artigo|publicação)', evento_lower):
        return "II - Pesquisa"
    else:
        # Extensão é o fallback mais comum (congressos, palestras, jornadas, minicursos)
        return "III - Extensão e Eventos Diversos"

def parse_json_para_dict(caminho_json):
    if not os.path.exists(caminho_json):
        print(f"Arquivo {caminho_json} não encontrado. Rode a fase 1 primeiro.")
        return []
        
    with open(caminho_json, 'r', encoding='utf-8') as f:
        dados = json.load(f)
        
    certificados = []
    vistos = set()
    
    for doc in dados.get("certificados_brutos", []):
        if not doc.get("valido", False):
            continue
            
        carga_minutos = extrair_minutos(doc.get('Carga Horária', '1 hora'))
        
        aluno = doc.get('Nome do Aluno', 'Informação incerta ou não encontrada')
        evento = doc.get('Nome do Evento', 'Informação incerta ou não encontrada')
        instituicao = doc.get('Instituição Emissora', 'Informação incerta ou não encontrada')
        data_realizacao = doc.get('Data de Realização', 'Informação incerta ou não encontrada')
        
        grupo = classificar_atividade(evento)
        
        chave_duplicata = (aluno, evento, carga_minutos)
        
        is_copia = False
        if chave_duplicata in vistos:
            is_copia = True
            evento = f"{evento} (Cópia)"
        else:
            vistos.add(chave_duplicata)
            
        certificados.append({
            "aluno": aluno,
            "evento": evento,
            "instituicao": instituicao,
            "carga_minutos": carga_minutos,
            "data_realizacao": data_realizacao,
            "grupo_atividade": grupo,
            "is_copia": is_copia
        })
            
    return certificados

def main():
    print("Iniciando conversão e validação (Fase 2)...")
    certificados_dict = parse_json_para_dict(ARQUIVO_ENTRADA)
    
    if not certificados_dict:
        return
        
    dados_finais = {"certificados": certificados_dict}
    
    # Carregar o schema YAML
    if not os.path.exists(CONTRATO_YAML):
        print(f"Erro: Contrato {CONTRATO_YAML} não encontrado.")
        return
        
    with open(CONTRATO_YAML, 'r', encoding='utf-8') as f:
        schema = yaml.safe_load(f)
        
    # Validar JSON gerado contra Schema
    try:
        jsonschema.validate(instance=dados_finais, schema=schema)
        print("Validação concluída com sucesso! Os dados respeitam o contrato UNITINS.")
    except jsonschema.exceptions.ValidationError as err:
        print(f"Erro de validação de dados: O documento não respeita o contrato.\nDetalhes: {err.message}")
        return
        
    # Salvar JSON
    with open(ARQUIVO_SAIDA, 'w', encoding='utf-8') as f:
        json.dump(dados_finais, f, ensure_ascii=False, indent=4)
        
    print(f"JSON gerado e salvo em {ARQUIVO_SAIDA}")

if __name__ == "__main__":
    main()

