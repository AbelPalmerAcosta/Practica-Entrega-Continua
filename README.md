# Hola Mundo DevOps con Docker y Python

Aplicación web sencilla desarrollada con **Python (Flask)** y empaquetada en un contenedor **Docker** para demostrar el flujo básico de desarrollo, contenerización y publicación de imágenes en **Docker Hub**.

## Estructura del proyecto

```text
devops-hola-mundo/
├── app.py              # Aplicación web en Flask con interfaz HTML/CSS
├── requirements.txt    # Dependencias de Python
├── Dockerfile          # Instrucciones para construir la imagen Docker
└── README.md           # Documentación del proyecto
```

## Requisitos previos

- Docker y Docker Desktop (o motor Docker en WSL / Linux) instalados y en ejecución.
- Cuenta en [Docker Hub](https://hub.docker.com/) (si vas a publicar la imagen).

## Uso local con Docker

### 1. Construir la imagen

Reemplaza `<tu-usuario>` por tu nombre de usuario en Docker Hub.

```bash
docker build -t <tu-usuario>/hola-mundo-devops:1.0 .
```

### 2. Ejecutar el contenedor

```bash
docker run -d -p 5000:5000 --name app-hola-mundo <tu-usuario>/hola-mundo-devops:1.0
```

### 3. Abrir la aplicación en el navegador

Visita la siguiente dirección:

[http://localhost:5000](http://localhost:5000)

### 4. Detener y eliminar el contenedor

```bash
docker rm -f app-hola-mundo
```

## Subir la imagen a Docker Hub

### 1. Iniciar sesión

```bash
docker login
```

### 2. Publicar la imagen

```bash
docker push <tu-usuario>/hola-mundo-devops:1.0
```

### URL en Docker Hub

Una vez publicada la imagen, estará disponible en:

```text
https://hub.docker.com/r/<tu-usuario>/hola-mundo-devops
```

Recuerda reemplazar `<tu-usuario>` por tu nombre de usuario real de Docker Hub.

## Objetivo del proyecto

Demostrar el proceso básico de desarrollo y despliegue de una aplicación web utilizando tecnologías de DevOps:

- Desarrollo de una aplicación web con Python y Flask.
- Gestión de dependencias mediante `requirements.txt`.
- Contenerización de la aplicación utilizando Docker.
- Ejecución de contenedores y exposición de puertos.
- Publicación y distribución de imágenes mediante Docker Hub.
