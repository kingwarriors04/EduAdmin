from .models import Paiement

def sidebar_stats(request):
    """Injecte les stats dans tous les templates (badge sidebar)."""
    if request.user.is_authenticated:
        impayes = Paiement.objects.filter(statut='En attente').count()
        return {'impayes': impayes}
    return {'impayes': 0}