from django.db import models

class Producto(models.Model):
    # nombre: Cadena de caracteres única.
    nombre = models.CharField(max_length=100, unique=True)
    
    # descripcion: Texto largo.
    descripcion = models.TextField()
    
    # precio: Número decimal con dos decimales.
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    
    # stock: Número entero.
    stock = models.IntegerField()
    
    # fecha_creacion: Fecha automática al guardar.
    fecha_creacion = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.nombre