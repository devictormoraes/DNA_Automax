import tkinter as tk
import pyautogui as pa
import time as ti
import customtkinter as ctk
import pyperclip as pc
import keyboard as ke
from tkinter import ttk

# JANELA PRINCIPAL
janela = ctk.CTk(fg_color="#032050")
janela.resizable(True, True)
janela.resizable(width=True, height=True)
janela.title("AUTOMACAO PHARMACY")
texto = ctk.CTkLabel(janela,text ="SELECIONE A AUTOMAÇÃO DESEJADA:",text_color="#1f6aa5")
texto.pack()
texto.pack(padx=0, pady=5)

# ABAS SISTEMA
Aba = ctk.CTkTabview(janela,width=350,height=300,fg_color="#032050")
Aba.pack(padx=0, pady=2)
Aba.add ("1 - OPERACIONAL")
Aba.add ("2 - CADASTRO")
Aba.add ("3 - MOVIMENTACAO")
Aba.add ("4 - FINANCEIRO")
Aba.tab("1 - OPERACIONAL").grid_columnconfigure(1,weight=1)
Aba.tab("2 - CADASTRO").grid_columnconfigure(1,weight=1)
Aba.tab("3 - MOVIMENTACAO").grid_columnconfigure(1,weight=1)
Aba.tab("4 - FINANCEIRO").grid_columnconfigure(1,weight=1)


# CAMINHO DA IMAGEM
imagem_erro = r'imagem_erro.png'



