# Automação de Tarefas — Cadastro de Produtos via PyAutoGUI

> **Resumo:** Este projeto automatiza o **cadastro de produtos em um site** a partir de um arquivo `produtos.csv`, usando [PyAutoGUI](https://pyautogui.readthedocs.io/) para acionar o teclado/mouse e [pandas](https://pandas.pydata.org/) para ler a base de dados.


---

## ✨ O que o script faz
1. Abre o **Google Chrome** via atalho do Windows.
2. Acessa a URL definida no código.
3. Realiza o **login** (usuário/senha presentes no script — ver seção de segurança).
4. Lê o arquivo `produtos.csv`.
5. Para cada linha, **preenche o formulário** do site e envia.

---

## 🧩 Dependências
- Python 3.9+
- Windows (o script usa a tecla **Win** para abrir o Chrome)
- Bibliotecas Python:
  - `pyautogui`
  - `pandas`

---

## 📦 Formato do `produtos.csv`
O script espera as colunas abaixo

| coluna          | tipo     | exemplo            |
|-----------------|----------|--------------------|
| `codigo`        | texto    | `ABC-001`          |
| `marca`         | texto    | `Acme`             |
| `tipo`          | texto    | `Notebook`         |
| `categoria`     | texto    | `Eletrônicos`      |
| `preco_unitario`| número   | `3499.90`          |
| `custo`         | número   | `2800.00`          |
| `obs`           | texto    | `Lançamento 2025`  |

---

## 🖱️ Calibração de coordenadas (x, y)
As coordenadas do `pyautogui.click(x=..., y=...)` podem variar entre máquinas. Para **descobrir** as suas:

```python
import pyautogui, time
time.sleep(3)               # 3s para você posicionar o mouse
print(pyautogui.position()) # mostra (x, y) no terminal
```

- Posicione o mouse exatamente **sobre o campo/botão** desejado durante a contagem e anote os valores.
- Substitua no script os pontos:
  - Campo de login (`click(x=835, y=378)`)
  - Primeiro campo do formulário (`click(x=805, y=266)`)

> Refaça a calibração sempre que mudar **resolução**, **monitor**, **DPI** ou **layout do site**.

