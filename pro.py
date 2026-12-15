import json
import math
from pathlib import Path


ARCHIVO = Path(__file__).with_name("inventario.json")
TIPOS = {"1": "Libro", "2": "Película", "3": "Música"}


def cargar_datos(ruta=ARCHIVO):
    try:
        with Path(ruta).open(encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        raise ValueError(f"{Path(ruta).name} no contiene JSON válido.") from error
    if not isinstance(datos, list):
        raise ValueError("El inventario debe ser una lista.")
    return datos


def guardar_datos(coleccion, ruta=ARCHIVO):
    if not isinstance(coleccion, list):
        raise ValueError("El inventario debe ser una lista.")
    with Path(ruta).open("w", encoding="utf-8") as archivo:
        json.dump(coleccion, archivo, ensure_ascii=False, indent=2)
        archivo.write("\n")


def agregar_elemento(coleccion, tipo, titulo, autor, genero, valoracion):
    if tipo not in TIPOS.values():
        raise ValueError("El tipo debe ser Libro, Película o Música.")
    textos = [titulo, autor, genero]
    if any(not isinstance(texto, str) or not texto.strip() for texto in textos):
        raise ValueError("Título, autor y género son obligatorios.")
    try:
        puntuacion = float(valoracion)
    except (TypeError, ValueError) as error:
        raise ValueError("La valoración debe estar entre 0 y 10.") from error
    if not math.isfinite(puntuacion) or not 0 <= puntuacion <= 10:
        raise ValueError("La valoración debe estar entre 0 y 10.")
    elemento = {
        "tipo": tipo,
        "titulo": titulo.strip(),
        "autor": autor.strip(),
        "genero": genero.strip(),
        "valoracion": puntuacion,
    }
    return [*coleccion, elemento]


def buscar_elementos(coleccion, campo, texto):
    if campo not in {"titulo", "autor", "genero"}:
        raise ValueError("Campo de búsqueda no válido.")
    if not isinstance(texto, str) or not texto.strip():
        raise ValueError("El criterio de búsqueda no puede estar vacío.")
    consulta = texto.strip().casefold()
    return [item for item in coleccion if consulta in str(item.get(campo, "")).casefold()]


def actualizar_elemento(coleccion, indice, campo, valor):
    if not isinstance(indice, int) or indice < 1 or indice > len(coleccion):
        raise ValueError("El número de elemento no existe.")
    if campo not in {"titulo", "autor", "genero", "valoracion"}:
        raise ValueError("Campo de actualización no válido.")
    actualizado = dict(coleccion[indice - 1])
    if campo == "valoracion":
        try:
            puntuacion = float(valor)
        except (TypeError, ValueError) as error:
            raise ValueError("La valoración debe estar entre 0 y 10.") from error
        if not math.isfinite(puntuacion) or not 0 <= puntuacion <= 10:
            raise ValueError("La valoración debe estar entre 0 y 10.")
        actualizado[campo] = puntuacion
    elif not isinstance(valor, str) or not valor.strip():
        raise ValueError("El nuevo valor no puede estar vacío.")
    else:
        actualizado[campo] = valor.strip()
    return [
        actualizado if posicion == indice - 1 else item
        for posicion, item in enumerate(coleccion)
    ]


def eliminar_elemento(coleccion, indice):
    if not isinstance(indice, int) or indice < 1 or indice > len(coleccion):
        raise ValueError("El número de elemento no existe.")
    return [item for posicion, item in enumerate(coleccion, start=1) if posicion != indice]


def mostrar(coleccion):
    if not coleccion:
        print("La colección está vacía.")
        return
    for indice, item in enumerate(coleccion, start=1):
        print(
            f"{indice}. {item['tipo']}: {item['titulo']} — {item['autor']} "
            f"({item['genero']}) | Valoración: {item['valoracion']}"
        )


def main(input_fn=input, print_fn=print):
    while True:
        print_fn("\nAdministrador de colecciones")
        print_fn("1. Añadir  2. Listar  3. Buscar  4. Editar")
        print_fn("5. Eliminar  6. Filtrar por tipo  7. Salir")
        opcion = input_fn("Opción: ").strip()
        try:
            coleccion = cargar_datos()
            if opcion == "1":
                print_fn("1. Libro  2. Película  3. Música")
                tipo = TIPOS.get(input_fn("Tipo: ").strip())
                if tipo is None:
                    raise ValueError("Tipo de elemento no válido.")
                coleccion = agregar_elemento(
                    coleccion, tipo, input_fn("Título: "), input_fn("Autor/artista: "),
                    input_fn("Género: "), input_fn("Valoración (0-10): ")
                )
                guardar_datos(coleccion)
                print_fn("Elemento guardado.")
            elif opcion == "2":
                mostrar(coleccion)
            elif opcion == "3":
                print_fn("1. Título  2. Autor/artista  3. Género")
                campo = {"1": "titulo", "2": "autor", "3": "genero"}.get(input_fn("Campo: ").strip())
                if campo is None:
                    raise ValueError("Campo de búsqueda no válido.")
                mostrar(buscar_elementos(coleccion, campo, input_fn("Texto a buscar: ")))
            elif opcion == "4":
                mostrar(coleccion)
                indice = int(input_fn("Número del elemento: "))
                print_fn("1. Título  2. Autor/artista  3. Género  4. Valoración")
                campo = {
                    "1": "titulo", "2": "autor", "3": "genero", "4": "valoracion"
                }.get(input_fn("Campo: ").strip())
                if campo is None:
                    raise ValueError("Campo de actualización no válido.")
                coleccion = actualizar_elemento(
                    coleccion, indice, campo, input_fn("Nuevo valor: ")
                )
                guardar_datos(coleccion)
                print_fn("Elemento actualizado.")
            elif opcion == "5":
                mostrar(coleccion)
                coleccion = eliminar_elemento(coleccion, int(input_fn("Número del elemento: ")))
                guardar_datos(coleccion)
                print_fn("Elemento eliminado.")
            elif opcion == "6":
                print_fn("1. Libro  2. Película  3. Música")
                tipo = TIPOS.get(input_fn("Tipo: ").strip())
                if tipo is None:
                    raise ValueError("Tipo de elemento no válido.")
                mostrar([item for item in coleccion if item.get("tipo") == tipo])
            elif opcion == "7":
                return
            else:
                print_fn("Opción inválida. Elige un número del 1 al 7.")
        except (ValueError, OSError) as error:
            print_fn(f"No se pudo completar la operación: {error}")


if __name__ == "__main__":
    main()
