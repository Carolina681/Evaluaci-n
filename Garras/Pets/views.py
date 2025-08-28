from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import logout as django_logout
from .models import Usuario, Tipo, Persona
from .forms import TipoForm, PersonaForm, UsuarioForm


# ~~~~~~~~~~~~~~~~ Inicio y cierro de sesión ~~~~~~~~~~~~~~~~
def login(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            Usuario.objects.get(usuario=username, password=password)
            return redirect('inicio')
        except Usuario.DoesNotExist:
            error = 'Datos incorrectos'
    return render(request, 'ingreso.html', {'error': error})


def logout(request):
    request.session.flush()
    return redirect('home')


# ~~~~~~~~~~~~~~~~ Cargos ~~~~~~~~~~~~~~~~
def lista_cargos(request):
    tipos = Tipo.objects.all()
    return render(request, "cargos.html", {"tipos": tipos})


def agregar_cargo(request):
    if request.method == "POST":
        form = TipoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("cargos")
    else:
        form = TipoForm()
    return render(request, "cargo_form.html", {"form": form, "accion": "Agregar"})


def editar_cargo(request, pk):
    cargo = get_object_or_404(Tipo, pk=pk)
    if request.method == "POST":
        form = TipoForm(request.POST, instance=cargo)
        if form.is_valid():
            form.save()
            messages.success(request, "Cargo modificado correctamente")
            return redirect("cargos")
    else:
        form = TipoForm(instance=cargo)
    return render(request, "cargo_form.html", {"form": form, "accion": "Editar"})




# ~~~~~~~~~~~~~~~~ Personas ~~~~~~~~~~~~~~~~
def listar_personas(request):
    personas = Persona.objects.all()
    return render(request, "personas.html", {"personas": personas})


def crear_persona(request):
    if request.method == "POST":
        form = PersonaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("personas")
    else:
        form = PersonaForm()
    return render(request, "persona_form.html", {"form": form, "action": "Crear"})


def editar_persona(request, id_persona):
    persona = get_object_or_404(Persona, id_persona=id_persona)
    if request.method == "POST":
        form = PersonaForm(request.POST, instance=persona)
        if form.is_valid():
            form.save()
            return redirect("personas")
    else:
        form = PersonaForm(instance=persona)
    return render(request, "persona_form.html", {"form": form, "action": "Editar"})


# ~~~~~~~~~~~~~~~~ Usuarios ~~~~~~~~~~~~~~~~
def listar_usuarios(request):
    usuarios = Usuario.objects.all()
    return render(request, "usuarios.html", {"usuarios": usuarios})


def crear_usuario(request):
    if request.method == "POST":
        form = UsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("usuarios")
    else:
        form = UsuarioForm()
    return render(request, "usuario_form.html", {"form": form, "action": "Crear"})


def editar_usuario(request, id_persona, id_tipo):
    usuario = get_object_or_404(Usuario, id_persona=id_persona, id_tipo=id_tipo)
    if request.method == "POST":
        form = UsuarioForm(request.POST, instance=usuario)
        if form.is_valid():
            form.save()
            return redirect("usuarios")
    else:
        form = UsuarioForm(instance=usuario)
    return render(request, "usuario_form.html", {"form": form, "action": "Editar"})


def eliminar_usuario(request, id_persona, id_tipo):
    usuario = get_object_or_404(Usuario, id_persona=id_persona, id_tipo=id_tipo)
    if request.method == "POST":
        usuario.delete()
        return redirect("usuarios")
    return render(request, "usuario_confirm_delete.html", {"usuario": usuario})

# ~~~~~~~~~~~~~~~~ Home ~~~~~~~~~~~~~~~~
def home(request):
    return render(request, 'home.html')

























# ~~~~~~~~~~~~~~~~ Pendientes por añadir ~~~~~~~~~~~~~~~~


def eliminar_cargo(request, pk):
    cargo = get_object_or_404(Tipo, pk=pk)
    if request.method == "POST":
        cargo.delete()
        return redirect("cargos")
    return render(request, "cargo_eliminar.html", {"cargo": cargo})




def eliminar_persona(request, id_persona):
    persona = get_object_or_404(Persona, id_persona=id_persona)
    if request.method == "POST":
        persona.delete()
        return redirect("personas")
    return render(request, "persona_eliminar.html", {"persona": persona})
