from django.contrib import admin
from .models import Proveedor, Cliente, Direccion, Pedido, Producto, DetallePedido

# Esto demuestra el uso de la app preinstalada 'django.contrib.admin'
admin.site.register(Proveedor)
admin.site.register(Cliente)
admin.site.register(Direccion)
admin.site.register(Pedido)
admin.site.register(Producto)
admin.site.register(DetallePedido)