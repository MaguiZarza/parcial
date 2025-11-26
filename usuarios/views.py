from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.core.mail import send_mail
from .forms import RegistroForm

def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            send_mail(
                'Bienvenido!',
                f'Hola {user.username}, gracias por registrarte.',
                'tuemail@gmail.com',  # reemplazá con tu email
                [user.email],
                fail_silently=False,
            )
            return redirect('dashboard')  # más adelante crearemos el dashboard
    else:
        form = RegistroForm()
    return render(request, 'usuarios/registro.html', {'form': form})


def home(request):
    return render(request, 'usuarios/home.html')
