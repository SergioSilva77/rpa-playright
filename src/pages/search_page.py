from src.core.base_page import BasePage
from src.config.settings import settings

class WikipediaSearchPage(BasePage):
    """
    Page Object específico para a tela inicial / pesquisa na Wikipedia.
    """
    URL = settings.BASE_URL

    # Locators da página documentados separados de modo limpo
    INPUT_SEARCH = "input#searchInput"
    BUTTON_SEARCH = "button:has-text('Pesquisar')"
    FIRST_HEADING = "#firstHeading"

    def open(self):
        self.navigate(self.URL)

    def search_with_shortcut(self, keyword: str):
        """Busca inserindo texto e teclando Enter"""
        self.type_text(self.INPUT_SEARCH, keyword)
        self.send_shortcut("Enter")
        self.wait_for_load_state("domcontentloaded")

    def search_with_button(self, keyword: str):
        """Busca inserindo texto e clicando no botão"""
        self.type_text(self.INPUT_SEARCH, keyword)
        self.click(self.BUTTON_SEARCH)
        self.wait_for_load_state("domcontentloaded")

    def get_title(self) -> str:
        """Espera o cabeçalho carregar e retorna o seu texto."""
        locator = self.wait_for_element(self.FIRST_HEADING, state="visible")
        return locator.inner_text()
