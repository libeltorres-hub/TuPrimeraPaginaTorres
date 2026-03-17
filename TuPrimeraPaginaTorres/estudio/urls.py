from django.urls import path
from .views import (
    inicio,
    abogado_formulario,
    cliente_formulario,
    juicio_formulario,
    buscar_abogado,
    resultados_busqueda,
)

urlpatterns = [
    path("", inicio),
    path("abogado-form/", abogado_formulario),
    path("cliente-form/", cliente_formulario),
    path("juicio-form/", juicio_formulario),
    path("buscar-abogado/", buscar_abogado),
    path("resultados/", resultados_busqueda),
]