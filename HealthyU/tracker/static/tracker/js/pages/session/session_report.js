/**
 * session_report.js
 *
 * This page now reads all data from the server (Django template renders it).
 * sessionStorage is NOT used — data persists across refreshes/logouts because
 * it is stored in the database (SessionRecord model).
 *
 * This file only handles minor UI enhancements for the server-rendered report.
 */

document.addEventListener("DOMContentLoaded", function () {
    // Animate session cards on load
    const cards = document.querySelectorAll(".session-card, .stat-card");
    cards.forEach((card, index) => {
        card.style.opacity = "0";
        card.style.transform = "translateY(16px)";
        setTimeout(() => {
            card.style.transition = "all 0.4s ease";
            card.style.opacity = "1";
            card.style.transform = "translateY(0)";
        }, index * 60);
    });
});
