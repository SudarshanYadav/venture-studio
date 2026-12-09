import sys,os
from playwright.sync_api import sync_playwright
d=os.path.abspath(os.path.join(os.path.dirname(__file__),".."))
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in((1366,900),(390,844)):
        pg=b.new_page(viewport={"width":w,"height":h}); errs=[]
        pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
        pg.goto("file://"+d+"/comparison.html"); pg.screenshot(path=f"{d}/calc/shot-{w}.png",full_page=True)
        print(w,"scrollWidth",pg.evaluate("document.documentElement.scrollWidth"),"errors",errs)
    b.close()
