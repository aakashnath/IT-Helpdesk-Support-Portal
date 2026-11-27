
document.addEventListener("DOMContentLoaded", function () {

    // ======================================
    // 1. DISMISS FLASH MESSAGES
    // ======================================

    const closeButtons = document.querySelectorAll(".alert-close");

    closeButtons.forEach(function (button) {
        button.addEventListener("click", function () {
            const alertBox = button.closest(".alert");

            if (alertBox) {
                alertBox.style.transition =
                    "opacity 0.3s ease, transform 0.3s ease";

                alertBox.style.opacity = "0";
                alertBox.style.transform = "translateY(-8px)";

                setTimeout(function () {
                    alertBox.remove();
                }, 300);
            }
        });
    });


    // ======================================
    // 2. AUTO DISMISS FLASH MESSAGES
    // ======================================

    document.querySelectorAll(".alert").forEach(function (alertBox) {

        setTimeout(function () {

            if (!alertBox.isConnected) return;

            alertBox.style.transition =
                "opacity 0.4s ease, transform 0.4s ease";

            alertBox.style.opacity = "0";
            alertBox.style.transform = "translateY(-8px)";

            setTimeout(function () {
                alertBox.remove();
            }, 400);

        }, 5000);

    });


    // ======================================
    // 3. DESCRIPTION CHARACTER COUNTER
    // ======================================

    const description = document.querySelector("#description");

    if (description) {

        const counter = document.createElement("small");

        counter.className = "table-subtitle";
        counter.style.textAlign = "right";

        if (description.parentElement) {
            description.parentElement.appendChild(counter);
        }

        function updateCounter() {

            const maxLength = description.maxLength > 0
                ? description.maxLength
                : 3000;

            counter.textContent =
                description.value.length +
                " / " +
                maxLength +
                " characters";
        }

        description.addEventListener("input", updateCounter);

        updateCounter();
    }


    // ======================================
    // 4. FORM VALIDATION
    // ======================================

    const supportForms = document.querySelectorAll(".support-form");

    supportForms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            const requiredFields =
                form.querySelectorAll("[required]");

            let isValid = true;

            requiredFields.forEach(function (field) {

                if (!field.value.trim()) {

                    isValid = false;
                    field.style.borderColor = "#fb7185";

                } else {

                    field.style.borderColor = "";

                }

            });

            if (!isValid) {

                event.preventDefault();

                alert("Please complete all required fields.");

            }

        });

    });


    // ======================================
    // 5. PREVENT DOUBLE SUBMISSION
    // ======================================

    const submitForms = document.querySelectorAll(
        ".support-form, .auth-card form"
    );

    submitForms.forEach(function (form) {

        form.addEventListener("submit", function () {

            const submitButton = form.querySelector(
                'button[type="submit"]'
            );

            if (
                submitButton &&
                form.checkValidity() &&
                !submitButton.disabled
            ) {

                submitButton.disabled = true;

                submitButton.dataset.originalText =
                    submitButton.textContent;

                submitButton.textContent = "Please wait...";

            }

        });

    });


    // ======================================
    // 6. CONFIRM TICKET UPDATE
    // ======================================

    const ticketForms = document.querySelectorAll(
        ".ticket-manage-form"
    );

    ticketForms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            const confirmed = confirm(
                "Are you sure you want to update this ticket?"
            );

            if (!confirmed) {
                event.preventDefault();
            }

        });

    });


    // ======================================
    // 7. RESET INVALID FIELD STYLING
    // ======================================

    document.querySelectorAll(
        "input, select, textarea"
    ).forEach(function (field) {

        field.addEventListener("input", function () {
            field.style.borderColor = "";
        });

        field.addEventListener("change", function () {
            field.style.borderColor = "";
        });

    });


    // ======================================
    // 8. RIPPLE EFFECT
    // ======================================

    const rippleSelectors = [
        ".primary-btn",
        ".secondary-btn",
        ".small-btn",
        "button",
        ".nav-menu a",
        ".logout-link",
        ".text-link",
        ".alert-close",
        ".user-profile",
        ".avatar"
    ].join(", ");

    document.addEventListener("click", function (event) {

        const target = event.target.closest(rippleSelectors);

        if (!target || target.disabled) return;

        const rect = target.getBoundingClientRect();

        const ripple = document.createElement("span");

        const size = Math.max(rect.width, rect.height);

        ripple.className = "ripple-effect";

        ripple.style.width = size + "px";
        ripple.style.height = size + "px";

        ripple.style.left =
            event.clientX - rect.left - size / 2 + "px";

        ripple.style.top =
            event.clientY - rect.top - size / 2 + "px";

        target.classList.add("ripple-target");

        target.appendChild(ripple);

        setTimeout(function () {
            ripple.remove();
        }, 600);

    });


    // ======================================
    // 9. TAP FEEDBACK
    // ======================================

    const feedbackSelectors = [
        ".stat-card",
        ".priority",
        ".status",
        ".asset-status",
        ".avatar",
        ".user-profile"
    ].join(", ");

    document.addEventListener("click", function (event) {

        const element = event.target.closest(feedbackSelectors);

        if (!element) return;

        element.classList.remove("tap-feedback");

        void element.offsetWidth;

        element.classList.add("tap-feedback");

        setTimeout(function () {
            element.classList.remove("tap-feedback");
        }, 250);

    });


    // ======================================
    // 10. BUTTON PRESS FEEDBACK
    // ======================================

    document.querySelectorAll(
        ".primary-btn, .secondary-btn, .small-btn"
    ).forEach(function (button) {

        button.addEventListener("pointerdown", function () {

            if (!button.disabled) {
                button.style.transform = "scale(0.97)";
            }

        });

        ["pointerup", "pointerleave", "pointercancel"].forEach(
            function (eventName) {

                button.addEventListener(eventName, function () {
                    button.style.transform = "";
                });

            }
        );

    });


    // ======================================
    // 11. EMPLOYEE PROFILE MODAL
    // ======================================

    const profileModal = document.querySelector("#profileModal");

    const profileTriggers = document.querySelectorAll(
        ".profile-trigger"
    );

    let previousFocus = null;


    function setProfileValue(id, value) {

        const element = document.getElementById(id);

        if (element) {
            element.textContent = value || "Not available";
        }

    }


    function openProfile(button) {

        if (!profileModal) return;

        previousFocus = button;

        const data = button.dataset;

        setProfileValue(
            "profileName",
            data.name || "Unknown"
        );

        setProfileValue(
            "profileEmail",
            data.email
        );

        setProfileValue(
            "profileRole",
            data.role || "Employee"
        );

        setProfileValue(
            "profileCreated",
            data.created
        );

        setProfileValue(
            "profileTotal",
            data.total || "0"
        );

        setProfileValue(
            "profileOpen",
            data.open || "0"
        );

        setProfileValue(
            "profileProgress",
            data.progress || "0"
        );

        setProfileValue(
            "profileResolved",
            data.resolved || "0"
        );


        const avatar = document.querySelector("#profileAvatar");

        if (avatar) {

            avatar.textContent =
                (data.name || "U")
                    .trim()
                    .charAt(0)
                    .toUpperCase();

        }


        profileModal.classList.add("active");

        profileModal.setAttribute(
            "aria-hidden",
            "false"
        );

        document.body.classList.add(
            "profile-modal-open"
        );


        const closeButton = profileModal.querySelector(
            ".profile-modal-close"
        );

        if (closeButton) {
            closeButton.focus();
        }

    }


    function closeProfile() {

        if (!profileModal) return;

        profileModal.classList.remove("active");

        profileModal.setAttribute(
            "aria-hidden",
            "true"
        );

        document.body.classList.remove(
            "profile-modal-open"
        );

        if (previousFocus && previousFocus.isConnected) {
            previousFocus.focus();
        }

    }


    profileTriggers.forEach(function (button) {

        button.addEventListener("click", function () {
            openProfile(button);
        });

    });


    if (profileModal) {

        profileModal.querySelectorAll(
            "[data-close-profile]"
        ).forEach(function (button) {

            button.addEventListener("click", closeProfile);

        });

    }


    // ======================================
    // 12. ADMIN ACCOUNT DROPDOWN
    // ======================================

    const accountDropdown = document.querySelector(
        "#accountDropdown"
    );

    const accountTrigger = document.querySelector(
        "#accountTrigger"
    );


    function closeAccountDropdown() {

        if (!accountDropdown || !accountTrigger) return;

        accountDropdown.classList.remove("open");

        accountTrigger.setAttribute(
            "aria-expanded",
            "false"
        );

    }


    if (accountDropdown && accountTrigger) {

        accountTrigger.addEventListener("click", function (event) {

            event.stopPropagation();

            const isOpen =
                accountDropdown.classList.toggle("open");

            accountTrigger.setAttribute(
                "aria-expanded",
                String(isOpen)
            );

        });


        document.addEventListener("click", function (event) {

            if (!accountDropdown.contains(event.target)) {
                closeAccountDropdown();
            }

        });

    }


    // ======================================
    // 13. GLOBAL KEYBOARD HANDLING
    // ======================================

    document.addEventListener("keydown", function (event) {

        if (event.key === "Escape") {

            if (
                profileModal &&
                profileModal.classList.contains("active")
            ) {

                closeProfile();

            }

            closeAccountDropdown();

        }

    });


    // ======================================
    // 14. INITIAL MODAL STATE
    // ======================================

    if (profileModal) {

        profileModal.setAttribute(
            "aria-hidden",
            profileModal.classList.contains("active")
                ? "false"
                : "true"
        );

    }


    console.log(
        "IT Helpdesk Portal JavaScript loaded successfully."
    );

});
