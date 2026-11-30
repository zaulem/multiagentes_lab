import unittest
from tareas import agregar, pendientes, filtrar_por_prioridad


class TestTareas(unittest.TestCase):
    # --- Pruebas de base (regresión) ---
    def test_agregar(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["id"], 1)

    def test_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar([], "   ")

    def test_pendientes(self):
        tareas = []
        agregar(tareas, "A", "alta")
        agregar(tareas, "B")
        self.assertEqual(pendientes(tareas), tareas)

    # --- Pruebas nuevas de prioridad ---
    def test_prioridad_por_defecto(self):
        tarea = agregar([], "Leer")
        self.assertEqual(tarea["prioridad"], "media")

    def test_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            agregar([], "Leer", "urgente")

    def test_filtrar_por_prioridad(self):
        tareas = []
        agregar(tareas, "A", "alta")
        agregar(tareas, "B", "baja")
        agregar(tareas, "C", "alta")
        altas = filtrar_por_prioridad(tareas, "alta")
        self.assertEqual([t["titulo"] for t in altas], ["A", "C"])

    def test_filtrar_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            filtrar_por_prioridad([], "urgente")


if __name__ == "__main__":
    unittest.main()