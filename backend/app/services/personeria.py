from playwright.sync_api import sync_playwright

def consultar_personeria(nombre: str, cedula: str):
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            url = "https://antecedentes.personeriabogota.gov.co/expedicion-antecedentes"
            page.goto(url, timeout=60000)

            page.wait_for_selector("input[formcontrolname='identificacion']", timeout=60000)

            page.fill("input[formcontrolname='identificacion']", cedula)

            page.click("button[type='submit']")

            page.wait_for_timeout(5000)

            contenido = page.inner_text("body")

            browser.close()

            no_antecedentes = "NO REGISTRA ANTECEDENTES" in contenido.upper()

            return {
                "ok": True,
                "tiene_antecedentes": not no_antecedentes,
                "mensaje": "No tienes antecedentes en Personería." if no_antecedentes else "Registra posibles antecedentes en Personería."
            }

    except Exception as e:
        return {"ok": False, "tiene_antecedentes": False, "mensaje": str(e)}
