# modelos/registro_archivo.py
from __future__ import annotations
from datetime import datetime
from typing import Optional, TextIO


class RegistroArchivo:
    """
    Modelo/Entidad: representa un recurso real del sistema: un archivo de registro (log).
    - __init__: inicializa atributos y abre el recurso (archivo).
    - __del__: intenta liberar el recurso (cerrar el archivo) cuando el objeto deja de existir.
    """

    def __init__(self, ruta_archivo: str, modo: str = "a", encoding: str = "utf-8") -> None:
        """
        CONSTRUCTOR (__init__):
        - Inicializa atributos obligatorios y valores por defecto.
        - Abre el archivo y deja el objeto listo para escribir.

        Atributos inicializados:
        - ruta_archivo: dónde se guardará el log.
        - modo: modo de apertura (por defecto "a" para agregar al final).
        - encoding: codificación del archivo.
        - _archivo: manejador interno del archivo (recurso a cerrar).
        """
        self.ruta_archivo = ruta_archivo
        self.modo = modo
        self.encoding = encoding

        # Recurso que debe "limpiarse" luego (cerrarse)
        self._archivo: Optional[TextIO] = open(self.ruta_archivo, self.modo, encoding=self.encoding)

        # Mensaje para evidenciar cuándo se ejecuta el constructor
        print(f"[__init__] Archivo abierto: {self.ruta_archivo} (modo={self.modo})")

    def escribir(self, mensaje: str) -> None:
        """Escribe una línea con fecha y hora en el archivo."""
        if self._archivo is None or self._archivo.closed:
            raise RuntimeError("No se puede escribir: el archivo está cerrado o no existe.")

        marca_tiempo = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._archivo.write(f"{marca_tiempo} | {mensaje}\n")
        self._archivo.flush()  # asegura que se guarde inmediatamente

    def cerrar(self) -> None:
        """
        Cierre explícito (buena práctica):
        Aunque exista __del__, es recomendable cerrar recursos manualmente.
        """
        if self._archivo is not None and not self._archivo.closed:
            self._archivo.close()
            print(f"[cerrar] Archivo cerrado explícitamente: {self.ruta_archivo}")

    def __del__(self) -> None:
        """
        DESTRUCTOR (__del__):
        - Intenta realizar "limpieza": cerrar el archivo si quedó abierto.

        IMPORTANTE:
        - __del__ se ejecuta cuando el recolector de basura destruye el objeto
          (por ejemplo, si ya no hay referencias).
        - NO hay garantía exacta del momento en que se ejecuta.
        - Puede ejecutarse al final del programa, o cuando se haga `del objeto`
          y luego el GC lo recoja.
        """
        try:
            if self._archivo is not None and not self._archivo.closed:
                self._archivo.close()
                print(f"[__del__] Archivo cerrado por destructor: {self.ruta_archivo}")
        except Exception:
            # Evitar errores no controlados en el destructor
            # (en la práctica, se podría registrar en otro sistema)
            pass
