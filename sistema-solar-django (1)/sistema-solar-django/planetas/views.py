from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST

from .forms import PlanetaForm
from .models import Planeta


def home(request):
    visitas = request.session.get('visitas', 0) + 1
    request.session['visitas'] = visitas

    planetas = Planeta.objects.all()
    return render(request, 'planetas/home.html', {
        'planetas': planetas,
        'visitas': visitas,
    })


def detalhe(request, planeta_id):
    planeta = get_object_or_404(Planeta, id=planeta_id)
    # A calculadora de peso mostra o resultado em todos os planetas
    todos = Planeta.objects.all()
    return render(request, 'planetas/detalhe.html', {
        'planeta': planeta,
        'todos': todos,
    })


@require_POST
def explorar(request, planeta_id):
    planeta = get_object_or_404(Planeta, id=planeta_id)
    planeta.exploracoes += 1
    planeta.save()
    return redirect('detalhe', planeta_id=planeta.id)


def cadastrar(request):
    if request.method == 'POST':
        form = PlanetaForm(request.POST)
        if form.is_valid():
            planeta = form.save()
            return redirect('detalhe', planeta_id=planeta.id)
    else:
        form = PlanetaForm()
    return render(request, 'planetas/cadastrar.html', {'form': form})
