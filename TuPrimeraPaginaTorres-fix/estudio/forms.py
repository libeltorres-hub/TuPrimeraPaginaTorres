from django import forms


class AbogadoForm(forms.Form):
    nombre = forms.CharField()
    apellido = forms.CharField()
    especialidad = forms.CharField()


class ClienteForm(forms.Form):
    nombre = forms.CharField()
    apellido = forms.CharField()
    dni = forms.IntegerField()
    email = forms.EmailField()


class JuicioForm(forms.Form):
    expediente = forms.CharField(max_length=20)
    fuero = forms.CharField(max_length=40)