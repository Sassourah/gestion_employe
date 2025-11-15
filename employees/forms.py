from django import forms
from .models import Employe, Departement

class EmployeForm(forms.ModelForm):
    class Meta:
        model = Employe
        fields = [
            'matricule', 'prenom', 'nom', 'genre', 'date_naissance',
            'email', 'telephone', 'adresse', 'departement', 'poste',
            'date_embauche', 'salaire', 'statut'
        ]
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date'}),
            'date_embauche': forms.DateInput(attrs={'type': 'date'}),
            'adresse': forms.Textarea(attrs={'rows': 3}),
            'matricule': forms.TextInput(attrs={'placeholder': 'EMP001'}),
            'email': forms.EmailInput(attrs={'placeholder': 'employe@example.com'}),
            'telephone': forms.TextInput(attrs={'placeholder': '+50912345678'}),
        }
        
    def clean_matricule(self):
        matricule = self.cleaned_data['matricule']
        if not matricule.startswith('EMP'):
            raise forms.ValidationError("Le matricule doit commencer par 'EMP'")
        return matricule

class DepartementForm(forms.ModelForm):
    class Meta:
        model = Departement
        fields = ['nom', 'description']
