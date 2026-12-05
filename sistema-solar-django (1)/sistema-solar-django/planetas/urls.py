from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('planeta/<int:planeta_id>/', views.detalhe, name='detalhe'),
    path('planeta/<int:planeta_id>/explorar/', views.explorar, name='explorar'),
    path('novo/', views.cadastrar, name='cadastrar'),
]
