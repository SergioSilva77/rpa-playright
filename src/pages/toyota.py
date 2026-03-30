from src.core.base_page import BasePage
from src.config.settings import settings

class Toyota(BasePage):
    """
    Page Object específico para a tela inicial / pesquisa na Wikipedia.
    """
    URL = settings.BASE_URL

    # Locators da página documentados separados de modo limpo
    INPUT_EMAIL = '//input[@id="email"]'
    INPUT_PASSWORD = '//input[@type="password"]' # Ajustei o seletor para presumir o campo de senha
    BUTTON_SEND_EMAIL = "//button[text()='Enviar']"
    BUTTON_SEND_PASSWORD = '//input[@value="Entrar"]'

    def open(self):
        self.navigate(self.URL)

    def login(self, email: str, password: str):
        """Preenche o login e clica em enviar."""
        self.type_text(self.INPUT_EMAIL, email)
        self.click(self.BUTTON_SEND_EMAIL)
        self.wait_for_load_state("domcontentloaded")
        self.type_text(self.INPUT_PASSWORD, password)
        self.click(self.BUTTON_SEND_PASSWORD)
        self.wait_for_load_state("domcontentloaded")
