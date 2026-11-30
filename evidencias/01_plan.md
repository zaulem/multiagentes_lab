1) Contrato de API:

   a) agregar(tareas: list, titulo: str, prioridad: str = "media") -> dict
      - Añade una tarea a la lista de tareas. La tarea incluye un identificador único, el título y la prioridad (por defecto "media").
      - El título debe ser no vacío, de lo contrario se lanza ValueError.
      - Devuelve la tarea recién agregada.

   b) pendientes(tareas: list) -> list
      - Retorna una lista de todas las tareas pendientes (sin importar la prioridad).

2) Prioridades permitidas: alta, media, baja. Valor por defecto: media.

3) Validaciones y errores:

   - ValueError para títulos vacíos.
   - ValueError para prioridades que no estén entre alta, media o baja.

4) Criterios de aceptación numerados:

   1. La función agregar debe aceptar un título no vacío y una prioridad válida.
   2. La función pendientes debe devolver una lista de todas las tareas pendientes.
   3. La función agregar debe devolver una tarea con un identificador único.
   4. La función agregar debe lanzar ValueError para títulos vacíos.
   5. La función agregar debe lanzar ValueError para prioridades no válidas.

5) Pruebas a crear con unittest:

   a) Test para agregar:
      1. Agregar una tarea con título y prioridad válidas.
      2. Agregar una tarea con título vacío.
      3. Agregar una tarea con prioridad no válida.

   b) Test para pendientes:
      1. Agregar varias tareas con prioridades distintas y verificar que pendientes devuelve las tareas pendientes.

   c) Test para regresión:
      1. Agregar varias tareas y verificar que pendientes devuelve las tareas pendientes.

Ejemplo de pruebas en Python (no se escribe código Python):

```python
class TestTareas(unittest.TestCase):
    def setUp(self):
        self.tareas = []

    def test_agregar_valida(self):
        tarea = agregar(self.tareas, "Comprar leche", "alta")
        self.assertEqual(tarea, {"id": 1, "titulo": "Comprar leche", "prioridad": "alta"})
        self.assertEqual(len(self.tareas), 1)

    def test_agregar_vacio_titulo(self):
        with self.assertRaises(ValueError):
            agregar(self.tareas, "")

    def test_agregar_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            agregar(self.tareas, "Hacer la tarea", "urgente")

    def test_pendientes(self):
        agregar(self.tareas, "Comprar leche", "alta")
        agregar(self.tareas, "Estudiar", "media")
        agregar(self.tareas, "Ver película", "baja")
        pendientes_tareas = pendientes(self.tareas)
        self.assertEqual(len(pendientes_tareas), 2)
        self.assertIn({"id": 1, "titulo": "Comprar leche", "prioridad": "alta"}, pendientes_tareas)
        self.assertIn({"id": 2, "titulo": "Ver película", "prioridad": "baja"}, pendientes_tareas)

    def test_regresion(self):
        agregar(self.tareas, "Lavar los platos", "media")
        pendientes_tareas = pendientes(self.tareas)
        self.assertEqual(len(pendientes_tareas), 1)
        self.assertIn({"id": 1, "titulo": "Lavar los platos", "prioridad": "media"}, pendientes_tareas)

if __name__ == '__main__':
    unittest.main()
```

Esta es una versión resumida del contrato de API, validaciones y pruebas que podrías crear para este requerimiento MCP.