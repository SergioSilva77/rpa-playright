# Projeto Playwright - Arquitetura Limpa e Elegante

Este plano propõe uma estrutura robusta e elegante para automação web utilizando o **Playwright com Python**. Focaremos em boas práticas como o padrão **Page Object Model (POM)** e a separação de responsabilidades (Clean Architecture).

## Visão Geral da Arquitetura

A estrutura será dividida nas seguintes camadas:
1. **Configuração (`config/`)**: Gerenciamento de variáveis de ambiente, URLs e configurações do navegador.
2. **Núcleo (`core/`)**: Classes base que interagem diretamente com a API do Playwright, abstraindo a complexidade técnica.
3. **Páginas (`pages/`)**: Onde os locators (seletores) e métodos específicos de cada página residem (Page Object Model).
4. **Testes e Execução (`tests/` e `main.py`)**: Onde os fluxos de negócios são de fato executados.

## Estrutura de Diretórios Proposta

```text
test-playright/
├── src/
│   ├── __init__.py
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py          # Configurações gerais (Headless, URLs, Timeouts)
│   ├── core/
│   │   ├── __init__.py
│   │   ├── browser_manager.py   # Gerenciamento de Browser, Contexto e Páginas
│   │   └── base_page.py         # Métodos genéricos: clique, escrita, espera, atalhos
│   ├── pages/
│   │   ├── __init__.py
│   │   └── base_page_impl.py    # Exemplo de uma página real (ex: página de busca)
├── tests/
│   ├── __init__.py
│   └── test_search.py       # Exemplo de teste automatizado (usando pytest)
├── main.py                      # Script de execução direta (sem framework de testes)
├── requirements.txt             # Dependências do projeto
```

## Detalhe dos Componentes

### 1. `src/core/base_page.py`
A espinha dorsal da interação. Conterá uma classe `BasePage` que recebe uma instância de `playwright.Page`.
Métodos planejados:
- `navigate(url)`: Abre a URL específica.
- `click(selector)`: Espera o elemento e clica.
- `type_text(selector, text)`: Escreve em um campo.
- `wait_for_element(selector, state)`: Espera o elemento ficar visível, anexado, etc.
- `send_shortcut(selector, key)`: Envia um atalho de teclado (ex: 'Enter', 'Escape').

### 2. `src/core/browser_manager.py`
Classe responsável por invocar a API do Playwright, iniciar o Chromium/Firefox/WebKit, configurar contextos (viewport, user agent) e retornar a página (`Page`) pronta para uso.

### 3. `src/pages/search_page.py` (Exemplo)
Herda da `BasePage`. Aqui os seletores não ficam espalhados pelo código, mas definidos como variáveis de classe ou constantes. Todos os métodos terão nomenclatura voltada a negócio.

## ❓ Perguntas em Aberto
> [!IMPORTANT]
> - Você concorda com o uso da linguagem **Python** para este projeto (baseado no seu histórico com `webrobotic`), ou prefere **Node.js/TypeScript**?
> - Prefere a implementação **Síncrona** (`sync_playwright`) ou **Assíncrona** (`async_playwright`)?
> - Há alguma página/URL específica que você gostaria de usar no exemplo, ou posso montar um que vá no Google e pesquise algo?

## Plano de Execução

1. Criar o `requirements.txt` com as bibliotecas necessárias.
2. Criar a estrutura completa de pastas do `src/`.
3. Implementar a camada `config` e `core` (os métodos customizados e eficientes de clique, espera e envio de atalho).
4. Construir uma página de exemplo em `pages/`.
5. Instalar as dependências via linha de comando local.
6. Gerar os testes e interações.
