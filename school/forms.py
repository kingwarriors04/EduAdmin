from django import forms
from .models import Classe, Enseignant, Eleve, Matiere, EmploiDuTemps, Note, Paiement


class ClasseForm(forms.ModelForm):
    class Meta:
        model = Classe
        fields = ['nom', 'description']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Ex: 6ème A'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 3
            }),
        }


class EnseignantForm(forms.ModelForm):
    class Meta:
        model = Enseignant
        fields = ['nom', 'prenom', 'email', 'telephone',
                  'specialite', 'contrat', 'date_embauche']
        widgets = {
            'nom':          forms.TextInput(attrs={'class': 'form-control'}),
            'prenom':       forms.TextInput(attrs={'class': 'form-control'}),
            'email':        forms.EmailInput(attrs={'class': 'form-control'}),
            'telephone':    forms.TextInput(attrs={'class': 'form-control'}),
            'specialite':   forms.TextInput(attrs={'class': 'form-control'}),
            'contrat':      forms.Select(attrs={'class': 'form-control'}),
            'date_embauche': forms.DateInput(attrs={
                'class': 'form-control', 'type': 'date'
            }),
        }


class EleveForm(forms.ModelForm):
    class Meta:
        model = Eleve
        fields = ['nom', 'prenom', 'sexe', 'naissance', 'lieu_naissance',
                  'classe', 'actif', 'nom_tuteur', 'telephone_tuteur']
        widgets = {
            'nom':            forms.TextInput(attrs={'class': 'form-control'}),
            'prenom':         forms.TextInput(attrs={'class': 'form-control'}),
            'sexe':           forms.Select(attrs={'class': 'form-control'}),
            'naissance':      forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'lieu_naissance': forms.TextInput(attrs={'class': 'form-control'}),
            'classe':         forms.Select(attrs={'class': 'form-control'}),
            'actif':          forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'nom_tuteur':     forms.TextInput(attrs={'class': 'form-control'}),
            'telephone_tuteur': forms.TextInput(attrs={'class': 'form-control'}),
        }


class MatiereForm(forms.ModelForm):
    class Meta:
        model = Matiere
        fields = ['nom', 'coefficient', 'classe', 'enseignants']
        widgets = {
            'nom':         forms.TextInput(attrs={'class': 'form-control'}),
            'coefficient': forms.NumberInput(attrs={'class': 'form-control'}),
            'classe':      forms.Select(attrs={'class': 'form-control'}),
            'enseignants': forms.SelectMultiple(attrs={'class': 'form-control', 'size': 5}),
        }


class EmploiDuTempsForm(forms.ModelForm):
    class Meta:
        model = EmploiDuTemps
        fields = ['classe', 'matiere', 'enseignant',
                  'jour', 'heure_debut', 'heure_fin', 'salle']
        widgets = {
            'classe':      forms.Select(attrs={'class': 'form-control'}),
            'matiere':     forms.Select(attrs={'class': 'form-control'}),
            'enseignant':  forms.Select(attrs={'class': 'form-control'}),
            'jour':        forms.Select(attrs={'class': 'form-control'}),
            'heure_debut': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'heure_fin':   forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'salle':       forms.TextInput(attrs={'class': 'form-control'}),
        }


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['eleve', 'matiere', 'trimestre', 'valeur', 'commentaire']
        widgets = {
            'eleve':       forms.Select(attrs={'class': 'form-control'}),
            'matiere':     forms.Select(attrs={'class': 'form-control'}),
            'trimestre':   forms.Select(attrs={'class': 'form-control'}),
            'valeur':      forms.NumberInput(attrs={
                'class': 'form-control', 'step': '0.25', 'min': '0', 'max': '20'
            }),
            'commentaire': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class PaiementForm(forms.ModelForm):
    class Meta:
        model = Paiement
        fields = ['eleve', 'montant', 'date', 'statut', 'motif']
        widgets = {
            'eleve':   forms.Select(attrs={'class': 'form-control'}),
            'montant': forms.NumberInput(attrs={'class': 'form-control'}),
            'date':    forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'statut':  forms.Select(attrs={'class': 'form-control'}),
            'motif':   forms.TextInput(attrs={'class': 'form-control'}),
        }