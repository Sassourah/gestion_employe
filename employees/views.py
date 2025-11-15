from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q, Count
from .models import Employe, Departement
from .forms import EmployeForm, DepartementForm

# Liste des employés
def employe_list(request):
    employes = Employe.objects.all().select_related('departement')
    
    # Recherche
    query = request.GET.get('q')
    if query:
        employes = employes.filter(
            Q(matricule__icontains=query) |
            Q(prenom__icontains=query) |
            Q(nom__icontains=query) |
            Q(email__icontains=query) |
            Q(departement__nom__icontains=query)
        )
    
    # Filtrage par département
    dept_id = request.GET.get('departement')
    if dept_id:
        employes = employes.filter(departement_id=dept_id)
    
    # Filtrage par statut
    statut = request.GET.get('statut')
    if statut:
        employes = employes.filter(statut=statut)
    
    departements = Departement.objects.annotate(nb_employes=Count('employes'))
    
    context = {
        'employes': employes,
        'departements': departements,
        'query': query or '',
        'selected_dept': dept_id or '',
        'selected_statut': statut or '',
    }
    return render(request, 'employees/employee_list.html', context)

# Détails d'un employé
def employe_detail(request, pk):
    employe = get_object_or_404(Employe, pk=pk)
    return render(request, 'employees/employee_detail.html', {'employe': employe})

# Créer un employé
def employe_create(request):
    if request.method == 'POST':
        form = EmployeForm(request.POST)
        if form.is_valid():
            employe = form.save()
            messages.success(request, f'Employé {employe.nom_complet} créé avec succès!')
            return redirect('employe_detail', pk=employe.pk)
    else:
        form = EmployeForm()
    return render(request, 'employees/employee_form.html', {'form': form, 'action': 'Créer'})

# Modifier un employé
def employe_update(request, pk):
    employe = get_object_or_404(Employe, pk=pk)
    if request.method == 'POST':
        form = EmployeForm(request.POST, instance=employe)
        if form.is_valid():
            form.save()
            messages.success(request, f'Employé {employe.nom_complet} modifié avec succès!')
            return redirect('employe_detail', pk=employe.pk)
    else:
        form = EmployeForm(instance=employe)
    return render(request, 'employees/employee_form.html', {'form': form, 'action': 'Modifier', 'employe': employe})

# Supprimer un employé
def employe_delete(request, pk):
    employe = get_object_or_404(Employe, pk=pk)
    if request.method == 'POST':
        nom = employe.nom_complet
        employe.delete()
        messages.success(request, f'Employé {nom} supprimé avec succès!')
        return redirect('employe_list')
    return render(request, 'employees/employee_confirm_delete.html', {'employe': employe})
