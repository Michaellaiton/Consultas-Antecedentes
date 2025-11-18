from playwright.sync_api import sync_playwright

def consultar_procuraduria(nombre: str, cedula: str):
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            page.goto("https://www.procuraduria.gov.co/Pages/Consulta-de-Antecedentes.aspx", timeout=60000)

            page.wait_for_selector("input[id*='txtNumeroIdentificacion']", timeout=60000)

            page.fill("input[id*='txtNumeroIdentificacion']", cedula)
            page.select_option("select[id*='ddlTipoDocumento']", value="1")  # CC
            page.click("input[id*='btnConsultar']")

            page.wait_for_selector("div#divResultado", timeout=60000)

            resultado = page.inner_text("div#divResultado")

            browser.close()

            no_antecedentes = "NO REGISTRA ANTECEDENTES" in resultado.upper()

            return {
                "ok": True,
                "tiene_antecedentes": not no_antecedentes,
                "mensaje": "No tienes antecedentes en Procuraduría." if no_antecedentes else "Registra posibles antecedentes en Procuraduría."
            }

    except Exception as e:
        return {"ok": False, "tiene_antecedentes": False, "mensaje": str(e)}
