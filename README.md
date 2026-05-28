# PROYECTO5

Proyecto de practica para conectar Python, Supabase, PostgreSQL, VS Code y GitHub.

## Estado inicial

- Repositorio de GitHub: `PROYECTO5`
- Proyecto Supabase: `PROYECTO5`
- URL Supabase: `https://gxuaxzwqjlcswdkaunng.supabase.co`

## Importante

El archivo `.env` contiene credenciales privadas y no debe subirse a GitHub.
Este repositorio incluye `.env.example` como plantilla segura.

## Preparacion local

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Despues, copia `.env.example` a `.env` y reemplaza los valores pendientes con los datos reales de Supabase.

## Archivos principales

- `01_conexion.py`: prueba la conexion con Supabase.
- `02_descargar_db.py`: descarga tablas a archivos CSV.
- `03_subir_db.py`: sube datos desde CSV a PostgreSQL.
- `04_ver_tablas.py`: lista tablas y muestra datos.
- `05_modificar.py`: operaciones CRUD con Supabase.

## Conexion Supabase + GitHub

En Supabase:

1. Entra al proyecto `PROYECTO5`.
2. Ve a `Project Settings`.
3. Abre `Integrations`.
4. En `GitHub Integration`, elige `Authorize GitHub`.
5. Autoriza Supabase en GitHub.
6. Selecciona el repositorio `PROYECTO5`.
7. En `Working directory`, escribe `.`
8. Activa la integracion.

La carpeta `supabase/migrations/` contiene los cambios de base de datos que se pueden versionar en GitHub.
