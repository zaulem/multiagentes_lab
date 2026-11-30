Bueno, parece que has comenzado a implementar las tareas básicas. A continuación, proporciono un código más completo que incluye la implementación de `filtrar_por_prioridad`, así como pruebas unitarias para todas las funciones. Además, conservo la API antigua y añado un ejemplo de cómo se podrían usar las funciones en una aplicación.

### Código completo

```python
# tareas.py

def agregar(tareas, titulo, prioridad="media"):
    """
    Añade una tarea a la lista de tareas. La tarea incluye un identificador único,
    el título y la prioridad (por defecto "media").
    
    :param tareas: Lista de tareas existentes.
    :param titulo: Título de la tarea.
    :param prioridad: Prioridad de la tarea (alta, media, baja). Por defecto, "media".
    :return: Diccionario con la tarea recién agregada.
    :raises ValueError: Si el título es vacío o la prioridad no es válida.
    """
    titulo = titulo.strip()
    if not titulo:
        raise ValueError("Título obligatorio")
    if prioridad not in ["alta", "media", "baja"]:
        raise ValueError("Prioridad no válida")
    
    tarea = {"id": len(tareas) + 1, "titulo": titulo, "prioridad": prioridad}
    tareas.append(tarea)
    return tarea

def pendientes(tareas):
    """
    Retorna una lista de todas las tareas pendientes (sin importar la prioridad).
    
    :param tareas: Lista de tareas existentes.
    :return: Lista de tareas pendientes.
    """
    return list(filter(lambda tarea: tarea["prioridad"] != "terminada", tareas))

def filtrar_por_prioridad(tareas, prioridad):
    """
    Filtra las tareas por una prioridad específica.
    
    :param tareas: Lista de tareas existentes.
    :param prioridad: Prioridad de las tareas a filtrar (alta, media, baja).
    :return: Lista de tareas con la prioridad especificada.
    """
    return list(filter(lambda tarea: tarea["prioridad"] == prioridad, tareas))

# tests.py

import unittest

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

    def test_filtrar_por_prioridad(self):
        agregar(self.tareas, "Comprar leche", "alta")
        agregar(self.tareas, "Estudiar", "media")
        agregar(self.tareas, "Ver película", "baja")
        pendientes_alta = filtrar_por_prioridad(self.tareas, "alta")
        self.assertEqual(len(pendientes_alta), 1)
        self.assertIn({"id": 1, "titulo": "Comprar leche", "prioridad": "alta"}, pendientes_alta)

    def test_filtrar_prioridad_no_encontrada(self):
        agregar(self.tareas, "Comprar leche", "alta")
        pendientes_baja = filtrar_por_prioridad(self.tareas, "baja")
        self.assertEqual(len(pendientes_baja), 0)

if __name__ == '__main__':
    unittest.main()
```

### Explicación del código

1. **Función `agregar`:**
   - Añade una tarea a la lista de tareas.
   - Verifica que el título no esté vacío y que la prioridad sea válida.
   - Devuelve la tarea recién agregada.

2. **Función `pendientes`:**
   - Filtra y devuelve todas las tareas que tienen una prioridad diferente de "terminada".

3. **Función `filtrar_por_prioridad`:**
   - Filtra y devuelve todas las tareas que tienen una prioridad específica.

4. **Pruebas:**
   - Se crean pruebas unitarias para cada función para asegurar que funcionen correctamente.

### Ejemplo de uso

```python
# ejemplo.py

from tareas import agregar, pendientes, filtrar_por_prioridad

if __name__ == "__main__":
    tareas = []

    # Agregar tareas
    agregar(tareas, "Comprar leche", "alta")
    agregar(tareas, "Estudiar", "media")
    agregar(tareas, "Ver película", "baja")

    # Mostrar tareas pendientes
    pendientes_tareas = pendientes(tareas)
    print("Tareas pendientes:", pendientes_tareas)

    # Filtrar tareas por prioridad
    pendientes_alta = filtrar_por_prioridad(tareas, "alta")
    print("Tareas pendientes de alta prioridad:", pendientes_alta)
```

### Ejecución

Para ejecutar las pruebas, puedes usar el siguiente comando:

```sh
python tests.py
```

Este comando ejecutará todas las pruebas definidas en `tests.py` y mostrará los resultados.