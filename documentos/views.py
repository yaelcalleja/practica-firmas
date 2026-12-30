from django.contrib.auth.decorators import login_required
from django.http import FileResponse
from django.shortcuts import render

from .models import Documento


@login_required
def lista(request):
    documentos = Documento.objects.filter(propietario=request.user)
    return render(request, "lista.html", {"documentos": documentos})


@login_required
def descargar(request, doc_id):
    doc = Documento.objects.get(pk=doc_id)
    doc.descargas = doc.descargas + 1
    doc.save()
    return FileResponse(doc.archivo.open("rb"))
