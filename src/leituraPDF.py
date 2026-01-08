import json
import os
import sys

# Carrega compatibilidade de Pydantic DEPRECIADO ANTES de qualquer import do LangChain
import pydantic_compat  # Importa compatibilidade antes do LangChain

import pdfplumber
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_groq import ChatGroq

load_dotenv()


def leituraPDF(caminho):
    pdf_path = caminho

    texto = ''
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            texto += page.extract_text()

    llm = ChatGroq(
        model='meta-llama/llama-4-scout-17b-16e-instruct',
        api_key=os.getenv('GROQ_API_KEY'),
        temperature=0.0,
    )

    template = """
        Você é um assistente especializado em extrair informações de Notas Fiscais eletrônicas (NFe) para preenchimento de DACTE no sistema SAP.
        Analise a NF fornecida e extraia as seguintes informações em formato JSON:

        INFORMAÇÕES OBRIGATÓRIAS:
        1. data_emissao: Data e hora do documento
        2. serie: Número da série da NF (apenas números)
        3. UF_remetente: Sigla do estado de remetente (ex: SP, MG, RJ)
        4. cep_remetente: CEP do remetente (8 dígitos, sem formatação)
        5. UF_destinatario: Sigla do estado de destinatário (ex: SP, MG, RJ)
        6. cep_destinatario: CEP do destinatário (8 dígitos, sem formatação)
        7. protocolo: Número do protocolo de autorização (exatamente 15 dígitos, sem formatação)
        8. chave_acesso: toda a chave de acesso da NF (sem formatação)
        9. tomador_servico: Verifique o tomador do serviço, se for uma empresa, retorne o CNPJ.

        REGRAS IMPORTANTES:
        - Pegue a data que esta ao lado do numero do protocolo, remova a hora
        - Da serie exclua os 0 que estão no inicio, deixe somente o ultimo numero
        - Todos os CEPs devem ter exatamente 8 dígitos
        - As UF devem ser siglas de estados brasileiros (2 letras maiúsculas), se encontrar uma UF que não seja uma sigla de estado brasileiro, retrone a UF do Expeditor.
        - A data deve estar no formato dd.mm.yyyy
        - O protocolo deve ter exatamente 15 dígitos
        - A chave de acesso não deve ter nenhum ponto, hífen ou espaço, garanta que os numeros estejam corretos, extraia a chave de acesso completa sem faltar nenhum numero.
        - Remova todos os espaços, pontos, hífens e outros caracteres especiais dos números

        Se alguma informação não estiver disponível na NF, retorne "NÃO ENCONTRADO" para o campo específico.

        Responda SOMENTE em formato JSON válido, sem texto adicional.
        {texto}
        """

    prompt = PromptTemplate(template=template, input_variables=['texto'])

    parser = JsonOutputParser()
    chain = prompt | llm | parser

    result = chain.invoke({'texto': texto})

    result_json = result

    # Obter a chave de acesso completa
    chave_completa = result_json.get('chave_acesso')
    chave_completa = chave_completa.replace('.', '')
    chave_completa = chave_completa.replace('-', '')
    chave_completa = chave_completa.replace(' ', '')

    # Extrair apenas os 10 últimos dígitos da chave de acesso
    chave_acesso_final = (
        chave_completa[-10:]
        if chave_completa and len(chave_completa) >= 10
        else chave_completa
    )

    return {
        'data_emissao': result_json.get('data_emissao'),
        'serie': result_json.get('serie'),
        'UF_remetente': result_json.get('UF_remetente'),
        'cep_remetente': result_json.get('cep_remetente'),
        'UF_destinatario': result_json.get('UF_destinatario'),
        'cep_destinatario': result_json.get('cep_destinatario'),
        'protocolo': result_json.get('protocolo'),
        'chave_acesso': chave_acesso_final,
        'tomador_servico': result_json.get('tomador_servico'),
    }
