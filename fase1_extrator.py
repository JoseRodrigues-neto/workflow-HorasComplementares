import os
import re
import glob
import json
from pypdf import PdfReader

PASTA_CERTIFICADOS = 'certificados'
ARQUIVO_SAIDA = 'descricoes_extraidas.json'

def extrair_texto_pdf(caminho):
    try:
        reader = PdfReader(caminho)
        texto = ""
        for page in reader.pages:
            texto += page.extract_text() + "\n"
        return texto
    except Exception as e:
        print(f"Erro ao ler {caminho}: {e}")
        return ""

def processar_texto_certificado(texto):
    # Verifica se parece um certificado ou declaração
    if not re.search(r'(certifica|certificado|declara|declaramos)', texto, re.IGNORECASE):
        return {
            "valido": False,
            "motivo": "Documento inválido: Não aparenta ser um certificado ou declaração."
        }

    # Verifica se o documento é da instituição esperada (UNITINS)
    if not re.search(r'(unitins|universidade estadual do tocantins|fundação universidade do tocantins)', texto, re.IGNORECASE):
        return {
            "valido": False,
            "motivo": "Documento inválido: Não aparenta ser da instituição (UNITINS)."
        }

    # Regex para buscar os campos, com tolerância para caracteres de encoding zoado
    
    # Nome do Aluno
    match_nome = re.search(r'Certificamos que\s+(.*?)\s+participou', texto, re.IGNORECASE | re.DOTALL)
    nome = match_nome.group(1).strip() if match_nome else "Informação incerta ou não encontrada"
    
    # Nome do Evento
    match_evento = re.search(r'participou do\(a\)\s+"(.*?)"', texto, re.IGNORECASE | re.DOTALL)
    if not match_evento:
        match_evento = re.search(r'participou do evento\s+(.*?)\s+realizado', texto, re.IGNORECASE | re.DOTALL)
    evento = match_evento.group(1).strip() if match_evento else "Informação incerta ou não encontrada"
    
    # Instituição
    match_inst = re.search(r'realizado\(a\) pela\s+([^\.,\(\n]+)', texto, re.IGNORECASE)
    instituicao = match_inst.group(1).strip() if match_inst else "Informação incerta ou não encontrada"
    
    # Carga Horária
    match_horas = re.search(r'carga hor.ria total de\s+(.*?)(?:\n|\r|$)', texto, re.IGNORECASE)
    horas = match_horas.group(1).strip() if match_horas else "Informação incerta ou não encontrada"
    
    # Data de Realização
    match_data = re.search(r'per.odo de\s+(.*?),\s+com', texto, re.IGNORECASE | re.DOTALL)
    data = match_data.group(1).strip() if match_data else "Informação incerta ou não encontrada"
    
    # Limpeza de quebras de linha no meio da string
    data = re.sub(r'\s+', ' ', data)
    horas = re.sub(r'\s+', ' ', horas)
    
    return {
        "valido": True,
        "Nome do Aluno": nome,
        "Nome do Evento": evento,
        "Instituição Emissora": instituicao,
        "Carga Horária": horas,
        "Data de Realização": data
    }

def main():
    arquivos_pdf = glob.glob(os.path.join(PASTA_CERTIFICADOS, '*.pdf'))
    
    if not arquivos_pdf:
        print("Nenhum PDF encontrado na pasta certificados.")
        return

    registros = []
    
    for arquivo in arquivos_pdf:
        print(f"Processando: {arquivo}")
        texto = extrair_texto_pdf(arquivo)
        if texto:
            dados = processar_texto_certificado(texto)
            dados['Arquivo Origem'] = os.path.basename(arquivo)
            registros.append(dados)
            
    with open(ARQUIVO_SAIDA, 'w', encoding='utf-8') as f:
        json.dump({"certificados_brutos": registros}, f, ensure_ascii=False, indent=4)
            
    print(f"Processamento da Fase 1 concluído. Dados gravados em {ARQUIVO_SAIDA}")

if __name__ == "__main__":
    main()
