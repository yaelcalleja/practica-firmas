from django.contrib.auth import views as auth_views
from django.urls import path

from documentos import views

urlpatterns = [
    path("", views.lista, name="lista"),
    path("documentos/<int:doc_id>/descargar/", views.descargar, name="descargar"),
    path("entrar/", auth_views.LoginView.as_view(), name="login"),
    path("salir/", auth_views.LogoutView.as_view(), name="logout"),
]
