# Administrador anónimo de colecciones

Aplicación de consola para registrar y consultar una colección de libros, películas y música. Los datos se guardan en `inventario.json`, junto al archivo Python.

## Requisitos

- Python 3.8 o posterior.
- No requiere dependencias externas.

## Uso

```bash
python3 pro.py
```

El menú permite agregar elementos, listar la colección, buscar por título, autor/artista o género y eliminar elementos. La valoración debe estar entre 0 y 10. Si el archivo de datos no existe, la colección inicia vacía.

## Pruebas

```bash
python3 -m unittest -v
```
