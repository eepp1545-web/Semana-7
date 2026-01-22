# main.py
import gc  # para forzar recolección (solo para demostración)
from modelos.registro_archivo import RegistroArchivo
from servicios.servicio_notas import ServicioNotas


def main() -> None:
    print("=== INICIO DEL PROGRAMA ===")

    # 1) Se crea el modelo: aquí se ejecuta __init__ y se abre el archivo
    registro = RegistroArchivo("notas.log")

    # 2) Se crea el servicio: usa el modelo sin mezclar responsabilidades
    servicio = ServicioNotas(registro)

    # 3) Flujo principal del sistema
    servicio.registrar_evento("Sistema iniciado")
    servicio.agregar_nota("Erick", "Esta es mi primera nota con POO y archivos.")
    servicio.agregar_nota("Erick", "Probando constructor (__init__) y destructor (__del__).")
    servicio.registrar_evento("Notas guardadas correctamente")

    # Recomendación de buenas prácticas: cierre explícito
    # (Aunque existe __del__, es mejor cerrar recursos manualmente)
    # Si quieres ver solo el destructor, comenta la línea de abajo:
    # registro.cerrar()

    print("\n--- DEMOSTRACIÓN DEL DESTRUCTOR ---")
    print("Eliminando la referencia con `del registro`...")

    # 4) Eliminamos la referencia al objeto (podría disparar __del__ si el GC lo recoge)
    del registro

    # 5) Forzamos recolección para evidenciar el __del__ en un momento controlado
    print("Forzando GC (gc.collect()) para intentar ejecutar __del__ ahora...")
    gc.collect()

    print("\n=== FIN DEL PROGRAMA ===")
    print("Si el destructor no se imprimió antes, podría ejecutarse al cerrar el programa.")


if __name__ == "__main__":
    main()
