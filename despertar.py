import sys
from playwright.sync_api import sync_playwright

URLS_APPS = [
    "https://auditoriasergem-b5fmsrcsmldjt297pkbcet.streamlit.app/",
    "https://automatizacioncuentascobro-mc522jamiklvxlltpjhb8g.streamlit.app/",
    "https://automatizacionimpresionplanillassergem-fy9nskoxzjjsuednbvwnx8.streamlit.app/",
    "https://automatizacionsergemcanaveral-g75npuka98phcmkprnmwhp.streamlit.app/",
    "https://bluemareappgerencial-e3kprnbqzsqbebmwpkp9lc.streamlit.app/",
    "https://blumare-despachos-q45bu7xnguhecu4w8kdenk.streamlit.app/",
    "https://cargamasivapagossenalmas-2ytdv638txgtfhvhvueyve.streamlit.app/",
    "https://conexion-pagos-isp-aujjnccwxzvi4xqpmefrj2.streamlit.app/",
    "https://facturacionautomaticasenalmas-sjk4l642b26omvzqmkn4jh.streamlit.app/",
    "https://indicadoressergem-v8unrsuexspnaq2w42ax3p.streamlit.app/",
    "https://repartos-mzaur5xsptkmmbaudp7kqw.streamlit.app/"
]

def despertar_todas():
    errores = []
    print(f"🚀 Iniciando revisión de {len(URLS_APPS)} aplicaciones...")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            viewport={"width": 1280, "height": 720},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
        )
        page = context.new_page()

        for i, url in enumerate(URLS_APPS, start=1):
            print(f"\n[{i}/{len(URLS_APPS)}] 🔗 Visitando: {url}")
            try:
                page.goto(url, wait_until="domcontentloaded", timeout=60000)
                page.wait_for_timeout(4000)

                # Buscar el botón de despertar en la página principal o dentro de iframes
                boton = page.locator('button:has-text("Yes, get this app back up!")')
                if boton.count() == 0:
                    for frame in page.frames:
                        b_frame = frame.locator('button:has-text("Yes, get this app back up!")')
                        if b_frame.count() > 0:
                            boton = b_frame
                            break

                if boton.count() > 0:
                    print("⚠️ App dormida (Zzz). Haciendo clic para despertar...")
                    boton.first.click()
                    # Esperar hasta 90 segundos a que Streamlit levante el contenedor real
                    page.wait_for_selector('[data-testid="stAppViewContainer"]', timeout=90000)
                    page.wait_for_timeout(5000)
                    print("🎉 ¡Despertada y activa!")
                else:
                    # Confirmar que la aplicación cargó correctamente
                    page.wait_for_selector('[data-testid="stAppViewContainer"]', timeout=45000)
                    page.wait_for_timeout(3000)
                    print("✅ Ya estaba despierta y operativa.")

            except Exception as e:
                print(f"❌ Error con {url}: {e}")
                errores.append(url)

        browser.close()
        print("\n🛑 Navegador cerrado.")

    if errores:
        print(f"\n⚠️ Resumen: Fallaron {len(errores)} aplicaciones:")
        for err in errores:
            print(f" - {err}")
        sys.exit(1)
    else:
        print("\n✨ ¡Todas las aplicaciones están despiertas y operativas!")

if __name__ == "__main__":
    despertar_todas()
