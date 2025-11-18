from playwright.sync_api import sync_playwright

def consultar_ofac(nombre: str):
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            url = "https://sanctionssearch.ofac.treas.gov/"
            page.goto(url, timeout=60000)

            page.wait_for_selector("#ctl00_MainContent_txtLastName", timeout=60000)

            palabras = nombre.split(" ")
            apellido = palabras[-1]

            page.fill("#ctl00_MainContent_txtLastName", apellido)

            page.click("#ctl00_MainContent_btnSearch")

            page.wait_for_timeout(5000)

            html = page.inner_text("body")

            browser.close()

            no_hits = "NO RESULTS" in html.upper() or "NO MATCHES" in html.upper()

            return {
                "ok": True,
                "tiene_antecedentes": not no_hits,
                "mensaje": "No apareces en la lista OFAC." if no_hits else "Posible coincidencia en la lista OFAC."
            }

    except Exception as e:
        return {"ok": False, "tiene_antecedentes": False, "mensaje": str(e)}
