from django.urls import path
from . import views

urlpatterns = [

    # ── Authentification ──
    path('login/',  views.login_view,  name='login'),
    path('logout/', views.logout_view, name='logout'),

    # ── Dashboard ──
    path('', views.dashboard, name='dashboard'),

    # ── Classes ──
    path('classes/',                    views.classes_liste,   name='classes_liste'),
    path('classes/ajouter/',            views.classe_ajouter,  name='classe_ajouter'),
    path('classes/<int:pk>/',           views.classe_detail,   name='classe_detail'),
    path('classes/<int:pk>/modifier/',  views.classe_modifier, name='classe_modifier'),
    path('classes/<int:pk>/supprimer/', views.classe_supprimer,name='classe_supprimer'),

    # ── Enseignants ──
    path('enseignants/',                    views.enseignants_liste,   name='enseignants_liste'),
    path('enseignants/ajouter/',            views.enseignant_ajouter,  name='enseignant_ajouter'),
    path('enseignants/<int:pk>/',           views.enseignant_detail,   name='enseignant_detail'),
    path('enseignants/<int:pk>/modifier/',  views.enseignant_modifier, name='enseignant_modifier'),
    path('enseignants/<int:pk>/supprimer/', views.enseignant_supprimer,name='enseignant_supprimer'),

    # ── Élèves ──
    path('eleves/',                    views.eleves_liste,   name='eleves_liste'),
    path('eleves/ajouter/',            views.eleve_ajouter,  name='eleve_ajouter'),
    path('eleves/<int:pk>/',           views.eleve_detail,   name='eleve_detail'),
    path('eleves/<int:pk>/modifier/',  views.eleve_modifier, name='eleve_modifier'),
    path('eleves/<int:pk>/supprimer/', views.eleve_supprimer,name='eleve_supprimer'),

    # ── Matières ──
    path('matieres/',                    views.matieres_liste,   name='matieres_liste'),
    path('matieres/ajouter/',            views.matiere_ajouter,  name='matiere_ajouter'),
    path('matieres/<int:pk>/modifier/',  views.matiere_modifier, name='matiere_modifier'),
    path('matieres/<int:pk>/supprimer/', views.matiere_supprimer,name='matiere_supprimer'),

    # ── Emplois du temps ──
    path('emplois/',                    views.emplois_liste,   name='emplois_liste'),
    path('emplois/ajouter/',            views.emploi_ajouter,  name='emploi_ajouter'),
    path('emplois/<int:pk>/modifier/',  views.emploi_modifier, name='emploi_modifier'),
    path('emplois/<int:pk>/supprimer/', views.emploi_supprimer,name='emploi_supprimer'),

    # ── Notes ──
    path('notes/',                    views.notes_liste,   name='notes_liste'),
    path('notes/ajouter/',            views.note_ajouter,  name='note_ajouter'),
    path('notes/<int:pk>/modifier/',  views.note_modifier, name='note_modifier'),
    path('notes/<int:pk>/supprimer/', views.note_supprimer,name='note_supprimer'),

    # ── Paiements ──
    path('paiements/',                    views.paiements_liste,   name='paiements_liste'),
    path('paiements/ajouter/',            views.paiement_ajouter,  name='paiement_ajouter'),
    path('paiements/<int:pk>/modifier/',  views.paiement_modifier, name='paiement_modifier'),
    path('paiements/<int:pk>/supprimer/', views.paiement_supprimer,name='paiement_supprimer'),
]