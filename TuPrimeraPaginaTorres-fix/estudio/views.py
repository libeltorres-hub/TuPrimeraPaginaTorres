from django.shortcuts import render

from .forms import AbogadoForm, ClienteForm, JuicioForm
from .models import Abogado, Cliente, Juicio


def inicio(request):
    return render(request, "estudio/index.html")


def abogado_formulario(request):
    if request.method == "POST":
        mi_formulario = AbogadoForm(request.POST)
        if mi_formulario.is_valid():
            info = mi_formulario.cleaned_data
            abogado = Abogado(
                nombre=info["nombre"],
                apellido=info["apellido"],
                especialidad=info["especialidad"],
            )
            abogado.save()
            return render(request, "estudio/index.html")  # Vuelve al inicio tras guardar
    else:
        mi_formulario = AbogadoForm()

    return render(request, "estudio/abogado_formulario.html", {"form": mi_formulario})


def cliente_formulario(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)

        if form.is_valid():
            info = form.cleaned_data

            nuevo_cliente = Cliente(
                nombre=info["nombre"],
                apellido=info["apellido"],
                dni=info["dni"],
                email=info["email"],
            )

            nuevo_cliente.save()

            return render(request, "estudio/index.html")

    else:
        form = ClienteForm()

    return render(request, "estudio/cliente_formulario.html", {"form": form})


def juicio_formulario(request):
    if request.method == "POST":
        form = JuicioForm(request.POST)

        if form.is_valid():
            info = form.cleaned_data

            juicio = Juicio(
                expediente=info["expediente"],
                fuero=info["fuero"],
            )

            juicio.save()

            return render(request, "estudio/index.html")

    else:
        form = JuicioForm()

    return render(request, "estudio/juicio_formulario.html", {"form": form})


def buscar_abogado(request):
    return render(request, "estudio/buscar_abogado.html")


def resultados_busqueda(request):
    nombre = request.GET.get("nombre")

    if not nombre:
        return render(request, "estudio/buscar_abogado.html")

    abogados = Abogado.objects.filter(nombre__icontains=nombre)
    return render(request, "estudio/resultados_busqueda.html", {"abogados": abogados})