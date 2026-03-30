from playwright.sync_api import sync_playwright, Playwright, Browser, BrowserContext, Page
from src.config.settings import settings

class BrowserManager:
    """
    Gerenciador do ciclo de vida do navegador (Browser e Contexto) 
    usando Context Managers do Python (o bloco "with").
    """

    def __init__(self, headless: bool = settings.HEADLESS):
        self.headless = headless
        self._playwright_context_manager = None
        self.playwright: Playwright = None
        self.browser: Browser = None
        self.context: BrowserContext = None
        self.page: Page = None

    def __enter__(self) -> Page:
        """Inicializa o Playwright, o Chromium, o Contexto, e a Página e retorna a aba aberta."""
        print("[Setup] Iniciando Playwright e Chromium...")
        self._playwright_context_manager = sync_playwright()
        self.playwright = self._playwright_context_manager.__enter__()
        
        self.browser = self.playwright.chromium.launch(
            headless=self.headless,
            args=["--start-maximized"] # Abre maximizado, requer viewport no no_viewport=True para preencher tela real na lib
        )
        
        print("[Setup] Criando contexto e nova página...")
        self.context = self.browser.new_context(
            no_viewport=True, # Utiliza a tela inteira se usar maximize
            locale="pt-BR"
        )
        
        self.page = self.context.new_page()
        return self.page

    def __exit__(self, exc_type, exc_val, exc_tb):
        """No final do bloco with, fecha tudo de modo limpo em cascata."""
        print("[Teardown] Encerrando contexto e navegador...")
        if self.page:
            self.page.close()
        if self.context:
            self.context.close()
        if self.browser:
            self.browser.close()
        if self._playwright_context_manager:
            self._playwright_context_manager.__exit__(exc_type, exc_val, exc_tb)
