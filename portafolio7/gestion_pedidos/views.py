from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Producto

class ProductoListView(ListView):
    model = Producto
    template_name = 'gestion_pedidos/producto_list.html'

    # Requerimiento 5: Consulta de filtrado de datos
    def get_queryset(self):
        # Recupera el parámetro 'q' de la URL
        query = self.request.GET.get('q')
        if query:
            # Filtra los productos cuyo nombre contiene la consulta (insensible a mayúsculas)
            return Producto.objects.filter(nombre__icontains=query)
        return Producto.objects.all()

class ProductoCreateView(CreateView):
    model = Producto
    fields = ['nombre', 'precio']
    template_name = 'gestion_pedidos/producto_form.html'
    success_url = reverse_lazy('lista_productos')

class ProductoUpdateView(UpdateView):
    model = Producto
    fields = ['nombre', 'precio']
    template_name = 'gestion_pedidos/producto_form.html'
    success_url = reverse_lazy('lista_productos')

class ProductoDeleteView(DeleteView):
    model = Producto
    template_name = 'gestion_pedidos/producto_confirm_delete.html'
    success_url = reverse_lazy('lista_productos')