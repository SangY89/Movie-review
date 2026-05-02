function createStarRating(container) {
    for (let i = 0; i < 5; i++) {
        const star = document.createElement('span');
        star.className = 'star';
        star.innerHTML = '★<span class="star-fill">★</span>';
        container.appendChild(star);
    }
}

function setRating(container, rating) {
    const stars = container.querySelectorAll('.star');
    const fullStars = Math.floor(rating / 2);
    const hasHalfStar = rating % 2 !== 0;

    stars.forEach((star, index) => {
        const fill = star.querySelector('.star-fill');
        if (index < fullStars) {
            fill.style.width = '100%';
        } else if (index === fullStars && hasHalfStar) {
            fill.style.width = '50%';
        } else {
            fill.style.width = '0';
        }
    });
}

document.addEventListener('DOMContentLoaded', function() {
    const ratings = document.querySelectorAll('.star-rating');
    ratings.forEach(container => {
        createStarRating(container);
        const rating = parseFloat(container.dataset.rating);
        setRating(container, rating);
    });
});