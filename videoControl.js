window.addEventListener('scroll', function() {
    const rect = videoContainer.getBoundingClientRect();
    if (rect.top >= 0 && rect.bottom <= window.innerHeight) {
        video.play(); // Reproduce el video
    } else {
        video.pause(); // Pausa el video si no está visible
    }
});

document.querySelectorAll('.producto').forEach(producto => {
    producto.addEventListener('click', () => {
        document.querySelectorAll('.producto.expandido').forEach(p => {
            if (p !== producto) {
                p.classList.remove('expandido');
            }
        });
        producto.classList.toggle('expandido');
    });
});
