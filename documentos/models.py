from django.conf import settings
from django.db import models


class Documento(models.Model):
    propietario = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="documentos"
    )
    titulo = models.CharField(max_length=200)
    archivo = models.FileField(upload_to="documentos/")
    descargas = models.PositiveIntegerField(default=0)
    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.titulo
