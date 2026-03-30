# 🤖 Automação Web com Playwright e Arquitetura Limpa (Python)

Este repositório contém uma infraestrutura profissional para automação web utilizando o framework **Playwright** junto com o padrão de design **Page Object Model (POM)** e conceitos de **Clean Architecture**.

O objetivo dessa estrutura é ser fácil de manter, altamente escalável e completamente segura contra vazamentos de memória (memory leaks) e processos de navegador travados em segundo plano.

---

## 📂 Estrutura do Projeto

A organização de pastas foi pensada para isolar a responsabilidade de cada etapa do código:

- **`src/config/`**: Variáveis e configurações sistêmicas (Headless mode, Base URL).
- **`src/core/`**: Abstrações limpas da API do Playwright.
  - `browser_manager.py`: Inicializa e encerra o contexto do navegador de forma segura.
  - `base_page.py`: O coração do projeto. Concentra todas as ações interativas de usuário (clicar, escrever, enviar atalhos, aguardar estados do site).
- **`src/pages/`**: Os *Page Objects*. Cada tela do seu negócio (como o Login do PowerBI ou a Wikipedia) se torna uma classe aqui. Locators são mantidos limpos no cabeçalho, separados das ações.
- **`main.py`**: O script principal que orquestra o fluxo.

---

## 🚀 Como Preparar o Ambiente

Siga este passo a passo para deixar o projeto rodando na sua máquina.

### 1. Pré-Requisitos
Você só precisa ter o **Python** instalado na sua máquina. Sendo Python 3.9 ou superior.

>(Opcional, porém recomendado) Crie um ambiente virtual antes de instalar as dependências:
> ```bash
> python -m venv venv
> venv\Scripts\activate   # No Windows
> # source venv/bin/activate # No Mac/Linux
> ```

### 2. Instalando as Dependências
Com o terminal aberto na raiz deste projeto, instale os pacotes necessários:

```bash
pip install -r requirements.txt
```

### 3. Instalando o Binário do Navegador do Playwright
O Playwright precisa baixar a versão correspondente do Chromium (o navegador que rodará internamente) para efetuar a automação em modo isolado.

```bash
python -m playwright install chromium
```

---

## ▶️ Como Executar o Projeto

Para testar o fluxo criado, basta rodar o arquivo principal na raiz do projeto:

```bash
python main.py
```
*Isto irá instanciar o `BrowserManager` internamente protegendo sua execução, criar o log no terminal, abrir o Chromium caso `HEADLESS=false` em `settings.py`, e efetuar todos os cliques previstos na classe.*

---

## 🛠️ Como Adicionar e Automatizar Novas Páginas

Criar novas rotinas e adicionar telas do seu CRM/ERP/Dashboards usando esta infraestrutura é extremamente simples. 

1. **Crie um novo arquivo** na pasta `src/pages/`, por exemplo: `dashboard.py`.
2. **Importe a classe de base** e crie as constantes de locadores XPath/CSS. Exemplo:

```python
from src.core.base_page import BasePage

class DashboardPage(BasePage):
    # Seletores
    BTN_GERAR_RELATORIO = "//button[@id='btn-report']"
    INPUT_DATA = "input.data-picker"

    # Ações
    def extrair(self, data: str):
        self.type_text(self.INPUT_DATA, data)
        self.click(self.BTN_GERAR_RELATORIO)
```

3. **Chame seu projeto no script principal**. Adicione ao seu `main.py`:

```python
        with BrowserManager(headless=False) as page:
            minha_pagina = DashboardPage(page)
            minha_pagina.navigate('https://meu-erx-xpto.com')
            minha_pagina.extrair("01/01/2026")
```

A base cuidará de todo o resto: o "type_text" vai limpar o campo automaticamente antes de escrever e o "click" esperará que o botão exista antes de clicar. Tudo a prova de falhas.
