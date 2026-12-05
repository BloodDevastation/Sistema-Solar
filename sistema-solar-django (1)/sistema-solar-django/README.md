# 🪐 Sistema Solar Django

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.x-092E20?logo=django&logoColor=white)
![Licença](https://img.shields.io/badge/licença-MIT-green)
![Nível](https://img.shields.io/badge/nível-iniciante-ffd54a)

> Um site sobre o **Sistema Solar** feito com **Django** para aprender programação web explorando o espaço.
> Projeto desenvolvido por **Davy Silva Vicente**

## ✨ O que o site faz

- 🪐 **Lista os planetas** do Sistema Solar em cartões coloridos
- 🔎 **Abre a página de cada planeta** com tipo, distância do Sol, luas e curiosidade
- 🚀 **Explora o planeta**: cada exploração é contada e guardada no banco de dados
- ⚖️ **Calculadora de peso** em JavaScript: mostra quanto você pesaria em cada planeta
- ➕ **Cadastra planetas novos**, com um formulário que confere as respostas
- 🎟️ **Conta quantas vezes** você visitou o sistema solar (usando a sessão)

---

## 🧱 Bases tecnológicas praticadas

| Base | Onde aparece no projeto |
|---|---|
| **Renderização de HTML** | `render()` transforma templates em páginas |
| **Templates e estilização** | `base.html`, `home.html` e `style.css` (tema espacial) |
| **Componentes** | `_card.html` e `_menu.html`, usados com `{% include %}` |
| **Estados** | Banco de dados (planetas e explorações), sessão (visitas) e variáveis de JavaScript (massa e peso da calculadora) |
| **Roteamento e navegação** | `urls.py`, rotas com parâmetro, `{% url %}`, menu e links |
| **Eventos** | Botão de curiosidade e calculadora de peso (JavaScript), e botão de explorar (POST) |
| **Formulários e validação** | `PlanetaForm` com regras `clean_nome`, `clean_distancia` e `clean_gravidade` |

### 📋 Itens do tema (conforme a planilha)

| Item | Neste projeto |
|---|---|
| Item (model) | `Planeta` |
| Lista de escolha (choices) | Tipo: rochoso, gasoso ou planeta anão |
| Ação no servidor (POST) | **Explorar o planeta** (`explorar`) |
| Evento no navegador (JS) | **Calculadora do seu peso em cada planeta** |
| Validação | **Distância maior que 0** (`clean_distancia`) |

---

## 🛠️ Tecnologias

- [Python](https://www.python.org/) 3.10 ou superior
- [Django](https://www.djangoproject.com/)
- HTML, CSS e JavaScript puros (sem frameworks de front-end)
- SQLite (já vem com o Django)

---

## 🚀 Como rodar o projeto

```bash
# 1. Clone o repositório
git clone https://github.com/SEU-USUARIO/sistema-solar-django.git
cd sistema-solar-django

# 2. Crie e ative o ambiente virtual
python -m venv venv

# Windows:
venv\Scripts\activate
# Linux ou Mac:
source venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Crie o banco de dados
python manage.py migrate

# 5. Carregue os planetas iniciais (Mercúrio a Plutão)
python manage.py loaddata planetas

# 6. (Opcional) Crie um usuário para entrar no painel /admin
python manage.py createsuperuser

# 7. Ligue o sistema solar!
python manage.py runserver
```

Abra **http://127.0.0.1:8000** no navegador. 🎉

> Se você pulou o passo 5, a página inicial fica vazia. Cadastre planetas em **/novo/** ou pelo painel **/admin/**.

---

## 🗺️ Rotas do site

| Endereço | O que mostra | Apelido (`name`) |
|---|---|---|
| `/` | Lista de planetas | `home` |
| `/planeta/<id>/` | Detalhes de um planeta e calculadora de peso | `detalhe` |
| `/planeta/<id>/explorar/` | Explora o planeta (somente POST) | `explorar` |
| `/novo/` | Formulário de cadastro | `cadastrar` |
| `/admin/` | Painel de administração | — |

---

## ✅ Regras de validação do formulário

| Campo | Regra | Mensagem |
|---|---|---|
| Nome | Mínimo de 2 letras | O nome precisa ter pelo menos 2 letras. |
| Nome | Não pode repetir | Já existe um planeta com esse nome! |
| Distância | Maior que 0 | A distância precisa ser maior que 0. |
| Gravidade | Maior que 0 e até 100 m/s² | A gravidade precisa ser maior que 0. |

---

## 📁 Estrutura do projeto

```
sistema-solar-django/
├── manage.py
├── requirements.txt
├── sistema_solar/           # configurações do projeto
│   ├── settings.py
│   └── urls.py
└── planetas/                # app principal
    ├── models.py            # model Planeta
    ├── views.py             # home, detalhe, explorar, cadastrar
    ├── urls.py              # rotas do app
    ├── forms.py             # PlanetaForm e validações
    ├── admin.py
    ├── fixtures/
    │   └── planetas.json    # dados iniciais dos planetas
    ├── templates/planetas/
    │   ├── base.html
    │   ├── home.html
    │   ├── detalhe.html
    │   ├── cadastrar.html
    │   ├── _card.html       # componente: cartão do planeta
    │   └── _menu.html       # componente: menu
    └── static/planetas/
        ├── style.css
        └── app.js
```

---

## 📖 Como usar este repositório para estudar

O projeto foi pensado para ser **montado aos poucos**. Se quiser acompanhar cada etapa, uma boa ideia é criar uma *branch* ou *tag* por capítulo da apostila:

| Capítulo | Tema | Sugestão de tag |
|---|---|---|
| 1 | Renderização de HTML | `cap-01-html` |
| 2 | Templates e estilização | `cap-02-templates` |
| 3 | Componentes | `cap-03-componentes` |
| 4 | Estados | `cap-04-estados` |
| 5 | Roteamento e navegação | `cap-05-rotas` |
| 6 | Eventos | `cap-06-eventos` |
| 7 | Formulários e validação | `cap-07-formularios` |

```bash
git checkout cap-04-estados
```

---

## 🚀 Desafios para continuar

- [ ] **Ranking:** mostrar os planetas do mais explorado ao menos explorado (`order_by('-exploracoes')`)
- [ ] **Ordem do Sol:** ordenar os planetas por distância
- [ ] **Busca:** filtrar planetas por nome com `nome__icontains`
- [ ] **Filtro por tipo:** links no menu para rochosos, gasosos e anões
- [ ] **Apagar planeta:** rota com POST usando `planeta.delete()`
- [ ] **Novo componente:** um `_botao.html` reutilizável

---

## 🤝 Como contribuir

1. Faça um *fork* do projeto
2. Crie uma branch: `git checkout -b minha-melhoria`
3. Faça o commit: `git commit -m "Adiciona minha melhoria"`
4. Envie para o GitHub: `git push origin minha-melhoria`
5. Abra um *Pull Request*

---


Feito por **Davy Silva Vicente** com o Django.
