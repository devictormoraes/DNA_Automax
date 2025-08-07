# Automação Pharmacy

Este projeto é uma aplicação Python com interface gráfica para automação de tarefas no sistema **Pharmacy**, desenvolvido com `Tkinter`, `CustomTkinter`, `PyAutoGUI`, `Pyperclip` e `Keyboard`. Ele automatiza rotinas operacionais, cadastros, movimentações financeiras e comerciais no sistema da farmácia.

---

## ✅ Funcionalidades

As automações são organizadas por **abas**, cada uma com um conjunto de ações específicas:

### 1 - Operacional
- **Abrir Sistema**: Inicializa automaticamente o sistema Pharmacy.
- **Login**: Realiza login automaticamente.
- **Fechar Janela**: Encerra a aplicação.

### 2 - Cadastro
- **Cadastrar Produto**
- **Cadastrar Cliente**
- **Cadastrar Usuário**

### 3 - Movimentação
- **Venda TM**
- **Venda NFC-e**
- **Venda NF-e**
- **Abrir Caixa**

### 4 - Financeiro
- **Recebimento de Crediário**: Automatiza recebimento por duplicata.

---

## 💻 Interface Gráfica

Desenvolvida com `CustomTkinter` e `Tkinter`. A aplicação exibe uma janela com **abas organizadas por setor**, facilitando o acesso às automações.

### Barra de Progresso
Cada automação tem uma barra de progresso que atualiza conforme as etapas são concluídas. Ela muda para **verde** ao finalizar o processo com sucesso.

---

## ⚠️ Detecção de Erros

Se uma imagem de erro (`Erro.png`) for detectada na tela durante qualquer automação:
- A automação será **interrompida automaticamente**.
- Uma captura de tela será salva como `screenshot_erro.png`.

---

## 📦 Requisitos

- **Python 3.x**
- Bibliotecas necessárias:
  - `tkinter`
  - `customtkinter`
  - `pyautogui`
  - `pyperclip`
  - `keyboard`
  - `time`

### Instalação:
```bash
pip install pyautogui customtkinter pyperclip keyboard
```

---

## ▶️ Como Executar

1. **Garanta que todas as bibliotecas estão instaladas.**
2. Execute o script principal:
   ```bash
   python automacao_pharmacy.py
   ```
3. Na interface:
   - Navegue pelas abas.
   - Escolha e execute a automação desejada.

### Interromper a automação:
- A automação pode ser interrompida automaticamente em caso de erro.
- Manualmente: pressione `Ctrl+C` no terminal.

---

## 🧠 Considerações Importantes

- O sistema utiliza **automação de tela**, então os elementos devem estar corretamente posicionados conforme as **coordenadas especificadas** no script.
- Verifique se o arquivo **Erro.png** está no diretório correto.
- Banco de dados necessário: `TESTEAUTOMAC.FDB` (ou "teste automação").