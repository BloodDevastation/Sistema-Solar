from django import forms
from .models import Planeta


class PlanetaForm(forms.ModelForm):
    class Meta:
        model = Planeta
        fields = ['nome', 'tipo', 'distancia', 'luas', 'gravidade', 'descricao']
        labels = {
            'nome': 'Nome do planeta',
            'tipo': 'Tipo',
            'distancia': 'Distância do Sol (milhões de km)',
            'luas': 'Quantas luas?',
            'gravidade': 'Gravidade (m/s²)',
            'descricao': 'Uma curiosidade',
        }

    def clean_nome(self):
        nome = self.cleaned_data['nome'].strip()
        if len(nome) < 2:
            raise forms.ValidationError('O nome precisa ter pelo menos 2 letras.')
        if Planeta.objects.filter(nome__iexact=nome).exists():
            raise forms.ValidationError('Já existe um planeta com esse nome!')
        return nome

    def clean_distancia(self):
        distancia = self.cleaned_data['distancia']
        if distancia <= 0:
            raise forms.ValidationError('A distância precisa ser maior que 0.')
        return distancia

    def clean_gravidade(self):
        gravidade = self.cleaned_data['gravidade']
        if gravidade <= 0:
            raise forms.ValidationError('A gravidade precisa ser maior que 0.')
        if gravidade > 100:
            raise forms.ValidationError('A gravidade máxima aceita é 100 m/s².')
        return gravidade
