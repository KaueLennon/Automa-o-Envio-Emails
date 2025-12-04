from colorama import init, Fore, Style
import os
from datetime import datetime
import smtplib
import email.message

# =========================
# VARIÁVEIS GLOBAIS
# =========================
lista_bandeira = ["N/A","COMPER","FORT","FARMÁCIA","TRUDYS","CD","PERA TURISMO","POSTO"]
lista_regional = ["N/A","MS","MT","DF","SC","RS","SP"]

adilsonMT = "email@email"
maicoSC = "email@email"
airtonMS = "email@email"
remuneracao = "email@email"
priscilaFort = "email@email"
banessaComper = "email@email"
elen = "email@email"

# Saudação de acordo com a hora atual
def saudacao(horario):
    if horario < 12:
        return "Bom dia"
    elif horario < 18:
        return "Boa tarde"
    else:
        return "Boa noite"

texto_saudacao = saudacao(datetime.now().hour)

# =========================
# FUNÇÕES
# =========================

def enviar_email(destinatario, corpo_email,assunto):

    msg = email.message.Message()
    msg['Subject'] = assunto
    msg['From'] = 'kauesouza@grpereira.com.br'
    msg['To'] = destinatario
    password = 'APAGADO' #SENHA_EXCLUIDA ----------------------------
    msg.add_header('Content-Type', 'text/html')
    msg.set_payload(corpo_email)

    s = smtplib.SMTP('smtp.gmail.com: 587')
    s.starttls()
    #Login Credentials for seding the mail
    s.login(msg['From'], password)
    s.sendmail(msg['From'], [msg['To']], msg.as_string().encode('utf-8'))
    print('✅ E-mail enviado')

def selecionar_data_inaug():
    print("\nDigite a Data de Inauguração da Loja:")
    dt_inaug = input()
    return dt_inaug

def selecionar_regional():
    print("\nEscolha a Regional da loja:")
    print("1. MS")
    print("2. MT")
    print("3. DF")
    print("4. SC")
    print("5. RS")
    print("6. SP")

    regional = int(input(Fore.GREEN + "Digite o número da Regional: "))
    return regional

def selecionar_bandeira():
    print("\nEscolha a bandeira da loja:")
    print("1. COMPER")
    print("2. FORT")
    print("3. FARMÁCIA")
    print("4. TRUDYS")
    print("5. CD")
    print("6. PERA TURISMO")
    print("7. POSTO")

    bandeira = int(input(Fore.GREEN + "Digite o número da bandeira: "))
    return bandeira

def selecionar_loja():
    init(autoreset=True)

    print(Fore.CYAN + "==============================")
    print(Fore.YELLOW + "AUTOMAÇÃO - ENVIAR E-MAIL".center(30))
    print(Fore.CYAN + "==============================\n")

    loja = int(input(Fore.CYAN + "Digite o número da Loja: "))
    return loja

def confirmar_loja(loja, bandeira, regional, data_inaug):
    os.system('cls')
    print(Fore.CYAN + f"CONFIRMAR OS DADOS:")
    print(Fore.CYAN + f"Loja: " + Fore.GREEN + f"{loja}")
    print(Fore.CYAN + f"Bandeira: " + Fore.GREEN + f"{lista_bandeira[bandeira]}")
    print(Fore.CYAN + f"Regional: " + Fore.GREEN + f"{lista_regional[regional]}")
    print(Fore.CYAN + f"Data da Inauguração: " + Fore.GREEN + f"{data_inaug}")

    selecao = input("\nS/N: ")
    if selecao.upper() != "S":
        main()
    else:
        print("🔁 Processando envio de e-mails...")

def email_embaladora(regional, bandeira,loja,data_inaug):
    if bandeira == 2:
        match regional:
            case 1:
                destinatario = airtonMS
            case 2:
                destinatario = adilsonMT
            case 3:
                destinatario = airtonMS
            case 4:
                destinatario = maicoSC
            case 5:
                destinatario = airtonMS
            case 6:
                destinatario = airtonMS
        
        loja_t = loja
        bandeira_t = lista_bandeira[bandeira]
        regional_t = lista_regional[regional]
        dt_inaug_t = data_inaug

        assunto = f"Loja {loja_t} - {bandeira_t} {regional_t} - Dados dos equipamentos Balança e embaladora"
        
        corpo_email = f"""
            <p><b>{texto_saudacao}!</b></p>
            <br>
            <p>Cadastramos a loja <b>{loja_t} - {bandeira_t} {regional_t}</b> e precisamos que, assim que você já tiver as informações, nos envie para configuração dados das balanças/embaladoras.</p>
            <p>Por gentileza, enviar IP, porta, dados de acesso FTP e os produtos do açougue.</p>
            <p>A loja esta com previsão de inauguração para a data: <b>{dt_inaug_t}</b></p> 
            <br>
            <p>Qualquer dúvida, estou à disposição.</p>
            """
        print("✉️ Email de Embaladora sendo enviado para: " + destinatario)
        enviar_email(destinatario,corpo_email,assunto)
    else:
        print("❌ Email de Embaladora não enviado")

