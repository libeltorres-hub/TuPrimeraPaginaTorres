# TuPrimeraPaginaTorres

Proyecto realizado para el tercer trabajo práctico de Django.

## Descripción

Este proyecto consiste en una aplicación web desarrollada con Django utilizando el patrón MVT (Model View Template).

La página representa un estudio jurídico donde se pueden registrar abogados, clientes y juicios, además de realizar búsquedas en la base de datos.

## Funcionalidades

- Inicio: `http://127.0.0.1:8000/`
- Formulario de abogados: `http://127.0.0.1:8000/abogado-form/`
- Formulario de clientes: `http://127.0.0.1:8000/cliente-form/`
- Formulario de juicios: `http://127.0.0.1:8000/juicio-form/`
- Búsqueda de abogados: `http://127.0.0.1:8000/buscar-abogado/`

## Orden sugerido para probar

1. Inicio (`/`)
2. Formularios de alta:
   - Abogado (`/abogado-form/`)
   - Cliente (`/cliente-form/`)
   - Juicio (`/juicio-form/`)
3. Búsqueda de abogados (`/buscar-abogado/`)

## Cómo iniciar el proyecto

1. Crear y activar el entorno virtual (opcional pero recomendado):

   ```bash
   python -m venv venv
   # En Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   ```

2. Instalar las dependencias (si existe `requirements.txt`):

   ```bash
   pip install -r requirements.txt
   ```

3. Aplicar migraciones:

   ```bash
   python manage.py migrate
   ```

4. Ejecutar el servidor de desarrollo:

   ```bash
   python manage.py runserver
   ```

5. Abrir el navegador en `http://127.0.0.1:8000/`.

## Modelos

- Abogado  
- Cliente  
- Juicio  

## Tecnologías utilizadas

- Python  
- Django  
- HTML  

## Autor

Fatima Libel Torres
