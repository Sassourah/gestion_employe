from django.contrib import admin
from .models import Employe, Departement

@admin.register(Departement)
class DepartementAdmin(admin.ModelAdmin):
    list_display = ['nom', 'description']
    search_fields = ['nom']

@admin.register(Employe)
class EmployeAdmin(admin.ModelAdmin):
    list_display = ['matricule', 'nom_complet', 'departement', 'poste', 'statut', 'date_embauche']
    list_filter = ['statut', 'departement', 'genre']
    search_fields = ['matricule', 'prenom', 'nom', 'email']
    date_hierarchy = 'date_embauche'
    
    fieldsets = (
        ('Informations personnelles', {
            'fields': ('matricule', 'prenom', 'nom', 'genre', 'date_naissance', 'email', 'telephone', 'adresse')
        }),
        ('Informations professionnelles', {
            'fields': ('departement', 'poste', 'date_embauche', 'salaire', 'statut')
        }),
    )
