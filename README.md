# Práctica de documentos

App pequeña en Django: cada usuario entra y descarga sus documentos. Todos los datos son ficticios.

## Levantar la app en tu equipo

Necesitas Python 3.12 o superior.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py crear_demo
python manage.py runserver
```

Abre http://localhost:8000 y entra con `ana` o `beto`. La contraseña de ambos es `practica-demo`.

## Pruebas

```bash
python manage.py test
```

## Contenedor

```bash
docker build -t practica-firmas .
docker run --rm --name practica-firmas --env-file .env -p 8000:8000 practica-firmas
```

## Contenedor del ejercicio 4

```bash
docker compose up -d practica-rota
```
