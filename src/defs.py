import locale
import os
import time
from datetime import datetime

import pandas as pd
import pyautogui as py
import pyperclip
import win32com.client
from openpyxl import load_workbook
from pywinauto import Desktop
from pywinauto.application import Application

from func import hotkey, press

locale.setlocale(locale.LC_TIME, 'Portuguese_Brazil.1252')
py.PAUSE = 0.5

# ============================================================================
# CONFIGURAÇÕES - Ajuste conforme seu ambiente
# ============================================================================
# Caminho completo da planilha Excel
ARQUIVO_EXCEL = r'[CAMINHO_BASE]\[NOME_PLANILHA].xlsx'

# Caminho base onde estão os PDFs organizados por mês
# Estrutura esperada: [CAMINHO_BASE_PDF]\[NUMERO]_[ANO] - [MES]\[NUMERO_CTE].pdf
CAMINHO_BASE_PDF = r'[CAMINHO_BASE_PDF]'

# Nome da conexão SAP configurada no SAP Logon
NOME_CONEXAO_SAP = '[NOME_CONEXAO_SAP]'

# Nome do usuário que será registrado na planilha ao processar
USUARIO_BOT = '[USUARIO_BOT]'

# CFOPs para preenchimento no SAP (ajuste conforme sua necessidade)
# CFOP para operações dentro do mesmo estado
CFOP_INTERNO = '[CFOP_INTERNO]'  # Exemplo: '1352/AA'
# CFOP para operações interestaduais
CFOP_EXTERNO = '[CFOP_EXTERNO]'  # Exemplo: '2352/AA'
# ============================================================================

# Caminho da planilha (usar configuração)
arquivo_excel = ARQUIVO_EXCEL
mes = datetime.now().strftime('%B').title().upper()
ano_atual = datetime.now().year

# Pegar o nuemro da NF que não foi feita pelo excel
def coletar_dados():
    # Carrega a planilha, especificando a aba com mês e ano atual
    df = pd.read_excel(arquivo_excel, sheet_name=f'{mes} {ano_atual} ')

    # Filtrar onde 'MIRO' está realmente ausente (NaN)
    df_filtrado = df[df['MIRO'].isna()]

    # Filtrar onde 'Tipo' não começa com letra
    df_filtrado = df_filtrado[
        ~df_filtrado['CTE/Dacte'].astype(str).str.match(r'^[A-Za-z]')
    ]

    # Verifica se encontrou linhas com MIRO ausente
    if not df_filtrado.empty:

        linha = df_filtrado.iloc[0]
        indice_linha = linha.name

        # Extrai os valores desejados
        provedor = str(linha['Provider'])
        enviado_fiscal = pd.to_datetime(linha['Enviado ao Fiscal']).strftime(
            '%d/%m/%Y'
        )
        nf_empresa = str(linha['NF-EMPRESA'])
        valorTotal = str(linha['ValorCTE/NFE(R$)'])
        po = str(linha['Pedido de Compra'])
        num_nf = str(linha['CTE/Dacte'])
        return {
            'provedor': provedor,
            'enviado_fiscal': enviado_fiscal,
            'nf_empresa': nf_empresa,
            'valorTotal': valorTotal,
            'po': po,
            'num_nf': num_nf,
            'indice_linha': indice_linha,
        }
    else:
        print("Nenhuma linha com 'MIRO' vazio encontrada.")


# Função para encontrar o pdf
def encontrar_pdf(num_nf):
    numero = datetime.now().month
    ano = datetime.now().year
    month = mes.capitalize()
    # Monta o caminho baseado na configuração e no mês atual
    # Formato esperado: [CAMINHO_BASE_PDF]\[NUMERO]_[ANO] - [MES]
    base_path = rf'{CAMINHO_BASE_PDF}\{numero:02d}_{str(ano)[-2:]} - {month}'

    def encontrar_pdf_por_nf(base_path, num_nf):
        for root, dirs, files in os.walk(base_path):
            for file in files:
                if file.lower() == f'{num_nf}.pdf'.lower():
                    return os.path.join(root, file)
        return None

    caminho_pdf = encontrar_pdf_por_nf(base_path, num_nf)
    return caminho_pdf


# Abrir o SAP -----------------------------------------------------------


def verificar_sap_aberto():
    try:
        # Tenta conectar ao SAP GUI
        sap_gui = win32com.client.GetObject('SAPGUI')
        application = sap_gui.GetScriptingEngine

        # Se conseguiu conectar, verifica se há conexões ativas
        if application.Children.Count > 0:
            print('SAP detectado. Ativando janela...')

            return True
        else:
            return False
    except:
        # Se não conseguiu conectar, o SAP não está aberto
        return False


