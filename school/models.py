from django.db import models
from datetime import date


# ─────────────────────────────────────────
# 1. CLASSE
# ─────────────────────────────────────────
class Classe(models.Model):
    nom         = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name        = "Classe"
        verbose_name_plural = "Classes"
        ordering            = ['nom']


# ─────────────────────────────────────────
# 2. ENSEIGNANT
# ─────────────────────────────────────────
class Enseignant(models.Model):
    TYPE_CONTRAT = [
        ('CDI',      'CDI'),
        ('CDD',      'CDD'),
        ('Vacataire','Vacataire'),
    ]

    nom        = models.CharField(max_length=100)
    prenom     = models.CharField(max_length=100)
    email      = models.EmailField(unique=True, blank=True, null=True)
    telephone  = models.CharField(max_length=20, blank=True, null=True)
    specialite = models.CharField(max_length=100)
    contrat    = models.CharField(max_length=20, choices=TYPE_CONTRAT, default='CDI')
    date_embauche = models.DateField(default=date.today)

    def __str__(self):
        return f"{self.prenom} {self.nom}"

    class Meta:
        verbose_name        = "Enseignant"
        verbose_name_plural = "Enseignants"
        ordering            = ['nom']


# ─────────────────────────────────────────
# 3. ÉLÈVE
# ─────────────────────────────────────────
class Eleve(models.Model):
    SEXE_CHOICES = [
        ('M', 'Masculin'),
        ('F', 'Féminin'),
    ]

    # Identité
    nom       = models.CharField(max_length=100)
    prenom    = models.CharField(max_length=100)
    sexe      = models.CharField(max_length=1, choices=SEXE_CHOICES)
    naissance = models.DateField()
    lieu_naissance = models.CharField(max_length=100, blank=True, null=True)

    # Scolarité
    classe    = models.ForeignKey(Classe, on_delete=models.SET_NULL,
                                  null=True, related_name='eleves')
    matricule = models.CharField(max_length=20, unique=True, blank=True)
    actif     = models.BooleanField(default=True)
    date_inscription = models.DateField(default=date.today)

    # Tuteur
    nom_tuteur       = models.CharField(max_length=100, blank=True, null=True)
    telephone_tuteur = models.CharField(max_length=20,  blank=True, null=True)

    # ── Génération automatique du matricule ──
    def save(self, *args, **kwargs):
        if not self.matricule:
            annee = date.today().year
            # Compter les élèves inscrits cette année
            count = Eleve.objects.filter(
                date_inscription__year=annee
            ).count() + 1
            self.matricule = f"{annee}{count:04d}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.matricule})"

    class Meta:
        verbose_name        = "Élève"
        verbose_name_plural = "Élèves"
        ordering            = ['nom']


# ─────────────────────────────────────────
# 4. MATIÈRE
# ─────────────────────────────────────────
class Matiere(models.Model):
    nom         = models.CharField(max_length=100)
    coefficient = models.PositiveIntegerField(default=1)
    classe      = models.ForeignKey(Classe, on_delete=models.CASCADE,
                                    related_name='matieres')
    enseignants = models.ManyToManyField(Enseignant, blank=True,
                                         related_name='matieres')

    def __str__(self):
        return f"{self.nom} — {self.classe}"

    class Meta:
        verbose_name        = "Matière"
        verbose_name_plural = "Matières"
        ordering            = ['nom']


# ─────────────────────────────────────────
# 5. EMPLOI DU TEMPS
# ─────────────────────────────────────────
class EmploiDuTemps(models.Model):
    JOURS = [
        ('Lundi',    'Lundi'),
        ('Mardi',    'Mardi'),
        ('Mercredi', 'Mercredi'),
        ('Jeudi',    'Jeudi'),
        ('Vendredi', 'Vendredi'),
        ('Samedi',   'Samedi'),
    ]

    classe      = models.ForeignKey(Classe,     on_delete=models.CASCADE,
                                    related_name='emplois')
    matiere     = models.ForeignKey(Matiere,    on_delete=models.CASCADE)
    enseignant  = models.ForeignKey(Enseignant, on_delete=models.SET_NULL,
                                    null=True)
    jour        = models.CharField(max_length=10, choices=JOURS)
    heure_debut = models.TimeField()
    heure_fin   = models.TimeField()
    salle       = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return f"{self.jour} {self.heure_debut}→{self.heure_fin} | {self.matiere} ({self.classe})"

    class Meta:
        verbose_name        = "Emploi du temps"
        verbose_name_plural = "Emplois du temps"
        ordering            = ['jour', 'heure_debut']


# ─────────────────────────────────────────
# 6. NOTE
# ─────────────────────────────────────────
class Note(models.Model):
    TRIMESTRES = [
        (1, 'Trimestre 1'),
        (2, 'Trimestre 2'),
        (3, 'Trimestre 3'),
    ]

    eleve     = models.ForeignKey(Eleve,   on_delete=models.CASCADE,
                                  related_name='notes')
    matiere   = models.ForeignKey(Matiere, on_delete=models.CASCADE,
                                  related_name='notes')
    trimestre = models.IntegerField(choices=TRIMESTRES)
    valeur    = models.DecimalField(max_digits=5, decimal_places=2)
    commentaire = models.TextField(blank=True, null=True)
    date_saisie = models.DateField(default=date.today)

    def __str__(self):
        return f"{self.eleve} | {self.matiere} | T{self.trimestre} : {self.valeur}/20"

    class Meta:
        verbose_name        = "Note"
        verbose_name_plural = "Notes"
        # Un élève ne peut avoir qu'une seule note par matière et par trimestre
        unique_together     = ('eleve', 'matiere', 'trimestre')
        ordering            = ['-date_saisie']


# ─────────────────────────────────────────
# 7. PAIEMENT
# ─────────────────────────────────────────
class Paiement(models.Model):
    STATUTS = [
        ('Payé',       'Payé'),
        ('En attente', 'En attente'),
    ]

    eleve   = models.ForeignKey(Eleve, on_delete=models.CASCADE,
                                related_name='paiements')
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    date    = models.DateField(default=date.today)
    statut  = models.CharField(max_length=20, choices=STATUTS,
                               default='En attente')
    motif   = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.eleve} | {self.montant} FCFA | {self.statut}"

    class Meta:
        verbose_name        = "Paiement"
        verbose_name_plural = "Paiements"
        ordering            = ['-date']