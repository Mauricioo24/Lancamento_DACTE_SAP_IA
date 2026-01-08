import os
import sys
import time

import pyautogui as py
from dotenv import load_dotenv

from defs import (abrir_sap, anexar_pdf, ativar_sap, basic_data, coletar_dados,
                  copy_miro, details, encontrar_pdf, entrar_miro, nfe_data,
                  page_NF, preencher_excel, simulate_and_save,
                  verificar_mais_linhas, verificar_sap_aberto, withholding_tax)
from leituraPDF import leituraPDF
from logger import iniciar_logger

py.PAUSE = 0.5

# Descobre onde está o .env (funciona no .exe e no Python normal)
if getattr(sys, 'frozen', False):
    base_path = os.path.dirname(sys.executable)  # exe
else:
    base_path = os.path.dirname(__file__)        # script Python

# Inicializa o sistema de logging ANTES de qualquer print
logger = iniciar_logger(log_dir=os.path.join(base_path, 'logs'))

env_path = os.path.join(base_path, '.env')

# Verificar se o arquivo .env existe
if not os.path.exists(env_path):
    print(f'ERRO: Arquivo .env não encontrado em: {env_path}')
    print(
        'Certifique-se de que o arquivo .env está na mesma pasta do executável.'
    )
    print('O arquivo .env deve conter: GROQ_API_KEY=sua_chave_aqui')
    input('Pressione Enter para sair...')
    sys.exit(1)

# Carregar variáveis de ambiente
load_dotenv(env_path)

# Verificar se a chave foi carregada
if not os.getenv('GROQ_API_KEY'):
    print('ERRO: GROQ_API_KEY não encontrada no arquivo .env')
    print('Verifique se o arquivo .env contém: GROQ_API_KEY=sua_chave_aqui')
    input('Pressione Enter para sair...')
    sys.exit(1)

print(f'Arquivo .env carregado com sucesso de: {env_path}')

# Função para processar uma linha do Excel
def processar_linha(linha_atual, total_linhas):
    # Coletar dados da planilha
    dados = coletar_dados()
    print(f"A Nf que esta sendo processada é: {dados['num_nf']}")

    # CAminho para encontrar o pdf
    caminho_pdf = encontrar_pdf(dados['num_nf'])
    pdf_data = leituraPDF(caminho_pdf)

    print(pdf_data)

    dataEmissao = pdf_data['data_emissao']
    serie = pdf_data['serie']
    UF_remetente = pdf_data['UF_remetente']
    cep_remetente = pdf_data['cep_remetente']
    UF_destinatario = pdf_data['UF_destinatario']
    cep_destinatario = pdf_data['cep_destinatario']
    protocolo = pdf_data['protocolo']
    chave_acesso = pdf_data['chave_acesso']
    tomador_servico = pdf_data['tomador_servico']

    # Dados da planilha
    valorTotal = dados['valorTotal'].replace('.', ',')

    # Validação do CNPJ do tomador do serviço
    # Configure o CNPJ esperado conforme seu ambiente
    CNPJ_VALIDACAO = '[CNPJ_VALIDACAO]'  # Exemplo: '00000000000000'
    
    if tomador_servico != CNPJ_VALIDACAO:
        print(f'O tomador do serviço (CNPJ: {tomador_servico}) não corresponde ao CNPJ esperado ({CNPJ_VALIDACAO}).')
        sys.exit()

    # Verificar e ativar o SAP em cada iteração
    if not verificar_sap_aberto():
        print('SAP não está aberto. Abrindo...')
        abrir_sap()
        # Entrar na transação MIRO
        entrar_miro()
    else:
        # A função verificar_sap_aberto() já ativa a janela
        print('SAP está aberto. Ativando janela...')
        time.sleep(1)
        ativar_sap()
        time.sleep(1)

    # Preencher os dados basicos
    basic_data(
        dataEmissao,
        dados['num_nf'],
        serie,
        valorTotal,
        dados['nf_empresa'],
        dados['po'],
    )

    # Mudar para aba details
    details(
        dados['nf_empresa'],
        UF_remetente,
        cep_remetente,
        UF_destinatario,
        cep_destinatario,
    )

    # Mudar para aba withholding tax
    withholding_tax()

    # Mudar para aba page NF
    page_NF(UF_remetente, UF_destinatario)

    # Mudar para aba nfe data
    nfe_data(protocolo, dataEmissao, chave_acesso)

    # Simular e salvar
    simulate_and_save()

    # Copiar o numero da miro
    Miro = copy_miro()

    # Preencher a planilha com o numero da miro
    preencher_excel(Miro, dados['indice_linha'])

    # Voltar para a tela inicial da MIRO
    # voltar_miro()

    # Anexar o pdf
    anexar_pdf(Miro, caminho_pdf)

    print(f'Linha processada com sucesso. MIRO: {Miro}')
    return 'continuar'


# Loop principal para processar todas as linhas
def main():
    print('Iniciando processamento automático das linhas do Excel...')

    linha_atual = 1
    linhas_processadas = 0
    linhas_puladas = 0

    while True:
        tem_linhas, quantidade = verificar_mais_linhas()

        if not tem_linhas:
            print(
                'Nenhuma linha com MIRO vazio encontrada. Processamento concluído!'
            )
            break

        print(f'\n' + '=' * 50)
        print(f'Processando linha {linha_atual} de {quantidade}...')
        print('=' * 50)

        resultado = processar_linha(linha_atual, quantidade)

        if resultado == False:
            print('Nenhuma linha encontrada para processar. Encerrando.')
            break
        elif resultado == 'parar':
            print('Processamento interrompido. Encerrando.')
            break
        elif resultado == 'pular':
            print('Pulando para próxima linha...')
            linhas_puladas += 1
            continue

        print('Linha processada. Verificando próxima linha...')
        linhas_processadas += 1
        linha_atual += 1

    print('\n' + '=' * 50)
    print('RESUMO DO PROCESSAMENTO')
    print('=' * 50)
    print(f'Linhas processadas com sucesso: {linhas_processadas}')
    print(f'Linhas puladas: {linhas_puladas}')
    print(f'Total de linhas tratadas: {linhas_processadas + linhas_puladas}')
    print('\nProcessamento concluído!')


if __name__ == '__main__':
    try:
        main()
    except SystemExit:
        # Se o programa sair com sys.exit(), ainda fecha o logger
        logger.close()
        raise
    except Exception as e:
        # Em caso de erro inesperado, registra e fecha o logger
        print(f'ERRO CRÍTICO: {e}')
        logger.close()
        raise
    finally:
        # Garante que o logger seja fechado mesmo em caso de erro
        logger.close()
