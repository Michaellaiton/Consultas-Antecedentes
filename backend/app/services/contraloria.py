from playwright.sync_api import sync_playwright

def consultar_contraloria(nombre: str, cedula: str):
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            url = "https://www.contraloria.gov.co/web/guest/persona-natural"
            page.goto(url, timeout=60000)

            page.wait_for_selector("input[name='documento']", timeout=60000)

            page.fill("input[name='documento']", cedula)

            page.click("button[type='submit']")

            page.wait_for_timeout(5000)

            texto = page.inner_text("body")

            browser.close()

            no_antecedentes = "NO REGISTRA ANTECEDENTES" in texto.upper()

            return {
                "ok": True,
                "tiene_antecedentes": not no_antecedentes,
                "mensaje": "No tienes antecedentes en Contraloría." if no_antecedentes else "Registra posibles antecedentes en Contraloría."
            }

    except Exception as e:
        return {"ok": False, "tiene_antecedentes": False, "mensaje": str(e)}
