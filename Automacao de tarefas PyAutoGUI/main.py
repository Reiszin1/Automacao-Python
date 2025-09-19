import pyautogui
import time

# pyautogui.click
# pyautogui.press
# pyautogui.write

pyautogui.PAUSE = 0.5

# Abrir o navegador
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

# Digitar o site
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

# Fazer login
time.sleep(3)
pyautogui.click(x=835, y=378)  
pyautogui.write("seu_usuario")
pyautogui.press("tab")
pyautogui.write("senhafortr232")
pyautogui.press("enter")

# importar base de dados
import pandas as pd
tabela = pd.read_csv("produtos.csv")



# preencher o formulário com base de dados
time.sleep(3)
for linha in tabela.index:
    codigo = tabela.loc[linha, "codigo"]
    marca = tabela.loc[linha, "marca"]
    tipo = tabela.loc[linha, "tipo"]
    categoria = str(tabela.loc[linha, "categoria"])
    preco_unitario = str(tabela.loc[linha, "preco_unitario"])
    custo = str(tabela.loc[linha, "custo"])
    obs = str(tabela.loc[linha, "obs"])

    pyautogui.click(x=805, y=266)
    pyautogui.write(codigo)
    pyautogui.press("tab")
    pyautogui.write(marca)
    pyautogui.press("tab")
    pyautogui.write(tipo)
    pyautogui.press("tab")
    pyautogui.write(categoria)
    pyautogui.press("tab")
    pyautogui.write(preco_unitario)
    pyautogui.press("tab")
    pyautogui.write(custo)
    pyautogui.press("tab")

    if obs != "nan":
        pyautogui.write(obs)

    pyautogui.press("tab")
    pyautogui.press("enter")
    pyautogui.scroll(3000)
