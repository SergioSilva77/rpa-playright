from playwright.sync_api import Page, Locator
from typing import Optional
from src.config.settings import settings

class BasePage:
    """
    Classe base para fornecer métodos elegantes e limpos
    para interagir com componentes web em qualquer página.
    """

    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str) -> None:
        """Navega para a URL desejada."""
        print(f"[Ação] Navegando para: {url}")
        self.page.goto(url, timeout=settings.DEFAULT_TIMEOUT_MS)

    def click(self, selector: str) -> None:
        """Clica em um elemento após garantir que ele é acessível."""
        print(f"[Ação] Clicando no seletor: {selector}")
        self.page.locator(selector).click(timeout=settings.DEFAULT_TIMEOUT_MS)

    def type_text(self, selector: str, text: str, delay: int = 50) -> None:
        """
        Digita um texto caractere por caractere (mais humano), 
        ou de forma direta enviando todo o conteúdo.
        """
        print(f"[Ação] Escrevendo '{text}' em: {selector}")
        self.page.locator(selector).fill("") # Limpa o campo primeiro
        self.page.locator(selector).type(text, delay=delay, timeout=settings.DEFAULT_TIMEOUT_MS)

    def wait_for_element(self, selector: str, state: str = "visible") -> Locator:
        """
        Espera um elemento estar num determinado estado.
        Estados comuns: "attached", "detached", "visible", "hidden".
        Retorna o Locator do elemento para poder ser usado em sequência se desejado.
        """
        print(f"[Ação] Esperando elemento {selector} ficar {state}")
        locator = self.page.locator(selector)
        locator.wait_for(state=state, timeout=settings.DEFAULT_TIMEOUT_MS)
        return locator

    def send_shortcut(self, key: str) -> None:
        """
        Envia um atalho ou tecla específica no documento atual ou no foco ativo.
        Ex: 'Enter', 'Control+A', 'Escape'
        """
        print(f"[Ação] Enviando atalho de teclado: {key}")
        self.page.keyboard.press(key)

    def wait_for_load_state(self, state: str = "load") -> None:
        """
        Espera que a página atinja um determinado estado de carregamento.
        Pode ser 'load', 'domcontentloaded', 'networkidle'.
        """
        self.page.wait_for_load_state(state, timeout=settings.DEFAULT_TIMEOUT_MS)
