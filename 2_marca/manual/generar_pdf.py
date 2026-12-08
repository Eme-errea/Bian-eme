"""Genera 2_marca/Pulso_Manual_de_marca.pdf desde marca/manual/manual.html.
Uso: python3 2_marca/manual/generar_pdf.py  (necesita: pip install playwright && playwright install chromium)"""
import pathlib
from playwright.sync_api import sync_playwright
aqui = pathlib.Path(__file__).resolve().parent
salida = aqui.parent / "Pulso_Manual_de_marca.pdf"
with sync_playwright() as p:
    try:
        b = p.chromium.launch()
    except Exception:
        b = p.chromium.launch(channel="chrome")
    pg = b.new_page()
    pg.goto((aqui / "manual.html").as_uri())
    pg.evaluate("document.fonts.ready")
    pg.pdf(path=str(salida), width="1170px", height="827px", print_background=True, prefer_css_page_size=True)
    b.close()
print("PDF generado:", salida)
