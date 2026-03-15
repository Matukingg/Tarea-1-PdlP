from rich.console import Console
from rich.traceback import install
from rich.table import Table
import json
install()
console=Console()

def abrir_archivo(nombre_archivo):
    with open(nombre_archivo, 'r', encoding="utf-8") as archivo:
        tareas = json.load(archivo)
    return {tarea["id"]: tarea for tarea in tareas}

def mostrar_tareas(tareas):
    table = Table(title="Tareas")
    table.add_column("ID", justify="right", style="cyan", no_wrap=True)
    table.add_column("categoria", style="magenta")
    table.add_column("dependencia", justify="center", style="green")

    for tarea in tareas.values():
        table.add_row(str(tarea["id"]), tarea["category"],tarea.get("dependence", "-"))

    console.print(table)

def main():
    tareas = abrir_archivo(input("Ingrese el nombre del archivo JSON con las tareas: "))
    mostrar_tareas(tareas)

main()