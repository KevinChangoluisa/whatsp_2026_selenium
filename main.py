import argparse
from pathlib import Path
import sys
import time
from typing import List
from urllib.parse import quote

from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def normalizar_numero(numero: str) -> str:
    limpio = "".join(ch for ch in numero if ch.isdigit())
    if not limpio:
        raise ValueError(f"Numero invalido: {numero}")
    return limpio


def abrir_driver(profile_dir: str) -> webdriver.Chrome:
    opciones = Options()
    opciones.add_argument("--start-maximized")
    profile_path = Path(profile_dir).resolve()
    profile_path.mkdir(parents=True, exist_ok=True)
    opciones.add_argument(f"--user-data-dir={profile_path}")
    driver = webdriver.Chrome(options=opciones)
    return driver


def esperar_login(driver: webdriver.Chrome, timeout: int = 120) -> None:
    print("Abriendo WhatsApp Web. Escanea el QR si es necesario...")
    driver.get("https://web.whatsapp.com/")
    try:
        WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div[contenteditable='true'][aria-label]"))
        )
        print("Sesion iniciada correctamente.")
    except TimeoutException:
        raise TimeoutException(
            "No se detecto el inicio de sesion dentro del tiempo esperado. "
            "Verifica que escaneaste el QR y vuelve a intentar."
        )


def enviar_mensaje(driver: webdriver.Chrome, numero: str, mensaje: str, timeout: int = 30) -> None:
    numero = normalizar_numero(numero)
    texto = quote(mensaje)
    url = f"https://web.whatsapp.com/send?phone={numero}&text={texto}"
    driver.get(url)

    try:
        caja = WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable((By.XPATH, "//div[@contenteditable='true'][@data-tab='10']"))
        )
        caja.click()
        caja.send_keys("\n")
        print(f"Mensaje enviado a +{numero}")
    except TimeoutException:
        print(f"No se pudo enviar al numero +{numero}. Revisa formato y disponibilidad en WhatsApp.")


def parsear_destinatarios(valor: str) -> List[str]:
    return [n.strip() for n in valor.split(",") if n.strip()]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Envia mensajes por WhatsApp Web usando Selenium."
    )
    parser.add_argument(
        "--to",
        required=True,
        help="Numero(s) destino en formato internacional, separados por coma. Ej: 5215512345678,5491123456789",
    )
    parser.add_argument(
        "--message",
        required=True,
        help="Texto del mensaje a enviar.",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=2.0,
        help="Segundos de espera entre cada envio (default: 2).",
    )
    parser.add_argument(
        "--profile-dir",
        default=".wweb_profile",
        help="Carpeta para guardar la sesion de Chrome/WhatsApp (default: .wweb_profile).",
    )
    args = parser.parse_args()

    destinatarios = parsear_destinatarios(args.to)
    if not destinatarios:
        print("Debes indicar al menos un numero con --to")
        return 1

    driver = abrir_driver(args.profile_dir)
    try:
        esperar_login(driver)
        for numero in destinatarios:
            enviar_mensaje(driver, numero, args.message)
            time.sleep(max(args.delay, 0))
    finally:
        print("Proceso finalizado. Cerrando navegador...")
        time.sleep(2)
        driver.quit()

    return 0


if __name__ == "__main__":
    sys.exit(main())
