from django.urls import path
from . import views

urlpatterns = [
    path('', views.employe_list, name='employe_list'),
    path('employe/<int:pk>/', views.employe_detail, name='employe_detail'),
    path('employe/creer/', views.employe_create, name='employe_create'),
    path('employe/<int:pk>/modifier/', views.employe_update, name='employe_update'),
    path('employe/<int:pk>/supprimer/', views.employe_delete, name='employe_delete'),
]