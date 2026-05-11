from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Avg, Sum, Count, Q

from .models import Classe, Enseignant, Eleve, Matiere, EmploiDuTemps, Note, Paiement
from .forms  import (ClasseForm, EnseignantForm, EleveForm, MatiereForm,
                     EmploiDuTempsForm, NoteForm, PaiementForm)


# ══════════════════════════════════════
#  AUTHENTIFICATION
# ══════════════════════════════════════
def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Identifiants incorrects. Veuillez réessayer.')
    return render(request, 'school/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


# ══════════════════════════════════════
#  DASHBOARD
# ══════════════════════════════════════
@login_required
def dashboard(request):
    total_eleves      = Eleve.objects.filter(actif=True).count()
    total_enseignants = Enseignant.objects.count()
    total_classes     = Classe.objects.count()

    total_du   = Paiement.objects.aggregate(t=Sum('montant'))['t'] or 0
    total_paye = Paiement.objects.filter(statut='Payé').aggregate(t=Sum('montant'))['t'] or 0
    taux       = round((total_paye / total_du * 100), 1) if total_du > 0 else 0

    classes = Classe.objects.annotate(
        nb_eleves=Count('eleves', filter=Q(eleves__actif=True)),
        moyenne=Avg('eleves__notes__valeur')
    )

    return render(request, 'school/dashboard.html', {
        'total_eleves':      total_eleves,
        'total_enseignants': total_enseignants,
        'total_classes':     total_classes,
        'total_du':          total_du,
        'total_paye':        total_paye,
        'taux_recouvrement': taux,
        'classes':           classes,
    })


# ══════════════════════════════════════
#  CLASSES
# ══════════════════════════════════════
@login_required
def classes_liste(request):
    classes = Classe.objects.annotate(nb_eleves=Count('eleves'))
    return render(request, 'school/classes/liste.html', {'classes': classes})


@login_required
def classe_ajouter(request):
    form = ClasseForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Classe ajoutée avec succès.')
        return redirect('classes_liste')
    return render(request, 'school/form_generique.html', {
        'form': form, 'titre': 'Ajouter une Classe', 'bouton': 'Enregistrer'
    })


@login_required
def classe_detail(request, pk):
    classe  = get_object_or_404(Classe, pk=pk)
    eleves  = classe.eleves.filter(actif=True)
    matieres = classe.matieres.all()
    emplois = classe.emplois.all().order_by('jour', 'heure_debut')
    return render(request, 'school/classes/detail.html', {
        'classe': classe, 'eleves': eleves,
        'matieres': matieres, 'emplois': emplois
    })


@login_required
def classe_modifier(request, pk):
    classe = get_object_or_404(Classe, pk=pk)
    form   = ClasseForm(request.POST or None, instance=classe)
    if form.is_valid():
        form.save()
        messages.success(request, 'Classe modifiée avec succès.')
        return redirect('classes_liste')
    return render(request, 'school/form_generique.html', {
        'form': form, 'titre': 'Modifier la Classe', 'bouton': 'Mettre à jour'
    })


@login_required
def classe_supprimer(request, pk):
    classe = get_object_or_404(Classe, pk=pk)
    if request.method == 'POST':
        classe.delete()
        messages.success(request, 'Classe supprimée.')
        return redirect('classes_liste')
    return render(request, 'school/confirm_suppression.html', {
        'objet': classe, 'titre': 'Supprimer la Classe'
    })


# ══════════════════════════════════════
#  ENSEIGNANTS
# ══════════════════════════════════════
@login_required
def enseignants_liste(request):
    enseignants = Enseignant.objects.all()
    return render(request, 'school/enseignants/liste.html', {'enseignants': enseignants})


@login_required
def enseignant_ajouter(request):
    form = EnseignantForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Enseignant ajouté avec succès.')
        return redirect('enseignants_liste')
    return render(request, 'school/form_generique.html', {
        'form': form, 'titre': 'Ajouter un Enseignant', 'bouton': 'Enregistrer'
    })


@login_required
def enseignant_detail(request, pk):
    enseignant = get_object_or_404(Enseignant, pk=pk)
    matieres   = enseignant.matieres.all()
    return render(request, 'school/enseignants/detail.html', {
        'enseignant': enseignant, 'matieres': matieres
    })


@login_required
def enseignant_modifier(request, pk):
    enseignant = get_object_or_404(Enseignant, pk=pk)
    form       = EnseignantForm(request.POST or None, instance=enseignant)
    if form.is_valid():
        form.save()
        messages.success(request, 'Enseignant modifié avec succès.')
        return redirect('enseignants_liste')
    return render(request, 'school/form_generique.html', {
        'form': form, 'titre': "Modifier l'Enseignant", 'bouton': 'Mettre à jour'
    })


@login_required
def enseignant_supprimer(request, pk):
    enseignant = get_object_or_404(Enseignant, pk=pk)
    if request.method == 'POST':
        enseignant.delete()
        messages.success(request, 'Enseignant supprimé.')
        return redirect('enseignants_liste')
    return render(request, 'school/confirm_suppression.html', {
        'objet': enseignant, 'titre': "Supprimer l'Enseignant"
    })


# ══════════════════════════════════════
#  ÉLÈVES
# ══════════════════════════════════════
@login_required
def eleves_liste(request):
    eleves  = Eleve.objects.select_related('classe').all()
    classes = Classe.objects.all()
    filtre  = request.GET.get('classe')
    if filtre:
        eleves = eleves.filter(classe__id=filtre)
    return render(request, 'school/eleves/liste.html', {
        'eleves': eleves, 'classes': classes, 'classe_filtre': filtre
    })


@login_required
def eleve_ajouter(request):
    form = EleveForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Élève ajouté avec succès.')
        return redirect('eleves_liste')
    return render(request, 'school/form_generique.html', {
        'form': form, 'titre': 'Ajouter un Élève', 'bouton': 'Enregistrer'
    })


@login_required
def eleve_detail(request, pk):
    eleve    = get_object_or_404(Eleve, pk=pk)
    notes    = eleve.notes.select_related('matiere').all()
    paiements = eleve.paiements.all()
    moyenne  = notes.aggregate(m=Avg('valeur'))['m']
    return render(request, 'school/eleves/detail.html', {
        'eleve': eleve, 'notes': notes,
        'paiements': paiements, 'moyenne': moyenne
    })


@login_required
def eleve_modifier(request, pk):
    eleve = get_object_or_404(Eleve, pk=pk)
    form  = EleveForm(request.POST or None, instance=eleve)
    if form.is_valid():
        form.save()
        messages.success(request, 'Élève modifié avec succès.')
        return redirect('eleves_liste')
    return render(request, 'school/form_generique.html', {
        'form': form, 'titre': "Modifier l'Élève", 'bouton': 'Mettre à jour'
    })


@login_required
def eleve_supprimer(request, pk):
    eleve = get_object_or_404(Eleve, pk=pk)
    if request.method == 'POST':
        eleve.delete()
        messages.success(request, 'Élève supprimé.')
        return redirect('eleves_liste')
    return render(request, 'school/confirm_suppression.html', {
        'objet': eleve, 'titre': "Supprimer l'Élève"
    })


# ══════════════════════════════════════
#  MATIÈRES
# ══════════════════════════════════════
@login_required
def matieres_liste(request):
    matieres = Matiere.objects.select_related('classe').prefetch_related('enseignants').all()
    return render(request, 'school/matieres/liste.html', {'matieres': matieres})


@login_required
def matiere_ajouter(request):
    form = MatiereForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Matière ajoutée avec succès.')
        return redirect('matieres_liste')
    return render(request, 'school/form_generique.html', {
        'form': form, 'titre': 'Ajouter une Matière', 'bouton': 'Enregistrer'
    })


@login_required
def matiere_modifier(request, pk):
    matiere = get_object_or_404(Matiere, pk=pk)
    form    = MatiereForm(request.POST or None, instance=matiere)
    if form.is_valid():
        form.save()
        messages.success(request, 'Matière modifiée avec succès.')
        return redirect('matieres_liste')
    return render(request, 'school/form_generique.html', {
        'form': form, 'titre': 'Modifier la Matière', 'bouton': 'Mettre à jour'
    })


@login_required
def matiere_supprimer(request, pk):
    matiere = get_object_or_404(Matiere, pk=pk)
    if request.method == 'POST':
        matiere.delete()
        messages.success(request, 'Matière supprimée.')
        return redirect('matieres_liste')
    return render(request, 'school/confirm_suppression.html', {
        'objet': matiere, 'titre': 'Supprimer la Matière'
    })


# ══════════════════════════════════════
#  EMPLOIS DU TEMPS
# ══════════════════════════════════════
@login_required
def emplois_liste(request):
    emplois = EmploiDuTemps.objects.select_related('classe', 'matiere', 'enseignant').all()
    classes = Classe.objects.all()
    filtre  = request.GET.get('classe')
    if filtre:
        emplois = emplois.filter(classe__id=filtre)
    return render(request, 'school/emplois/liste.html', {
        'emplois': emplois, 'classes': classes, 'classe_filtre': filtre
    })


@login_required
def emploi_ajouter(request):
    form = EmploiDuTempsForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Créneau ajouté avec succès.')
        return redirect('emplois_liste')
    return render(request, 'school/form_generique.html', {
        'form': form, 'titre': 'Ajouter un Créneau', 'bouton': 'Enregistrer'
    })


@login_required
def emploi_modifier(request, pk):
    emploi = get_object_or_404(EmploiDuTemps, pk=pk)
    form   = EmploiDuTempsForm(request.POST or None, instance=emploi)
    if form.is_valid():
        form.save()
        messages.success(request, 'Créneau modifié avec succès.')
        return redirect('emplois_liste')
    return render(request, 'school/form_generique.html', {
        'form': form, 'titre': 'Modifier le Créneau', 'bouton': 'Mettre à jour'
    })


@login_required
def emploi_supprimer(request, pk):
    emploi = get_object_or_404(EmploiDuTemps, pk=pk)
    if request.method == 'POST':
        emploi.delete()
        messages.success(request, 'Créneau supprimé.')
        return redirect('emplois_liste')
    return render(request, 'school/confirm_suppression.html', {
        'objet': emploi, 'titre': 'Supprimer le Créneau'
    })


# ══════════════════════════════════════
#  NOTES
# ══════════════════════════════════════
@login_required
def notes_liste(request):
    notes = Note.objects.select_related('eleve', 'matiere').all()
    return render(request, 'school/notes/liste.html', {'notes': notes})


@login_required
def note_ajouter(request):
    form = NoteForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Note ajoutée avec succès.')
        return redirect('notes_liste')
    return render(request, 'school/form_generique.html', {
        'form': form, 'titre': 'Ajouter une Note', 'bouton': 'Enregistrer'
    })


@login_required
def note_modifier(request, pk):
    note = get_object_or_404(Note, pk=pk)
    form = NoteForm(request.POST or None, instance=note)
    if form.is_valid():
        form.save()
        messages.success(request, 'Note modifiée avec succès.')
        return redirect('notes_liste')
    return render(request, 'school/form_generique.html', {
        'form': form, 'titre': 'Modifier la Note', 'bouton': 'Mettre à jour'
    })


@login_required
def note_supprimer(request, pk):
    note = get_object_or_404(Note, pk=pk)
    if request.method == 'POST':
        note.delete()
        messages.success(request, 'Note supprimée.')
        return redirect('notes_liste')
    return render(request, 'school/confirm_suppression.html', {
        'objet': note, 'titre': 'Supprimer la Note'
    })


# ══════════════════════════════════════
#  PAIEMENTS
# ══════════════════════════════════════
@login_required
def paiements_liste(request):
    paiements = Paiement.objects.select_related('eleve').all()
    return render(request, 'school/paiements/liste.html', {'paiements': paiements})


@login_required
def paiement_ajouter(request):
    form = PaiementForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Paiement enregistré avec succès.')
        return redirect('paiements_liste')
    return render(request, 'school/form_generique.html', {
        'form': form, 'titre': 'Enregistrer un Paiement', 'bouton': 'Enregistrer'
    })


@login_required
def paiement_modifier(request, pk):
    paiement = get_object_or_404(Paiement, pk=pk)
    form     = PaiementForm(request.POST or None, instance=paiement)
    if form.is_valid():
        form.save()
        messages.success(request, 'Paiement modifié avec succès.')
        return redirect('paiements_liste')
    return render(request, 'school/form_generique.html', {
        'form': form, 'titre': 'Modifier le Paiement', 'bouton': 'Mettre à jour'
    })


@login_required
def paiement_supprimer(request, pk):
    paiement = get_object_or_404(Paiement, pk=pk)
    if request.method == 'POST':
        paiement.delete()
        messages.success(request, 'Paiement supprimé.')
        return redirect('paiements_liste')
    return render(request, 'school/confirm_suppression.html', {
        'objet': paiement, 'titre': 'Supprimer le Paiement'
    })