# servicios/servicio_notas.py
from __future__ import annotations
from modelos.registro_archivo import RegistroArchivo


class ServicioNotas:
    """
    Capa de servicios: contiene la lógica del sistema.
    No representa "un objeto del mundo real", sino acciones/operaciones sobre modelos.
    """

    def __init__(self, registro: RegistroArchivo) -> None:
        # Inyectamos el modelo (dependencia) para escribir notas
        self.registro = registro

    def agregar_nota(self, autor: str, contenido: str) -> None:
        # Lógica de negocio simple: formatear y guardar
        contenido = contenido.strip()
        if not contenido:
            raise ValueError("La nota no puede estar vacía.")

        self.registro.escribir(f"Autor={autor} | Nota={contenido}")

    def registrar_evento(self, evento: str) -> None:
        self.registro.escribir(f"EVENTO | {evento}")
