# Práctica Final DevOps – CI/CD con GitHub Actions

Aplicación web "Hola Mundo" en **Python (Flask)** con prueba unitaria, Dockerfile y pipeline de
GitHub Actions que, en cada `push` a `main`:

1. Instala dependencias
2. Ejecuta las pruebas unitarias (`pytest`)
3. Construye y sube la imagen a **Docker Hub**
4. Publica la aplicación en producción en **Render**

## Estructura

```
.
├── app.py                      # Aplicación web (rutas / y /health)
├── tests/test_app.py           # Pruebas unitarias
├── requirements.txt            # Dependencias
├── Dockerfile                  # Imagen Docker (gunicorn)
└── .github/workflows/ci-cd.yml # Pipeline CI/CD
```

## Ejecutar localmente

```bash
pip install -r requirements.txt
pytest -v            # pruebas
python app.py        # http://localhost:5000
```

Con Docker:

```bash
docker build -t hola-mundo-devops .
docker run -p 5000:5000 hola-mundo-devops
```

## Configuración (una sola vez)

### 1. Crear el repositorio en GitHub
```bash
git init
git add .
git commit -m "Práctica final DevOps CI/CD"
git branch -M main
git remote add origin https://github.com/<tu-usuario>/practica-devops.git
git push -u origin main
```
(El primer push fallará en el job de Docker hasta configurar los secrets; es normal.)

### 2. Docker Hub
1. Crear cuenta en https://hub.docker.com
2. *Account Settings → Personal access tokens → Generate new token* (permiso Read & Write).
3. Haz un primer push manual o deja que el pipeline cree el repo `hola-mundo-devops`.

### 3. Render
1. En https://render.com: *New → Web Service → Existing Image*.
2. Image URL: `docker.io/<tu-usuario-dockerhub>/hola-mundo-devops:latest`
   (la imagen debe existir: corre el pipeline una vez o súbela con `docker push`).
3. Plan *Free*. Render asigna la variable `PORT` automáticamente.
4. En *Settings → Deploy Hook* copia la URL.

### 4. Secrets en GitHub
*Repositorio → Settings → Secrets and variables → Actions → New repository secret*:

| Secret                   | Valor                                   |
|--------------------------|-----------------------------------------|
| `DOCKERHUB_USERNAME`     | Tu usuario de Docker Hub                |
| `DOCKERHUB_TOKEN`        | El access token de Docker Hub           |
| `RENDER_DEPLOY_HOOK_URL` | La URL del Deploy Hook de Render        |

### 5. Probar el pipeline
Haz cualquier cambio (por ejemplo el mensaje en `app.py`), luego:
```bash
git commit -am "Probar CI/CD" && git push
```
En la pestaña **Actions** verás los tres jobs: `test → docker → deploy`.
Al terminar, la nueva versión estará en `https://<tu-servicio>.onrender.com`.
