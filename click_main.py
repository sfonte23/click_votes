from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from faker import Faker
import time

URL = "https://calemigos.calebito.com/galeria"
ESPERA_FINAL = 3  # segundos após clicar em "Votar Agora"
fake = Faker('pt_BR')

def gerar_telefone_ddd_22():
    parte1 = fake.numerify("9####")
    parte2 = fake.numerify("####")
    return f"(22) {parte1}-{parte2}"

def configurar_driver(headless: bool = False):
    options = Options()
    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
    return webdriver.Chrome(options=options)

def votar(vezes, texto, headless=False):
    for i in range(1, vezes + 1):
        print(f"\n🔁 Iniciando iteração {i}/{vezes}")
        driver = configurar_driver(headless)
        driver.get(URL)
        driver.maximize_window()
        actions = ActionChains(driver)
        wait = WebDriverWait(driver, 20)

        try:
            # Selecionar "Julia Duarte"
            wait.until(EC.presence_of_all_elements_located((By.XPATH, "//p[contains(@class, 'truncate')]")))
            time.sleep(1)
            elemento = wait.until(EC.presence_of_element_located((By.XPATH, f"//p[contains(text(), '{texto}')]")))
            driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", elemento)
            actions.move_to_element(elemento).click().perform()
            print(f"✅ Clique em '{texto}' realizado")
            time.sleep(1)

            # Botão votar
            botao = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="radix-:r6:"]/div[3]/button')))
            actions.move_to_element(botao).click().perform()
            print(f"✅ Botão após '{texto}' clicado")
            time.sleep(1)

            # Preencher telefone
            telefone_input = wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="phone"]')))
            telefone_fake = gerar_telefone_ddd_22()
            actions.move_to_element(telefone_input).click().send_keys(telefone_fake).perform()
            print(f"✅ Telefone inserido: {telefone_fake}")
            time.sleep(1)

            # Continuar com telefone
            continuar_btn = wait.until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Continuar com Telefone")]')))
            actions.move_to_element(continuar_btn).click().perform()
            print("✅ Botão 'Continuar com Telefone' clicado")
            time.sleep(2)

            # Votar agora
            botao_final = wait.until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(), "Votar Agora")]')))
            actions.move_to_element(botao_final).click().perform()
            print("✅ Botão 'Votar Agora' clicado")
            print(f"⏱️ Aguardando {ESPERA_FINAL} segundos após o voto...")
            time.sleep(ESPERA_FINAL)

        except Exception as e:
            print(f"⚠️ Erro na iteração {i}: {e}")

        finally:
            driver.quit()
            print("🧹 Navegador fechado, próxima iteração em breve...")

if __name__ == "__main__":
    print("🚀 Automação de Votação - Calebito")
    try:
        votos = int(input("Quantos votos deseja enviar? "))
        modo = input("Deseja ver o navegador enquanto executa? (s/n): ").strip().lower()
        headless = modo != "s"
        texto = str(input("Qual o nome do autor da obra? "))
        votar(votos,texto, headless=headless)
    except ValueError:
        print("❌ Número inválido. Digite apenas números inteiros.")