try:



        # ABA "OPERACIONAL"
        def abrir_sistema():

            #BARRA PROGRESSO
            resetar_barra()
            total_etapas = 13
            progresso_atual = 0

            #ATUALIZAR BARRA
            def atualizar_progresso():
                nonlocal progresso_atual
                progresso_atual += 1
                progresso = progresso_atual / total_etapas
                progress_bar.set(progresso)
                janela.update_idletasks()

            #ALTERA A COR / BARRA CONCLUÍDA
                if progresso_atual == total_etapas:
                    progress_bar.configure(progress_color="#00FF00")

            #AUTOMACAO
            atualizar_progresso()
            ti.sleep (3)
            atualizar_progresso()
            pa.PAUSE = 0.7
            atualizar_progresso()
            pa.press ('Win')  
            atualizar_progresso()
            pa.write ('C:')
            atualizar_progresso()
            pa.press ('Enter') 
            atualizar_progresso()
            pa.write ('DNACODE')
            atualizar_progresso()
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('Pharmacy')
            atualizar_progresso()
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('Farmacia.exe')
            atualizar_progresso()
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Esc')
            atualizar_progresso()
            #FIM
        def login():

            #BARRA PROGRESSO
            resetar_barra()
            total_etapas = 10 
            progresso_atual = 0

            #ATUALIZAR BARRA
            def atualizar_progresso():
                nonlocal progresso_atual
                progresso_atual += 1
                progresso = progresso_atual / total_etapas
                progress_bar.set(progresso)
                janela.update_idletasks()

                #ALTERA A COR / BARRA CONCLUÍDA
                if progresso_atual == total_etapas:
                    progress_bar.configure(progress_color="#00FF00")

            #AUTOMACAO
            atualizar_progresso()
            pa.sleep (3)
            atualizar_progresso()
            pa.PAUSE = 0.7
            atualizar_progresso()
            pa.doubleClick(x=1081, y=597)
            atualizar_progresso()
            pa.write ('1')
            atualizar_progresso()
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('1')
            atualizar_progresso()
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('1')
            atualizar_progresso()
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Esc')
            #FIM
        def fechar_janela():
            janela.destroy()

        # ABA "CADASTRO"
        def c_produtos():

            #BARRA PROGRESSO
            resetar_barra()
            total_etapas = 35
            progresso_atual = 0

            #ATUALIZAR BARRA
            def atualizar_progresso():
                nonlocal progresso_atual
                progresso_atual += 1
                progresso = progresso_atual / total_etapas
                progress_bar.set(progresso)
                janela.update_idletasks()

                #ALTERA A COR / BARRA CONCLUÍDA
                if progresso_atual == total_etapas:
                    progress_bar.configure(progress_color="#00FF00")
                    
            #AUTOMACAO
            atualizar_progresso()
            ti.sleep (3)
            pa.PAUSE = 0.7
            atualizar_progresso()
            pa.click(x=114, y=144)
            atualizar_progresso()
            pa.click(x=41, y=192)
            atualizar_progresso()
            pa.hotkey ('Alt','i')
            atualizar_progresso()
            pa.write ('NEOSORO INFANTIL 9MG/ML DESCONGESTIONANTE GOTAS 30ML')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('1')
            pa.press ("Enter")
            atualizar_progresso()
            pa.write ('1')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('1')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('1')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('CLORETO DE BENZALCONIO,CLORETO DE SODIO')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('7896714229768')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('CORREDOR A')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('4,85')
            pa.press ('Enter')
            pa.write ('4,49')
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('4,17')
            pa.press ('Enter')
            pa.write ('8,89')
            pa.press ('Enter')
            pa.press ('Enter')
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('7,45')
            pa.press ('Enter')
            pa.press ('Enter')
            pa.press ('Enter')
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('120')
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('3')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('24,32')
            pa.press ('Enter')
            atualizar_progresso()
            pa.doubleClick(x=1264, y=518)
            pa.write ("999")
            pa.click(x=953, y=825)
            pa.press ('Enter')
            atualizar_progresso()
            pa.click(x=741, y=378)
            pa.doubleClick(x=623, y=466)
            pa.write ('3')
            pa.press ('Enter')
            pa.write ('9999')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('1')
            pa.press ('Enter')
            pa.write ('1')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('A')
            pa.press ('Enter')
            pa.write ('B')
            pa.press ('Enter')
            pa.press ('Enter')
            pa.write ('5')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('01012025')
            pa.press ('Enter')
            pa.press ('Enter')
            pa.write ('12345678')
            pa.press ('Enter')
            pa.press ('Enter')
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('00')
            pa.press ('Enter')
            pa.write ('3')
            pa.press ('Enter')
            pa.write ('2')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ("1,401")
            pa.press ('Enter')
            pa.write ("1,607")
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('20')
            pa.press ('Enter')
            pa.write ('CAIXA')
            pa.press ('Enter')
            atualizar_progresso()
            pa.click(x=956, y=377)
            pa.write ('1')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('99')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('25')
            pa.press ('Enter')
            pa.hotkey ('Alt','c')
            atualizar_progresso()
            pa.hotkey ('Alt','c')
            pa.press ('Esc')
            atualizar_progresso()
            #FIM
        def c_cliente():

            #BARRA PROGRESSO
            resetar_barra()
            total_etapas = 22
            progresso_atual = 0

            #ATUALIZAR BARRA
            def atualizar_progresso():
                nonlocal progresso_atual
                progresso_atual += 1
                progresso = progresso_atual / total_etapas
                progress_bar.set(progresso)
                janela.update_idletasks()

                #ALTERA A COR / BARRA CONCLUÍDA
                if progresso_atual == total_etapas:
                    progress_bar.configure(progress_color="#00FF00")

            #AUTOMACAO       
            atualizar_progresso()
            ti.sleep (3)
            pa.PAUSE = 0.7
            pa.click(x=125, y=144)
            pa.click(x=410, y=198)
            pa.hotkey ('Alt', 'i')
            atualizar_progresso()
            pa.write ('CLIENTE TESTE DE CADASTRO')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Enter')
            pa.write ('NOME FANTASIA/APELIDO')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('AVENIDA GETULIO VARGAS')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('81')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('COMERCIO')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('CENTRO')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('SANTO ANTONIO DE PADUA')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('28470000')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Enter')
            pa.write ('01011994')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('AO LADO DA UNIMED')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('208409002')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('DETRAN')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Enter')
            pa.write ('29891830004')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('PROGRAMACAO')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('HOMOLOGADOR')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('2231990251')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('22988076310')
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Down')
            pa.press ('Enter')
            pa.press ('Up')
            pa.press ('Up')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('wwww.dnasistemas.com')
            pa.press ('Enter')    
            atualizar_progresso()
        def c_usuario_cadastrais():
            
            #BARRA PROGRESSO
            resetar_barra()
            total_etapas = 12
            progresso_atual = 0

            #ATUALIZAR BARRA
            def atualizar_progresso():
                nonlocal progresso_atual
                progresso_atual += 1
                progresso = progresso_atual / total_etapas
                progress_bar.set(progresso)
                janela.update_idletasks()

            #ALTERA A COR / BARRA CONCLUÍDA
                if progresso_atual == total_etapas:
                    progress_bar.configure(progress_color="#00FF00")

            #AUTOMACAO
            atualizar_progresso()
            ti.sleep (3)
            pa.PAUSE = 0.7
            pa.click(x=125, y=143)
            pa.click(x=485, y=197)
            pa.hotkey ('Alt', 'i')
            atualizar_progresso()
            pa.write ('USUARIO TESTE')
            pa.press ('Enter')
            pa.write ("AV GETULIO VARGAS")
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ("CENTRO")
            pa.press ('Enter')
            pa.write ("SANTO ANTONIO DE PADUA")
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('28470000')
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('31291536086')
            pa.press ('Enter')
            pa.write ('181350828')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('22981495070')
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('010197')
            pa.press ('Enter')
            pa.write ('HOMOLOGADOR')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('5')
            pa.press ('Enter')
            pa.write ('3')
            pa.press (['Enter','Enter','Enter','Enter','Enter'])
            atualizar_progresso()
            pa.press ('Space')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Tab')
            pa.press ('Enter')
            pa.press ('Esc')
            atualizar_progresso()
            #FIM
        def abrir_caixa():
            
            #BARRA PROGRESSO
            resetar_barra()
            total_etapas = 6
            progresso_atual = 0

            #ATUALIZAR BARRA
            def atualizar_progresso():
                nonlocal progresso_atual
                progresso_atual += 1
                progresso = progresso_atual / total_etapas
                progress_bar.set(progresso)
                janela.update_idletasks()

            #ALTERA A COR / BARRA CONCLUÍDA
                if progresso_atual == total_etapas:
                    progress_bar.configure(progress_color="#00FF00")

            #AUTOMACAO
            atualizar_progresso()
            ti.sleep (3)
            pa.PAUSE = 0.7
            pa.click(x=213, y=146)
            pa.press (['Tab','Tab','Tab','Tab','Tab','Tab','Tab','Tab'])
            pa.press ('Enter')
            atualizar_progresso()
            pa.hotkey ('Alt', 'i')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('1')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Enter')
            pa.press ('Esc')
            atualizar_progresso()
            #FIM
        
        # ABA MOVIMENTACOES
        def vendas_TM():

            #BARRA PROGRESSO
            resetar_barra()
            total_etapas = 8
            progresso_atual = 0

            #ATUALIZAR BARRA
            def atualizar_progresso():
                nonlocal progresso_atual
                progresso_atual += 1
                progresso = progresso_atual / total_etapas
                progress_bar.set(progresso)
                janela.update_idletasks()

            #ALTERA A COR / BARRA CONCLUÍDA
                if progresso_atual == total_etapas:
                    progress_bar.configure(progress_color="#00FF00")
            
            #AUTOMACAO
            atualizar_progresso()
            ti.sleep (3)
            pa.PAUSE = 0.7
            pa.click(x=899, y=473)
            atualizar_progresso()
            pa.hotkey  ('alt', 'v')
            pa.press ('1')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('1')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('2')
            pa.press ('F7')
            pa.press ('5')
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('F5')
            pa.hotkey ('Alt', '1')
            pa.hotkey ('Alt','4')
            pa.doubleClick(x=1029, y=529)
            pa.write ('2')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('150')
            pa.press ('Enter')
            pa.press ('Esc')
            atualizar_progresso()
            #FIM
        def vendas_NFC():

            #BARRA PROGRESSO
            resetar_barra()
            total_etapas = 8
            progresso_atual = 0

            #ATUALIZAR BARRA
            def atualizar_progresso():
                nonlocal progresso_atual
                progresso_atual += 1
                progresso = progresso_atual / total_etapas
                progress_bar.set(progresso)
                janela.update_idletasks()

            #ALTERA A COR / BARRA CONCLUÍDA
                if progresso_atual == total_etapas:
                    progress_bar.configure(progress_color="#00FF00")

            #AUTOMACAO
            atualizar_progresso()
            ti.sleep (3)
            pa.PAUSE = 0.7
            atualizar_progresso()
            pa.click(x=899, y=473)
            pa.hotkey  ('alt', 'c')
            pa.press ('1')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('1')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('2')
            pa.press ('F7')
            pa.press ('5')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Enter')
            pa.press ('F5')
            pa.hotkey ('Alt', '1')
            pa.hotkey ('Alt','4')
            pa.doubleClick(x=1029, y=529)
            pa.write ('2')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('150')
            pa.press ('Enter')
            pa.press ('Esc')
            atualizar_progresso()
            #FIM
        def venda_NFe():

            #BARRA PROGRESSO
            resetar_barra()
            total_etapas = 25
            progresso_atual = 0

            #ATUALIZAR BARRA
            def atualizar_progresso():
                nonlocal progresso_atual
                progresso_atual += 1
                progresso = progresso_atual / total_etapas
                progress_bar.set(progresso)
                janela.update_idletasks()

            #ALTERA A COR / BARRA CONCLUÍDA
                if progresso_atual == total_etapas:
                    progress_bar.configure(progress_color="#00FF00")

            #AUTOMACAO
            atualizar_progresso()
            ti.sleep (3)
            pa.PAUSE = 0.7
            atualizar_progresso()
            pa.click(x=211, y=145)
            pa.click(x=112, y=191)
            atualizar_progresso()
            pa.press ('Down')
            pa.press ('Enter')
            atualizar_progresso()
            pa.hotkey ('Alt', 'i')
            pa.press ('Tab')
            atualizar_progresso()
            pa.press ('Tab')
            pa.write ('1')
            pa.press ('Enter')
            atualizar_progresso()
            ti.sleep (3)
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('1')
            pa.press ('Tab')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('1')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('4')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Enter')
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.hotkey ('Alt','A')
            pa.press ('F7')
            pa.write ('3')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.hotkey ('Alt','C')
            pa.write ('CAIXA')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('RX')
            pa.press ('Enter')
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('1,814')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('1,321')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press (['Tab', 'Tab', 'Tab', 'Tab'])
            pa.write ('2,5')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('10,33')
            pa.press ('Enter')
            pa.write ('3,25')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('6,98')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press (['Tab', 'Tab', 'Tab', 'Tab','Tab', 'Tab', 'Tab', 'Tab'])
            pa.press ('Enter')
            atualizar_progresso()
            pa.press (['Enter', 'Enter', 'Enter'])
            pa.click(x=1409, y=355)
            pa.press ('Enter')
            atualizar_progresso()
            pa.press (['Tab', 'Tab', 'Tab', 'Tab','Tab', 'Tab'])
            pa.press ('Enter')
            pa.hotkey ('Alt', 'G')
            pa.write ('35')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press (['Tab', 'Tab', 'Tab', 'Tab','Tab', 'Tab'])
            pa.press ('Up')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press (['Tab','Tab','Tab','Tab','Tab','Tab','Tab','Tab','Tab','Tab','Tab'])
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Esc')
            #FIM

        #ABA "RECEBIMENTO"
        def executar_recebimento():

            #BARRA PROGRESSO
            resetar_barra()
            total_etapas = 6
            progresso_atual = 0

            #ATUALIZAR BARRA
            def atualizar_progresso():
                nonlocal progresso_atual
                progresso_atual += 1
                progresso = progresso_atual / total_etapas
                progress_bar.set(progresso)
                janela.update_idletasks()

            #ALTERA A COR / BARRA CONCLUÍDA
                if progresso_atual == total_etapas:
                    progress_bar.configure(progress_color="#00FF00")

            #AUTOMACAO
            atualizar_progresso()
            pa.sleep (3)
            pa.PAUSE = 0.7
            pa.press ("F3")
            atualizar_progresso()
            pa.press ('TAB')
            pa.write ('1')
            pa.press ('Enter')
            atualizar_progresso()
            pa.write ('1')
            pa.press ('Enter')
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Enter')
            atualizar_progresso()
            pa.press ('Enter')
            pa.press ('Enter')
            pa.press ('Esc')
            atualizar_progresso()
            #FIM

        #BOTOES 1-ABA "OPERACIONAL"
        botao = ctk.CTkButton(Aba.tab("1 - OPERACIONAL"),text="ABRIR SISTEMA",command=abrir_sistema)
        botao.pack(padx=1, pady=5)
        botao = ctk.CTkButton(Aba.tab("1 - OPERACIONAL"),text="LOGIN",command=login)
        botao.pack(padx=1, pady=5)
        
        #BOTOES 2-ABA CADASTRO
        botao = ctk.CTkButton(Aba.tab("2 - CADASTRO"),text="CADASTRAR PRODUTO",command=c_produtos)
        botao.pack(padx=1, pady=5)
        botao = ctk.CTkButton(Aba.tab("2 - CADASTRO"),text="CADASTRAR CLIENTE",command=c_cliente)
        botao.pack(padx=1, pady=5)
        botao = ctk.CTkButton(Aba.tab("2 - CADASTRO"),text="CADASTRAR USUARIO",command=c_usuario_cadastrais)
        botao.pack(padx=1, pady=5)

         #BOTOES 3-ABA MOVIMENTACAO
        botao = ctk.CTkButton(Aba.tab("3 - MOVIMENTACAO"),text="VENDA TM",command=vendas_TM)
        botao.pack(padx=1, pady=5)
        botao = ctk.CTkButton(Aba.tab("3 - MOVIMENTACAO"),text="VENDA NFC-e",command=vendas_NFC)
        botao.pack(padx=1, pady=5)
        botao = ctk.CTkButton(Aba.tab("3 - MOVIMENTACAO"),text="VENDA NF-e",command=venda_NFe)
        botao.pack(padx=1, pady=5)
        botao = ctk.CTkButton(Aba.tab("3 - MOVIMENTACAO"),text="ABRIR CAIXA",command=abrir_caixa)
        botao.pack(padx=1, pady=5)

        #BOTOES 4-ABA FINANCEIRO
        botao = ctk.CTkButton(Aba.tab("4 - FINANCEIRO"),text="RECEBIMENTO",command=executar_recebimento)
        botao.pack(padx=1, pady=5)

        #BOTAO FECHAR
        texto = ctk.CTkLabel(janela,text ="Não se esqueça de solicitar o banco de dados ''TESTEAUTOMAC.FDB''",text_color="#CC0000")
        texto.pack()
        texto.pack(padx=1, pady=1)
        botao = ctk.CTkButton(janela,width=1, text_color="#FFFFFF", text="FECHAR", hover_color="#FF2400",fg_color="#A62A2A",command=fechar_janela)
        botao.pack(padx=0, pady=10)

        # BARRA PROGRESSO
        progress_bar = ctk.CTkProgressBar(janela, width=455, corner_radius=10, progress_color="#1f6aa5")
        progress_bar.pack(pady=20)
        progress_bar.set(0)  # Inicia a barra de progresso em 0

        # RESETAR BARRA DE PROGRESSO
        def resetar_barra():
            progress_bar.set(0)  # Reseta a barra de progresso para 0
            progress_bar.configure(progress_color="#1f6aa5")  # Reseta a cor para a cor original
        

        #Manter Janela    
        janela.mainloop()            



except KeyboardInterrupt:
    print("Automação interrompida manualmente pelo usuário.")






