import tkinter as tk
import customtkinter as ctk
import pyautogui as pa
import time as ti

# JANELA PRINCIPAL
janela = ctk.CTk(fg_color="#032050")
janela.title("AUTOMACAO PHARMACY")
janela.geometry("400x300")

# Barra de Progresso Customizada
progress_bar = ctk.CTkProgressBar(janela, width=300, height=20, corner_radius=10, fg_color="#D3D3D3", progress_color="#32CD32")
progress_bar.pack(pady=20)
progress_bar.set(0)  # Inicia a barra de progresso em 0

# Função para resetar a barra de progresso
def resetar_barra():
    progress_bar.set(0)  # Reseta a barra de progresso para 0
    progress_bar.configure(progress_color="#32CD32")  # Reseta a cor para a cor original

# Função abrir_sistema com barra de progresso
def abrir_sistema():
    resetar_barra()  # Reseta a barra de progresso antes de iniciar a automação
    total_etapas = 6  # Número de etapas na automação
    progresso_atual = 0
    
    def atualizar_progresso():
        nonlocal progresso_atual
        progresso_atual += 1
        progresso = progresso_atual / total_etapas
        progress_bar.set(progresso)
        janela.update_idletasks()
        
        # Se o progresso estiver completo, mudar a cor da barra para verde
        if progresso_atual == total_etapas:
            progress_bar.configure(progress_color="green")

    # Etapa 1: Pausa inicial
    ti.sleep(2)
    atualizar_progresso()  # Atualiza a barra para a etapa 1
    
    # Etapa 2: Abrir o Menu Iniciar
    pa.PAUSE = 1
    pa.press('Win')
    atualizar_progresso()  # Atualiza a barra para a etapa 2
    
    # Etapa 3: Acessar o diretório C:
    pa.write('C:')
    pa.press('Enter')
    atualizar_progresso()  # Atualiza a barra para a etapa 3
    
    # Etapa 4: Navegar até o diretório DNACODE
    pa.write('DNACODE')
    pa.press('Enter')
    atualizar_progresso()  # Atualiza a barra para a etapa 4
    
    # Etapa 5: Acessar a pasta Pharmacy
    pa.write('Pharmacy')
    pa.press('Enter')
    atualizar_progresso()  # Atualiza a barra para a etapa 5
    
    # Etapa 6: Executar o arquivo Farmacia.exe
    pa.write('Farmacia.exe')
    pa.press('Enter')
    atualizar_progresso()  # Atualiza a barra para a etapa 6

# Botão para iniciar a automação
botao = ctk.CTkButton(janela, text="Iniciar Automação", command=abrir_sistema)
botao.pack(pady=20)

# Manter Janela
janela.mainloop()