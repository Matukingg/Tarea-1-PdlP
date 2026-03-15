import archivo
import mostrar
from rich.traceback import install
install()

def main():
    tareas = archivo.abrir_archivo(input("Ingrese el nombre del archivo JSON con las tareas: "))
    mostrar.mostrar_tareas(tareas)

main()