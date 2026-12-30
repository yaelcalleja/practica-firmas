from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand

from documentos.models import Documento


class Command(BaseCommand):
    help = "Crea los usuarios y documentos ficticios de la práctica."

    def handle(self, *args, **options):
        Usuario = get_user_model()
        for nombre in ("ana", "beto"):
            if Usuario.objects.filter(username=nombre).exists():
                continue
            usuario = Usuario.objects.create_user(username=nombre, password="practica-demo")
            Documento.objects.create(
                propietario=usuario,
                titulo=f"Contrato de {nombre}",
                archivo=ContentFile(
                    f"Documento ficticio de {nombre}\n".encode(), name=f"{nombre}.txt"
                ),
            )
        self.stdout.write("Datos de práctica listos.")
