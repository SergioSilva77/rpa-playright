import time
from src.core.browser_manager import BrowserManager
from src.pages.toyota import Toyota

def run():
    print("=== Iniciando Automação Toyota ===")
    
    # Utilizamos o Context Manager que você mesmo definiu para "Clean Architecture"
    # Assim que terminar o tempo ou der uma execao, tudo vai encerrar sozinho sem locks zumbis
    with BrowserManager(headless=False) as page:
        
        try:
            toyota_page = Toyota(page)
            
            # Passo 1: Abrir URL especifica
            toyota_page.open()
            
            # Passo 2: Escrever e clicar (Método Login)
            email_teste = "a"
            senha_teste = "a"
            print(f"Fazendo login com o email: {email_teste}...")
            
            # Chama o método que escreve nos campos e clica
            toyota_page.login(email_teste, senha_teste)
            
            print(f"✅ Login executado com Sucesso!")
            
            # Passo extra para visualizar (remova em producao)
            print("Visualizando a tela final (5s)...")
            time.sleep(5)
            
        except Exception as e:
            print(f"❌ Ocorreu um erro no fluxo: {e}")

    print("=== Automação Finalizada Limpamente ===")

if __name__ == "__main__":
    run()
