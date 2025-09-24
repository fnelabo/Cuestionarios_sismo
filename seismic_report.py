import os
from jinja2 import Environment, FileSystemLoader
import pandas as pd

# Cargar datos sísmicos (simulado)
data = pd.DataFrame({
    "Fecha": ["2023-01-01", "2023-01-02"],
    "Magnitud": [4.5, 5.2],
    "Ubicación": ["Ciudad A", "Ciudad B"]
})

# Cargar plantilla HTML
env = Environment(loader=FileSystemLoader("templates"))
template = env.get_template("report_template.html")

# Renderizar informe
output = template.render(titulo="Informe Sísmico", datos=data.to_dict(orient="records"))

# Guardar informe
with open("informe_sismico.html", "w", encoding="utf-8") as f:
    f.write(output)

print("Informe generado: informe_sismico.html")
