# Práctica Final DevOps – CI/CD con GitHub Actions

Aplicación web **"Hola Mundo"** escrita en **Python (Flask)**, con prueba unitaria, `Dockerfile` y un
pipeline de **GitHub Actions** que se ejecuta automáticamente en cada `push` a la rama `main`.

## Enlaces

| Recurso | Enlace |
|---|---|
| Aplicación en producción (Render) | https://hola-mundo-devops-b7hd.onrender.com |
| Imagen en Docker Hub | https://hub.docker.com/r/chocomintol/hola-mundo-devops |
| Ejecuciones del pipeline | https://github.com/lichiwu727/practica-devops/actions |

## Estructura del proyecto

```
.
├── app.py                        # Aplicación web (rutas / y /health)
├── requirements.txt              # Dependencias (Flask, gunicorn, pytest)
├── tests/
│   └── test_app.py               # Pruebas unitarias
├── Dockerfile                    # Imagen Docker de la aplicación
└── .github/workflows/ci-cd.yml   # Pipeline de CI/CD
```

## Pipeline CI/CD

Al hacer `push` a `main`, GitHub Actions ejecuta tres trabajos en orden:

1. **test** – Instala las dependencias (`pip install -r requirements.txt`) y ejecuta las pruebas unitarias con `pytest`.
2. **docker** – Construye la imagen Docker y la sube a Docker Hub con las etiquetas `latest` y el SHA del commit.
3. **deploy** – Llama al *Deploy Hook* de Render, que descarga la nueva imagen y publica la aplicación en producción.

Si las pruebas fallan, la imagen no se sube ni se despliega.

### Secrets utilizados

| Secret | Descripción |
|---|---|
| `DOCKERHUB_USERNAME` | Usuario de Docker Hub |
| `DOCKERHUB_TOKEN` | Token de acceso de Docker Hub (Read & Write) |
| `RENDER_DEPLOY_HOOK_URL` | URL del Deploy Hook del servicio en Render |

## Ejecutar localmente

```bash
pip install -r requirements.txt
pytest -v          # ejecutar pruebas
python app.py      # abrir http://localhost:5000
```

Con Docker:

```bash
docker build -t hola-mundo-devops .
docker run -p 5000:5000 hola-mundo-devops
```

## Tecnologías

Python 3.12 · Flask · pytest · Docker · GitHub Actions · Docker Hub · Render
