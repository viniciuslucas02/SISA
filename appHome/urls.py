# Importe a função path do módulo django.urls para definir os padrões de URL
from django.urls import path

# Importe o módulo views do diretório atual
from . import views

urlpatterns = [
    # Define a view a ser chamada quando a URL é acessada
    path('', views.appHome, name='appHome'),
   
    path('estudantes/', views.estudantes, name='estudantes'),

    path('relatorios/', views.relatorios, name='relatorios'),

    path('cadastro/', views.cadastro, name='cadastro'),

    path('leitura_cartao/', views.leitura_cartao, name='leitura_cartao'),
]