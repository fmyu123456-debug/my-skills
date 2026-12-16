import sys, time, subprocess, tempfile, uno, os
sys.path.insert(0, "/root/.claude/skills/synced/d9ef7ebb-96ce-40b1-b3f7-4f8a80aa1c84_5bd60d34-a3da-4031-add7-162c9c208674/pptx/scripts/office")
from soffice import get_soffice_env
from com.sun.star.beans import PropertyValue
src, dst = map(os.path.abspath, sys.argv[1:3])
prof = tempfile.mkdtemp(prefix="lo_")
p = subprocess.Popen(["soffice", f"-env:UserInstallation=file://{prof}", "--headless", "--invisible", "--norestore",
                      '--accept=socket,host=127.0.0.1,port=2019;urp;'], env=get_soffice_env())
ctx = uno.getComponentContext()
res = ctx.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", ctx)
for _ in range(60):
    try: rc = res.resolve("uno:socket,host=127.0.0.1,port=2019;urp;StarOffice.ComponentContext"); break
    except Exception: time.sleep(1)
desk = rc.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", rc)
def pv(n, v): x = PropertyValue(); x.Name = n; x.Value = v; return x
doc = desk.loadComponentFromURL(uno.systemPathToFileUrl(src), "_blank", 0, (pv("Hidden", True),))
def walk(shape):
    if shape.supportsService("com.sun.star.drawing.GroupShape"):
        for i in range(shape.getCount()): walk(shape.getByIndex(i))
        return
    if hasattr(shape, "getText"):
        try:
            e = shape.getText().createEnumeration()
            while e.hasMoreElements():
                par = e.nextElement()
                try: par.setPropertyValue("ParaIsCharacterDistance", False)
                except Exception: pass
        except Exception: pass
pages = doc.getDrawPages()
n = 0
for i in range(pages.getCount()):
    pg = pages.getByIndex(i)
    for j in range(pg.getCount()): walk(pg.getByIndex(j)); n += 1
doc.storeToURL(uno.systemPathToFileUrl(dst), (pv("FilterName", "impress_pdf_Export"),))
doc.close(True)
try: desk.terminate()
except Exception: pass
p.wait(timeout=30)
print("shapes", n, "->", dst)
