from django.contrib import admin
from .models import Classe, Enseignant, Eleve, Matiere, EmploiDuTemps, Note, Paiement

admin.site.register(Classe)
admin.site.register(Enseignant)
admin.site.register(Eleve)
admin.site.register(Matiere)
admin.site.register(EmploiDuTemps)
admin.site.register(Note)
admin.site.register(Paiement)
