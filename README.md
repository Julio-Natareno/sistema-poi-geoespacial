# 📍 Sistema de Registro de Puntos de Interés (Geo-POI)

Este proyecto es una solución robusta y contenerizada para la gestión de Puntos de Interés (POI) con capacidades geoespaciales avanzadas. Utiliza una arquitectura de microservicios para permitir el registro, consulta y filtrado de ubicaciones por proximidad.

## 🏗️ Arquitectura del Sistema
El sistema está orquestado con **Docker Compose** y se divide en tres capas:
1.  **Proxy Reverso (Nginx):** Centraliza el tráfico en el puerto 80 y lo redirige internamente.
2.  **API Backend (FastAPI):** Gestiona la lógica de negocio y las consultas espaciales en Python.
3.  **Base de Datos (PostgreSQL + PostGIS):** Almacena la información geográfica con soporte nativo para tipos `GEOMETRY`.

## 🛠️ Requisitos Previos
* Docker instalado.
* Docker Compose v2.0 o superior.

## 🚀 Instrucciones de Despliegue

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/Julio-Natareno/sistema-poi-geoespacial.git](https://github.com/Julio-Natareno/sistema-poi-geoespacial.git)
    cd sistema-poi-geoespacial
    ```

2.  **Configurar variables de entorno:**
    Crea un archivo `.env` basado en el `.env.example` proporcionado.

3.  **Levantar los contenedores:**
    ```bash
    docker compose up --build -d
    ```

4.  **Acceder a la documentación:**
    Una vez levantado, ingresa a la interfaz interactiva de Swagger en:
    [http://localhost/docs](http://localhost/docs)

## 📊 Funcionalidades Clave
* **Persistencia de Datos:** Uso de volúmenes Docker para mantener la base de datos intacta tras reinicios.
* **Consultas Espaciales:** Filtrado por radio de búsqueda utilizando la función `ST_DWithin` de PostGIS.
* **Carga Inicial (Seeding):** El sistema incluye 5 puntos de interés precargados en París para pruebas inmediatas.

## 📝 Autor
* **Julio Natareno** - *Ingeniería en Sistemas de Información*
