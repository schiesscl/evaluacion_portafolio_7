# Portafolio Módulo 7: Aplicación de Gestión de Pedidos con Django

Este proyecto es una aplicación web desarrollada con Django que demuestra la integración con bases de datos, el uso del ORM de Django para modelar entidades y sus relaciones, la implementación de operaciones CRUD y el uso de componentes clave del framework.

## Cómo Ejecutar el Proyecto

Sigue estos pasos para configurar y ejecutar el proyecto en un entorno local.

### 1. Prerrequisitos

- Python 3.12.2
- PostgreSQL
- Git

### 2. Configuración del Entorno

1. **Clonar el repositorio:**

    ```sh
    git clone <URL-del-repositorio>
    cd <nombre-del-directorio>
    ```

2. **Crear y activar un entorno virtual:**

    ```sh
    python -m venv venv
    # En Windows
    .\venv\Scripts\activate
    # En macOS/Linux
    source venv/bin/activate
    ```

3. **Instalar dependencias:**
    Crea un archivo `requirements.txt` con el siguiente contenido:

    ```txt
    Django
    psycopg2-binary
    ```

    Luego, instálalo:

    ```sh
    pip install -r requirements.txt
    ```

### 3. Configuración de la Base de Datos

1. **Crear la base de datos en PostgreSQL:**
    Abre `psql` o tu cliente de PostgreSQL preferido y ejecuta:

    ```sql
    CREATE DATABASE requerimiento1;
    ```

2. **Verificar la configuración:**
    Asegúrate de que los datos en `portafolio7/portafolio7/settings.py` coincidan con tu configuración de PostgreSQL (usuario, contraseña, host, puerto).

### 4. Ejecución del Proyecto

1. **Aplicar las migraciones:**
    Este comando creará las tablas en tu base de datos a partir de los modelos definidos.

    ```sh
    python portafolio7/manage.py migrate
    ```

2. **Crear un superusuario:**
    Esto te permitirá acceder al panel de administración de Django.

    ```sh
    python portafolio7/manage.py createsuperuser
    ```

3. **Ejecutar el servidor de desarrollo:**

    ```sh
    python portafolio7/manage.py runserver
    ```

4. **Acceder a la aplicación:**
    - **CRUD de Productos:** [http://127.0.0.1:8000/productos/](http://127.0.0.1:8000/productos/)
    - **Panel de Administración:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## Documentación de Requerimientos

A continuación se detalla cómo el proyecto cumple con cada uno de los requerimientos solicitados.

### 1. Integración de Django con Bases de Datos

Django se integra con PostgreSQL a través de la configuración en `portafolio7/portafolio7/settings.py`. El ORM de Django traduce las clases del modelo a tablas de la base de datos, abstrayendo las consultas SQL.

```python
// filepath: portafolio7/portafolio7/settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'requerimiento1',
        'USER': 'postgres',
        'PASSWORD': 'root',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### 2. Implementación de Entidades no Relacionadas

El modelo `Proveedor` en `gestion_pedidos/models.py` es una entidad no relacionada. Representa una tabla independiente en la base de datos para almacenar información de proveedores, sin claves foráneas a otros modelos del proyecto.

```python
// filepath: portafolio7/gestion_pedidos/models.py
class Proveedor(models.Model):
    nombre = models.CharField(max_length=150)
    telefono = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
```

### 3. Implementación de Entidades con Relaciones

El proyecto modela relaciones complejas entre entidades en `gestion_pedidos/models.py`:

- **Uno a Uno (`OneToOneField`)**: `Direccion` y `Cliente`. Cada cliente tiene una única dirección.
- **Uno a Muchos (`ForeignKey`)**: `Pedido` y `Cliente`. Un cliente puede tener muchos pedidos.
- **Muchos a Muchos (`ManyToManyField`)**: `Pedido` y `Producto` a través del modelo intermedio `DetallePedido`, lo que permite que un pedido contenga múltiples productos y un producto pueda estar en múltiples pedidos, almacenando además la cantidad de cada uno.

```python
// filepath: portafolio7/gestion_pedidos/models.py
# Relación Uno a Uno
class Direccion(models.Model):
    cliente = models.OneToOneField(Cliente, on_delete=models.CASCADE, primary_key=True)
    # ...

# Relación Uno a Muchos
class Pedido(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='pedidos')
    # Relación Muchos a Muchos a través de un modelo intermedio
    productos = models.ManyToManyField(Producto, through='DetallePedido')

# Modelo intermedio
class DetallePedido(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField()
```

### 4. Uso de Migraciones

Las migraciones se utilizan para propagar los cambios de los modelos al esquema de la base de datos.

1. `python manage.py makemigrations`: Genera los archivos de migración (ej. `0001_initial.py`) que describen los cambios en los modelos.
2. `python manage.py migrate`: Aplica esas migraciones a la base de datos, creando o alterando las tablas.

El archivo `gestion_pedidos/migrations/0001_initial.py` es la primera migración que crea todas las tablas para la aplicación `gestion_pedidos`.

### 5. Consultas de Filtrado de Datos

Se implementa una consulta de filtrado en la vista `ProductoListView` (`gestion_pedidos/views.py`). Utiliza el método `filter()` del ORM para buscar productos por nombre. El lookup `__icontains` realiza una búsqueda insensible a mayúsculas y minúsculas.

```python
// filepath: portafolio7/gestion_pedidos/views.py
class ProductoListView(ListView):
    # ...
    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            # Filtra los productos cuyo nombre contiene la consulta
            return Producto.objects.filter(nombre__icontains=query)
        return Producto.objects.all()
```

### 6. Implementación de Operaciones CRUD

La aplicación implementa un CRUD completo para la entidad `Producto` utilizando vistas basadas en clases genéricas de Django.

- **Create**: `ProductoCreateView`
- **Read**: `ProductoListView`
- **Update**: `ProductoUpdateView`
- **Delete**: `ProductoDeleteView`

Las URLs para estas vistas están definidas en `gestion_pedidos/urls.py`, permitiendo crear, listar, editar y eliminar productos a través de la interfaz web.

### 7. Reconocimiento de Aplicaciones Preinstaladas

Se utiliza la aplicación `django.contrib.admin`. Al registrar los modelos en `gestion_pedidos/admin.py`, Django genera automáticamente una interfaz de administración completa, permitiendo gestionar todos los datos del proyecto (Proveedores, Clientes, Productos, etc.) sin necesidad de codificar vistas adicionales.

```python
// filepath: portafolio7/gestion_pedidos/admin.py
from django.contrib import admin
from .models import Proveedor, Cliente, Direccion, Pedido, Producto, DetallePedido

admin.site.register(Proveedor)
admin.site.register(Cliente)
admin.site.register(Direccion)
admin.site.register(Pedido)
admin.site.register(Producto)
admin.site.register(DetallePedido)
```

---

## Historial de Commits

El repositorio incluye al menos tres commits que documentan el progreso del desarrollo, como la creación inicial del proyecto, la definición de modelos y la implementación de las vistas CRUD.
