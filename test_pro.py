import tempfile
import unittest
from pathlib import Path

from pro import (
    actualizar_elemento,
    agregar_elemento,
    buscar_elementos,
    cargar_datos,
    eliminar_elemento,
    guardar_datos,
)


class ColeccionTests(unittest.TestCase):
    def setUp(self):
        self.directorio = tempfile.TemporaryDirectory()
        self.ruta = Path(self.directorio.name) / "inventario.json"

    def tearDown(self):
        self.directorio.cleanup()

    def test_collection_add_search_and_delete(self):
        datos = agregar_elemento([], "Libro", "El libro", "Autor", "Ficción", "8.5")
        self.assertEqual(len(buscar_elementos(datos, "titulo", "LIBRO")), 1)
        datos = actualizar_elemento(datos, 1, "titulo", "Otro libro")
        self.assertEqual(datos[0]["titulo"], "Otro libro")
        self.assertEqual(eliminar_elemento(datos, 1), [])

    def test_json_storage_and_validation(self):
        self.assertEqual(cargar_datos(self.ruta), [])
        datos = agregar_elemento([], "Música", "Tema", "Artista", "Pop", 10)
        guardar_datos(datos, self.ruta)
        self.assertEqual(cargar_datos(self.ruta), datos)
        with self.assertRaisesRegex(ValueError, "entre 0 y 10"):
            agregar_elemento([], "Libro", "Título", "Autor", "Género", 12)


if __name__ == "__main__":
    unittest.main()
