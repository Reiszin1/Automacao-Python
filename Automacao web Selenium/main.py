from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# abrir o navegador
navegador = webdriver.Chrome()

# acessar um site
navegador.get("https://www.hashtagtreinamentos.com/")

# Colocar o navegador em tela cheia
navegador.maximize_window()

# # selecionar um elemento na tela
# botao_verde = navegador.find_element("class name","botao-verde" )

# # clicar em um elemento
# botao_verde.click()

lista_botoes = navegador.find_elements("class name", "header__titulo")
for botao in lista_botoes:
    if "Assinatura" in botao.text:
        botao.click()
        break


# selecionar uma aba
abas = navegador.window_handles
abas[0]

# selecionar uma aba
navegador.switch_to.window(abas[0])

# ir para um site diferente
navegador.get("https://www.hashtagtreinamentos.com/curso-python")

# escrever em um campo/form
navegador.find_element("id", "firstname").send_keys("Tiago")
navegador.find_element("id", "email").send_keys("email@email.com")
navegador.find_element("id", "phone").send_keys("13997583118")


botao_submit = navegador.find_element("id","_form_2475_submit" )

# dar scroll (colocar um elemento na tela) = navegador.execute_script("elemento.scrollIntoView({block: 'center'})")
navegador.execute_script("arguments[0].scrollIntoView({block: 'center'})", botao_submit)

espera = WebDriverWait(navegador, 10)

# Enviar dados
espera.until(EC.element_to_be_clickable(botao_submit))
botao_submit.click()

navegador.close()

# lista_botoes = navegador.find_elements("class name", "header__titulo")
# for botao in lista_botoes:
#     if "Assinatura" in botao.text:
#         botao.click()
#         break




time.sleep(10)