def email_produtividade_frente_caixa(regional, bandeira,loja,data_inaug):
    if bandeira in [1,2]:
        destinatario = remuneracao
        loja_t = loja
        bandeira_t = lista_bandeira[bandeira]
        regional_t = lista_regional[regional]
        dt_inaug_t = data_inaug

        assunto = f"Loja {loja_t} - {bandeira_t} {regional_t} - Parâmetros de produtividade Frente de Caixa"
        
        corpo_email = f"""
            <p><b>Thabata, {texto_saudacao}!</b></p>
            <br>
            <p>Cadastramos a loja <b>{loja_t} - {bandeira_t} {regional_t}</b> e verificamos que é necessário cadastrar os parâmetros de produtividade de frente de caixa para a loja.</p>
            <p>Você pode verificar, por gentileza?</p>
            <p>A loja esta com previsão de inauguração para a data: <b>{dt_inaug_t}</b></p> 
            <br>
            <p>Qualquer dúvida, estou à disposição.</p>
            """
        print("✉️ Email de Produtividade Frente de Caixa sendo enviado para: " + destinatario)
        enviar_email(destinatario,corpo_email,assunto)
    else:
        print("❌ Email de Produtividade Frente de Caixa não enviado")

def email_troco_solidario(regional, bandeira,loja,data_inaug):
    if bandeira in [1,2]:
        match bandeira:
            case 1:
                destinatario = banessaComper
            case 2:
                destinatario = priscilaFort
        loja_t = loja
        bandeira_t = lista_bandeira[bandeira]
        regional_t = lista_regional[regional]
        dt_inaug_t = data_inaug

        assunto = f"Loja {loja_t} - {bandeira_t} {regional_t} - Troco Solidário"
        
        corpo_email = f"""
            <p><b>{texto_saudacao}!</b></p>
            <br>
            <p>Cadastramos a loja <b>{loja_t} - {bandeira_t} {regional_t}</b> e solicito o cadastro no Troco Solidário, por gentileza.</p>
            <p>A loja esta com previsão de inauguração para a data: <b>{dt_inaug_t}</b></p> 
            <br>
            <p>Qualquer dúvida, estou à disposição.</p>
            """
        print("✉️ Email de Troco Solidário sendo enviado para: " + destinatario)
        enviar_email(destinatario,corpo_email,assunto)
    else:
        print("❌ Email de Troco Solidário não enviado")


def email_diarizacao(regional, bandeira,loja,data_inaug):
    if bandeira in [1,2,3,4]:
        destinatario = elen
        loja_t = loja
        bandeira_t = lista_bandeira[bandeira]
        regional_t = lista_regional[regional]
        dt_inaug_t = data_inaug

        assunto = f"Loja {loja_t} - {bandeira_t} {regional_t} - Previsões Diarizações"
        
        corpo_email = f"""
            <p><b>Elen, {texto_saudacao}!</b></p>
            <br>
            <p>Cadastramos a loja <b>{loja_t} - {bandeira_t} {regional_t}</b> e  verificamos que não tem metas importadas para esta loja, pode nos enviar as metas de Diarização, por favor?</p>
            <p>A loja esta com previsão de inauguração para a data: <b>{dt_inaug_t}</b></p> 
            <br>
            <p>Qualquer dúvida, estou à disposição.</p>
            """
        print("✉️ Email de Diarização sendo enviado para: " + destinatario)
        enviar_email(destinatario,corpo_email,assunto)
    else:
        print("❌ Email de Diarização não enviado")

def email_telemetria(regional, bandeira,loja,data_inaug):
    if bandeira in [1,2]:
        match bandeira:
            case 1:
                destinatario = banessaComper
            case 2:
                destinatario = priscilaFort
        loja_t = loja
        bandeira_t = lista_bandeira[bandeira]
        regional_t = lista_regional[regional]
        dt_inaug_t = data_inaug

        assunto = f"Loja {loja_t} - {bandeira_t} {regional_t} - Cadastro de Telemetria"
        
        corpo_email = f"""
            <p><b>{texto_saudacao}!</b></p>
            <br>
            <p>Por gentileza, pode nos enviar os dados dos caixas da loja <b>{loja_t} - {bandeira_t} {regional_t}</b>.</p>
            <p>Quantidade de PDVs disponíveis, o total de self-checkout e o horário de funcionamento da loja.</p>
            <p>As informações são utilizadas por processos do desenvolvimento, um deles é responsável pelo cálculo das metas utilizadas na Telemetria.</p>
            <p>A loja esta com previsão de inauguração para a data: <b>{dt_inaug_t}</b></p> 
            <br>
            <p>Qualquer dúvida, estou à disposição.</p>
            """
        print("✉️ Email de Telemetria sendo enviado para: " + destinatario)
        enviar_email(destinatario,corpo_email,assunto)
    else:
        print("❌ Email de Telemetria não enviado")

def main():
    os.system('cls')
    loja = selecionar_loja()
    bandeira = selecionar_bandeira()
    regional = selecionar_regional()
    data_inaug = selecionar_data_inaug()
    confirmar_loja(loja, bandeira, regional, data_inaug)
    email_embaladora(regional, bandeira,loja,data_inaug)
    email_produtividade_frente_caixa(regional, bandeira,loja,data_inaug)
    email_troco_solidario(regional, bandeira,loja,data_inaug)
    email_diarizacao(regional, bandeira,loja,data_inaug)
    email_telemetria(regional, bandeira,loja,data_inaug)
    print("\n✅ Finalizado ✅")
    return loja, bandeira, regional, data_inaug

# =========================
# EXECUÇÃO
# =========================
if __name__ == '__main__':
    loja, bandeira, regional, data_inaug = main()
