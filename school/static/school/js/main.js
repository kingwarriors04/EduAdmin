document.addEventListener('DOMContentLoaded', () => {

    // ── Toggle sidebar (mobile) ──
    const sidebar       = document.getElementById('sidebar');
    const sidebarToggle = document.getElementById('sidebarToggle');

    if (sidebarToggle && sidebar) {
        sidebarToggle.addEventListener('click', () => {
            sidebar.classList.toggle('open');
        });
    }

    // ── Auto-fermeture des alerts après 4s ──
    document.querySelectorAll('.alert').forEach(alert => {
        setTimeout(() => {
            alert.style.transition = 'opacity .4s, transform .4s';
            alert.style.opacity    = '0';
            alert.style.transform  = 'translateX(15px)';
            setTimeout(() => alert.remove(), 400);
        }, 4000);
    });

});