def ativar_sap():
    desktop = Desktop(backend='uia')

    janela = None

    # Tenta encontrar a janela com "SAP Easy Access"
    try:
        janela = desktop.window(title_re='.*SAP Easy Access.*')
    except:
        janela = None

    # Se não encontrou, tenta "Enter Incoming Invoice"
    if not janela or not janela.exists():
        try:
            janela = desktop.window(
                title_re='.*Enter Incoming Invoice: Company Code 0000.*'
            )
        except:
            janela = None

    # Se encontrou alguma janela, ativa
    if janela and janela.exists():
        if janela.get_show_state() == 2:  # Minimizada
            janela.restore()
        janela.set_focus()
        time.sleep(1)
    else:
        print('Nenhuma janela SAP encontrada.')


def abrir_sap():
    desktop = Desktop(backend='uia')
    # Inicia o SAP Logon se não estiver aberto
    os.startfile(r'C:\Program Files (x86)\SAP\FrontEnd\SAPgui\saplogon.exe')
    time.sleep(5)  # Dá tempo para o SAP Logon abrir

    # Acessa o SAP GUI
    sap_gui = win32com.client.GetObject('SAPGUI')
    application = sap_gui.GetScriptingEngine

    # Abre a conexão (use o nome EXATO da conexão configurada no SAP Logon)
    connection = application.OpenConnection(NOME_CONEXAO_SAP, True)

    time.sleep(3)
    janela = desktop.window(title_re='.*SAP Easy Access.*')
    janela.maximize()
    print('SAP aberto e maximizado')


def entrar_miro():
    # Entrar na transação MIRO
    time.sleep(5)
    py.write('MIRO')
    py.press('enter')
    time.sleep(4)


def basic_data(dataEmissao, num_nf, serie, valorTotal, nf_empresa, po):
    # Preenche os dados básicos: data de emissão, NF + série, valor total,
    # texto de referência com NF da empresa, PO

    py.write(dataEmissao)
    py.press('tab')
    py.write(f'{num_nf}-{serie}')

    # Função press
    press('tab', 2)

    py.write(valorTotal)
    press('down', 2)
    py.write(f'CTE REF NF {nf_empresa}')
    py.hotkey('ctrl', 'tab')
    press('tab', 2)
    py.write(po)
    py.press('enter')

    time.sleep(2)

    hotkey('ctrl', 'tab', 1)
    hotkey('shift', 'tab', 14)

    py.PAUSE = 0.8

    py.write(f'CTE REF NF {nf_empresa}')
    py.press('enter')

    time.sleep(3)


def details(nf_empresa, reg_Origem, cep_Origem, reg_Destino, cep_Destino):
    # Mudar de aba details - ---------------------------------------------------
    hotkey('ctrl', 'tab', 5)
    press('right', 2)

    py.press('enter')
    time.sleep(2)

    # Inserir NF da empresa em header texto, inserir "c7" em NFtype, preencher com Região e CEP da origem e destino
    hotkey('ctrl', 'tab', 6)
    press('down', 3)
    py.write(nf_empresa)
    py.press('down')
    py.write('c7')
    py.press('enter')

    time.sleep(2)

    py.write(reg_Origem)
    py.press('tab')
    py.write(cep_Origem)
    py.press('tab')
    py.write(reg_Destino)
    py.press('tab')
    py.write(cep_Destino)
    py.press('tab')
    py.press('enter')

    time.sleep(2)


def withholding_tax():
    # Muda de aba para Withholding tax
    hotkey('ctrl', 'tab', 5)

    py.PAUSE = 0.8

    press('right', 2)

    py.press('enter')
    time.sleep(2)

    # Apaga qualquer informação que possa ter nas tres colunas  e da enter
    hotkey('ctrl', 'tab', 5)
    press('tab', 2)
    py.hotkey('ctrl', 'a')
    py.press('delete')
    time.sleep(2)


def page_NF(reg_Origem, reg_Destino):
    # Entra na parte de Nota Fiscal ----------------
    py.hotkey('shift', 'f9')

    # NA aba ovweview preencher coluna CFOP (SP-SP = começa com 13, fora - sp = 23)

    time.sleep(2)

    press('tab', 7)

    # Preenche CFOP baseado na origem e destino
    # Ajuste a lógica conforme sua necessidade (ex: mesma UF = CFOP interno)
    if reg_Origem == reg_Destino:
        py.write(CFOP_INTERNO)
    else:
        py.write(CFOP_EXTERNO)

    time.sleep(1)

    py.press('enter')
    time.sleep(2)
    py.press('enter')

    time.sleep(1)


