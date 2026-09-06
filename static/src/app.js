/*
   eugeneholt.co.za — minimal vanilla JavaScript (spec §35).
   Responsibilities only:
     1. Sticky header treatment: add .is-scrolled (1px bottom border +
        subtle backdrop) once the user has scrolled past a small threshold.
     2. Mobile navigation: toggle the expandable menu panel.

   Without JavaScript the header is still sticky (solid background) and the
   mobile menu renders open and fully navigable — the panel is collapsed
   here as a progressive enhancement.
*/
(function () {
    "use strict";

    /* Sticky header treatment. */
    var header = document.getElementById("site-header");
    if (header) {
        var updateScrolled = function () {
            header.classList.toggle("is-scrolled", window.scrollY > 8);
        };
        updateScrolled();
        window.addEventListener("scroll", updateScrolled, { passive: true });
    }

    /* Mobile navigation. */
    var toggle = document.getElementById("menu-toggle");
    var menu = document.getElementById("mobile-menu");

    if (!toggle || !menu) {
        return;
    }

    var iconOpen = toggle.querySelector(".icon-open");
    var iconClose = toggle.querySelector(".icon-close");

    var apply = function (open) {
        menu.classList.toggle("hidden", !open);
        toggle.setAttribute("aria-expanded", String(open));
        if (iconOpen) {
            iconOpen.classList.toggle("hidden", open);
        }
        if (iconClose) {
            iconClose.classList.toggle("hidden", !open);
        }
    };

    /* Collapse the panel now that JavaScript can manage it. */
    apply(false);

    toggle.addEventListener("click", function () {
        apply(toggle.getAttribute("aria-expanded") !== "true");
    });

    /* Escape closes the menu and returns focus to the toggle. */
    document.addEventListener("keydown", function (event) {
        if (event.key === "Escape" && menu && !menu.classList.contains("hidden")) {
            apply(false);
            toggle.focus();
        }
    });

    /* Close when a menu link is activated. */
    menu.addEventListener("click", function (event) {
        if (event.target.closest("a")) {
            apply(false);
        }
    });

    /* Close when focus moves outside the header (no focus trap). */
    document.addEventListener("focusin", function (event) {
        if (header && !header.contains(event.target)) {
            apply(false);
        }
    });
})();