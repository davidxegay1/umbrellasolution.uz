document.addEventListener("DOMContentLoaded", function() {

    // Находим все элементы, которые должны "появляться"
    const fadeElements = document.querySelectorAll('.fade-in');

    // Настройки для "наблюдателя"
    const options = {
        root: null, // Следим за пересечением с окном браузера
        rootMargin: '0px',
        threshold: 0.1 // Элемент считается "видимым"
    };

    // "Наблюдатель"
    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            // Если элемент стал видимым
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
                // Отключаем наблюдение, чтобы анимация не повторялась
                observer.unobserve(entry.target);
            }
        });
    }, options);

    // Запускаем наблюдение для каждого элемента
    fadeElements.forEach(element => {
        observer.observe(element);
    });
});