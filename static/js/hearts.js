// Petits cœurs animés qui apparaissent aléatoirement
setInterval(() => {
    const heart = document.createElement('div');
    heart.textContent = '❤️';
    heart.style.position = 'fixed';
    heart.style.left = Math.random() * window.innerWidth + 'px';
    heart.style.top = Math.random() * window.innerHeight + 'px';
    heart.style.fontSize = (10 + Math.random() * 20) + 'px';
    heart.style.pointerEvents = 'none';
    heart.style.opacity = '0.7';
    document.body.appendChild(heart);

    setTimeout(() => heart.remove(), 3000);
}, 1000);
