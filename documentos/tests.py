import tempfile

from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Documento

CARPETA = tempfile.TemporaryDirectory()


@override_settings(MEDIA_ROOT=CARPETA.name)
class DescargaTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.ana = get_user_model().objects.create_user("ana")
        cls.documento = Documento.objects.create(
            propietario=cls.ana,
            titulo="Contrato de Ana",
            archivo=ContentFile(b"contenido", name="contrato.txt"),
        )
        cls.url = reverse("descargar", args=[cls.documento.pk])

    def test_sin_sesion_pide_entrar(self):
        respuesta = self.client.get(self.url)
        self.assertRedirects(respuesta, f"{reverse('login')}?next={self.url}")

    def test_propietario_descarga_su_documento(self):
        self.client.force_login(self.ana)
        respuesta = self.client.get(self.url)
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(b"".join(respuesta.streaming_content), b"contenido")