def nfe_data(protocolo, dataEmissao, chave_acesso):
    # Muda para aba NF-e Data
    py.hotkey('shift', 'tab')

    press('right', 7)
    py.press('enter')

    # Preeenche com o protoclo e data de emissão ---------------
    py.press('tab')
    py.write(protocolo)
    py.press('tab')
    py.write(dataEmissao)

    # MAis para baixo na mesma aba, ele pega a chave de acesso, e digita o primeiro numero, depois digita o restante, e depois digita o ultimo numero.
    press('tab', 3)

    chave_acesso = chave_acesso.replace(' ', '')
    py.write(chave_acesso[0])
    py.press('tab')
    py.write(chave_acesso[1:-1])
    py.press('tab')
    py.write(chave_acesso[-1])

    time.sleep(1)


def simulate_and_save():
    # Volta e Simula o documento e salva
    py.press('f3')

    time.sleep(3)

    py.hotkey('ctrl', 'shift', 'f7')

    time.sleep(3)

    press('tab', 2)
    py.press('enter')

    time.sleep(3)

    py.hotkey('ctrl', 'f10')

    time.sleep(3)


def copy_miro():
    # Pega o numero da miro
    # Aqui ele copia a miro que esta selecionada e armazena em uma variavel ------------------
    py.hotkey('ctrl', 'a')
    time.sleep(0.5)
    py.hotkey('ctrl', 'c')

    # Aguarde um pouco para o clipboard atualizar
    time.sleep(0.2)

    # Agora pegue o texto do clipboard
    Miro = pyperclip.paste()

    return Miro


def preencher_excel(Miro, indice_linha):
    # Preenche na planilha com miro, usuario e data

    wb = load_workbook(arquivo_excel)
    ws = wb.active

    Usuario = USUARIO_BOT
    Data_Atual = datetime.now().strftime('%d/%m/%Y')

    # Encontra a coluna MIRO (assumindo que é a coluna que contém o cabeçalho "MIRO")
    coluna_miro = None
    for col in range(1, ws.max_column + 1):
        if ws.cell(row=1, column=col).value == 'MIRO':
            coluna_miro = col
            break
    coluna_usuario = None
    for col in range(1, ws.max_column + 1):
        if ws.cell(row=1, column=col).value == 'Usuario':
            coluna_usuario = col
            break
    coluna_data_lancamento = None
    for col in range(1, ws.max_column + 1):
        if ws.cell(row=1, column=col).value == 'Data de Lançamento':
            coluna_data_lancamento = col
            break
    if coluna_miro and coluna_usuario and coluna_data_lancamento:
        # Adiciona 2 ao índice porque openpyxl começa em 1 e a primeira linha é o cabeçalho
        ws.cell(row=indice_linha + 2, column=coluna_miro, value=Miro)
        ws.cell(row=indice_linha + 2, column=coluna_usuario, value=Usuario)
        ws.cell(
            row=indice_linha + 2,
            column=coluna_data_lancamento,
            value=Data_Atual,
        )
        # Salva o arquivo
        wb.save(arquivo_excel)
    else:
        print('Colunas não encontradas no arquivo Excel')


def anexar_pdf(miro, caminho):
    # voltar a MIRO anterior
    # time.sleep(2)
    # py.hotkey('ctrl', 'f10')
    # time.sleep(1)
    # py.write(miro)
    py.press('enter')
    time.sleep(3)

    # Anexar o pdf
    hotkey('ctrl', 'tab', 3)
    py.press('enter')
    time.sleep(2)
    hotkey('alt', 'tab', 2)
    time.sleep(1)
    py.press('enter')
    time.sleep(1.5)
    py.press('down')
    time.sleep(1.5)
    py.press('enter')
    time.sleep(2.5)

    # Abrir o caminho do pdf
    py.write(caminho)
    time.sleep(2)
    py.press('enter')
    time.sleep(8)

    # Volta o inicial da MIRO
    py.press('esc')
    time.sleep(1)
    py.press('esc')
    time.sleep(1)


def verificar_mais_linhas():
    """Verifica se ainda existem linhas com MIRO vazio no Excel e retorna a quantidade"""
    df = pd.read_excel(arquivo_excel, sheet_name=f'{mes} {ano_atual} ')
    df_filtrado = df[df['MIRO'].isna()]
    quantidade = len(df_filtrado)
    return quantidade > 0, quantidade
