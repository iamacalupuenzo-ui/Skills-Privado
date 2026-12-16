import sys, openpyxl, datetime
wb = openpyxl.load_workbook(sys.argv[1], data_only=True)
ws = wb["Estado por instituto"]
L = ["# Estado por instituto", "", f"Generado desde el Excel el {datetime.date.today():%d/%m/%Y}. Cada instituto: estado de la plataforma, acceso al hosting y tareas pendientes.", ""]
for r in ws.iter_rows(min_row=6, values_only=True):
    if not r[1] or not isinstance(r[0], int): continue
    L += [f"## {r[0]}. {r[1]}", "", f"- **Plataforma:** {r[14] or '—'}", f"- **Hosting verificado:** {r[3] or '—'}", f"- **Acceso al hosting:** {r[7] or '—'}", f"- **Responsable:** {r[13] or '—'}", ""]
    if r[16]:
        L += ["**Tareas pendientes:**", "", str(r[16]).strip(), ""]
open(sys.argv[2], "w", encoding="utf-8").write("\n".join(L))
ws = wb["Historial de comunicaciones"]
L = ["# Historial de comunicaciones", "", "Mensajes ya enviados o atendidos, por fecha. Los pendientes están en «Mensajes por enviar.md».", ""]
for r in ws.iter_rows(min_row=5, values_only=True):
    if not isinstance(r[0], int): continue
    f = r[6].strftime("%d/%m/%Y") if hasattr(r[6], "strftime") else "sin fecha"
    L += [f"## {r[0]}. {r[1]} · {r[3]}", "", f"- **Para:** {r[2]}", f"- **Estado:** {r[5]} ({f})"]
    if r[7]: L += [f"- **Resultado:** {r[7]}"]
    L += [""]
open(sys.argv[3], "w", encoding="utf-8").write("\n".join(L))
print("ok")
