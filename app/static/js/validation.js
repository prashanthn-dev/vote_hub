document.addEventListener("DOMContentLoaded", function () {

    // ========================================================
    // PASSWORD SHOW / HIDE
    // ========================================================

    document.querySelectorAll(".password-toggle").forEach(function (btn) {

        btn.addEventListener("click", function () {

            const targetId = btn.getAttribute("data-target");
            const input = document.getElementById(targetId);
            const icon = btn.querySelector("i");

            if (!input || !icon) {
                return;
            }

            if (input.type === "password") {

                input.type = "text";

                icon.classList.remove("bi-eye-fill");
                icon.classList.add("bi-eye-slash-fill");

            } else {

                input.type = "password";

                icon.classList.remove("bi-eye-slash-fill");
                icon.classList.add("bi-eye-fill");
            }
        });
    });


    // ========================================================
    // RESET PASSWORD FORM VALIDATION
    // ========================================================

    const resetPasswordForm =
        document.getElementById("resetPasswordForm");

    if (resetPasswordForm) {

        resetPasswordForm.addEventListener("submit", function (event) {

            const password =
                document.getElementById("resetPassword");

            const confirmPassword =
                document.getElementById("resetConfirmPassword");

            const passwordError =
                document.getElementById("resetPasswordError");

            const confirmPasswordError =
                document.getElementById("resetConfirmPasswordError");

            let valid = true;

            if (passwordError) {
                passwordError.textContent = "";
            }

            if (confirmPasswordError) {
                confirmPasswordError.textContent = "";
            }

            if (!password || password.value.length < 8) {

                if (passwordError) {
                    passwordError.textContent =
                        "Password must contain at least 8 characters.";
                }

                valid = false;
            }

            if (
                !confirmPassword ||
                confirmPassword.value.trim() === ""
            ) {

                if (confirmPasswordError) {
                    confirmPasswordError.textContent =
                        "Please confirm your new password.";
                }

                valid = false;

            } else if (
                password &&
                confirmPassword.value !== password.value
            ) {

                if (confirmPasswordError) {
                    confirmPasswordError.textContent =
                        "Passwords do not match.";
                }

                valid = false;
            }

            if (!valid) {
                event.preventDefault();
            }
        });
    }


    // ========================================================
    // FORGOT PASSWORD EMAIL VALIDATION
    // ========================================================

    const forgotPasswordForm =
        document.getElementById("forgotPasswordForm");

    if (forgotPasswordForm) {

        forgotPasswordForm.addEventListener("submit", function (event) {

            const email =
                document.getElementById("forgotEmail");

            const error =
                document.getElementById("forgotEmailError");

            if (error) {
                error.textContent = "";
            }

            if (
                !email ||
                !email.value.trim() ||
                !email.checkValidity()
            ) {

                event.preventDefault();

                if (error) {
                    error.textContent =
                        "Please enter a valid registered email address.";
                }
            }
        });
    }


    // ========================================================
    // OTP - NUMBERS ONLY
    // ========================================================

    document.querySelectorAll(".otp-code-input").forEach(function (input) {

        input.addEventListener("input", function () {

            input.value = input.value
                .replace(/\D/g, "")
                .slice(0, 6);
        });
    });

});
