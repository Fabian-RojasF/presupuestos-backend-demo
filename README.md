# Backend Demo – Plataforma de Presupuestos

Repositorio **demo** del backend de una plataforma para la gestión de presupuestos, desarrollado con **Django REST Framework**.

Este proyecto corresponde a una **versión de prueba**, no a la version en producción.

---

## Stack técnico

- Python
- Django
- Django REST Framework
- SQLite (solo para entorno demo)
- Simple JWT (autenticación)
- ReportLab (generación de archivos PDF)
- drf-yasg (documentación de la API)

---

## Funcionalidades

API REST que permite gestionar presupuestos y generar archivos PDF asociados a cada uno.

Incluye:

- Autenticación y autorización mediante **JWT** (`simple-jwt`)
- Separación de usuarios: cada usuario solo puede acceder a sus propios presupuestos
- Listado de presupuestos
- Generación de un archivo **PDF** para un presupuesto específico
- Uso de variables de entorno para configuración sensible

*Nota:* No se permite el registro de nuevos usuarios, el sistema está pensado para un uso personal.

---

## Cómo probar el proyecto en local

### 1. Clonar el repositorio

```bash
git clone https://github.com/Fabian-RojasF/presupuestos-backend-demo.git
cd presupuestos-backend-demo
```
### 2. Crear entorno virtual


```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Variables de entorno

El proyecto utiliza variables de entorno para su configuración.  
Se incluye un archivo **`.env.example`** con todas las variables necesarias.

Ejemplo de variables requeridas:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3
CORS_ALLOWED_ORIGINS=http://localhost:3000
EMPRESA=Empresa Demo
NOMBRE=Juan Lopez
TELEFONO=+56 9 11065725
```

### 5. Crear y ejecutar migraciones
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Crear super usuario
```bash
python manage.py creatersuperuser
```
### 7. Levantar servidor
```bash
python manage.py runserver
```
- La API estara lista en http://127.0.0.1:8000/.
- La documentacion de cada endpoint estara disponible en http://127.0.0.1:8000/swagger/.




