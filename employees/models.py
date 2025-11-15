from django.db import models
from django.core.validators import RegexValidator

class Departement(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.nom
    
    class Meta:
        ordering = ['nom']

class Employe(models.Model):
    GENRE_CHOICES = [
        ('M', 'Masculin'),
        ('F', 'Féminin'),
        ('A', 'Autre'),
    ]
    
    STATUT_CHOICES = [
        ('actif', 'Actif'),
        ('conge', 'En Congé'),
        ('suspendu', 'Suspendu'),
        ('termine', 'Terminé'),
    ]
    
    # Informations personnelles
    matricule = models.CharField(max_length=20, unique=True)
    prenom = models.CharField(max_length=100)
    nom = models.CharField(max_length=100)
    genre = models.CharField(max_length=1, choices=GENRE_CHOICES)
    date_naissance = models.DateField()
    email = models.EmailField(unique=True)
    telephone = models.CharField(
        max_length=15,
        validators=[RegexValidator(r'^\+?1?\d{9,15}$')]
    )
    adresse = models.TextField()
    
    # Informations professionnelles
    departement = models.ForeignKey(Departement, on_delete=models.PROTECT, related_name='employes')
    poste = models.CharField(max_length=100)
    date_embauche = models.DateField()
    salaire = models.DecimalField(max_digits=10, decimal_places=2)
    statut = models.CharField(max_length=10, choices=STATUT_CHOICES, default='actif')
    
    # Métadonnées
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.matricule} - {self.prenom} {self.nom}"
    
    @property
    def nom_complet(self):
        return f"{self.prenom} {self.nom}"
    
    class Meta:
        ordering = ['-date_embauche']
        verbose_name = 'Employé'
        verbose_name_plural = 'Employés'
