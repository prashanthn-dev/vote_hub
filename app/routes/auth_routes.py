from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from app.extensions import mysql
from app.utils.security import hash_password, check_password
from app.services.otp_service import save_otp, verify_otp_code
from app.services.email_service import send_otp_email


auth_bp = Blueprint("auth", __name__)


# ============================================================
# HOME
# ============================================================

@auth_bp.route("/")
def home():
    return render_template("index.html")


# ============================================================
# REGISTER
# ============================================================

@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not full_name or not email or not password or not confirm_password:
            flash("All required fields must be filled.", "danger")
            return redirect(url_for("auth.register"))

        if password != confirm_password:
            flash("Passwords do not match.", "danger")
            return redirect(url_for("auth.register"))

        cur = mysql.connection.cursor()

        cur.execute(
            "SELECT * FROM users WHERE email=%s",
            (email,)
        )

        existing_user = cur.fetchone()

        if existing_user:
            cur.close()

            flash(
                "Email already registered. Please login.",
                "warning"
            )

            return redirect(url_for("auth.login"))

        hashed_password = hash_password(password)

        cur.execute("""
            INSERT INTO users
            (
                full_name,
                email,
                phone,
                password_hash,
                role,
                status,
                email_verified
            )
            VALUES
            (%s, %s, %s, %s, 'voter', 'pending', 0)
        """, (
            full_name,
            email,
            phone,
            hashed_password
        ))

        mysql.connection.commit()
        cur.close()

        otp = save_otp(
            email,
            "register"
        )

        sent, msg = send_otp_email(
            email,
            otp,
            purpose="register"
        )

        session["pending_email"] = email

        if sent:
            flash(
                "Registration successful. OTP sent to your email.",
                "success"
            )
        else:
            flash(
                f"Email sending failed. Demo OTP: {otp}. Error: {msg}",
                "warning"
            )

        return redirect(
            url_for("auth.verify_otp")
        )

    return render_template(
        "auth/register.html"
    )


# ============================================================
# REGISTRATION OTP VERIFICATION
# ============================================================

@auth_bp.route("/verify-otp", methods=["GET", "POST"])
def verify_otp():

    email = session.get("pending_email")

    if not email:
        flash(
            "No email found for OTP verification.",
            "warning"
        )

        return redirect(
            url_for("auth.register")
        )

    if request.method == "POST":

        otp_code = request.form.get(
            "otp_code",
            ""
        ).strip()

        if len(otp_code) != 6 or not otp_code.isdigit():

            flash(
                "Please enter a valid 6-digit OTP.",
                "danger"
            )

            return redirect(
                url_for("auth.verify_otp")
            )

        is_valid, message = verify_otp_code(
            email,
            otp_code,
            "register"
        )

        if not is_valid:

            flash(
                message,
                "danger"
            )

            return redirect(
                url_for("auth.verify_otp")
            )

        cur = mysql.connection.cursor()

        cur.execute("""
            UPDATE users
            SET
                email_verified=1,
                status='active'
            WHERE email=%s
        """, (email,))

        mysql.connection.commit()
        cur.close()

        session.pop(
            "pending_email",
            None
        )

        flash(
            "Email verified successfully. Please login.",
            "success"
        )

        return redirect(
            url_for("auth.login")
        )

    return render_template(
        "auth/verify_otp.html",
        email=email
    )


# ============================================================
# RESEND REGISTRATION OTP
# ============================================================

@auth_bp.route("/resend-otp")
def resend_otp():

    email = session.get("pending_email")

    if not email:

        flash(
            "No email found for OTP resend.",
            "warning"
        )

        return redirect(
            url_for("auth.register")
        )

    otp = save_otp(
        email,
        "register"
    )

    sent, msg = send_otp_email(
        email,
        otp,
        purpose="register"
    )

    if sent:

        flash(
            "New OTP sent to your email.",
            "info"
        )

    else:

        flash(
            f"Email sending failed. Demo OTP: {otp}. Error: {msg}",
            "warning"
        )

    return redirect(
        url_for("auth.verify_otp")
    )


# ============================================================
# LOGIN
# ============================================================

@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        if not email or not password:

            flash(
                "Please enter your email and password.",
                "danger"
            )

            return redirect(
                url_for("auth.login")
            )

        cur = mysql.connection.cursor()

        cur.execute(
            "SELECT * FROM users WHERE email=%s",
            (email,)
        )

        user = cur.fetchone()
        cur.close()

        if not user:

            flash(
                "Invalid email or password.",
                "danger"
            )

            return redirect(
                url_for("auth.login")
            )

        if not check_password(
            password,
            user["password_hash"]
        ):

            flash(
                "Invalid email or password.",
                "danger"
            )

            return redirect(
                url_for("auth.login")
            )

        if user["email_verified"] == 0:

            session["pending_email"] = user["email"]

            otp = save_otp(
                user["email"],
                "register"
            )

            sent, msg = send_otp_email(
                user["email"],
                otp,
                purpose="register"
            )

            if sent:

                flash(
                    "Please verify your email first. OTP sent to your email.",
                    "warning"
                )

            else:

                flash(
                    f"Please verify your email first. Demo OTP: {otp}. Error: {msg}",
                    "warning"
                )

            return redirect(
                url_for("auth.verify_otp")
            )

        if user["status"] == "blocked":

            flash(
                "Your account is blocked. Contact admin.",
                "danger"
            )

            return redirect(
                url_for("auth.login")
            )

        if user["status"] == "pending":

            flash(
                "Your account is pending verification.",
                "warning"
            )

            return redirect(
                url_for("auth.login")
            )

        session["user_id"] = user["user_id"]
        session["full_name"] = user["full_name"]
        session["email"] = user["email"]
        session["role"] = user["role"]

        flash(
            "Login successful.",
            "success"
        )

        if user["role"] == "admin":
            return redirect(
                url_for("admin.dashboard")
            )

        return redirect(
            url_for("voter.dashboard")
        )

    return render_template(
        "auth/login.html"
    )


# ============================================================
# FORGOT PASSWORD - EMAIL
# ============================================================

@auth_bp.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():

    if request.method == "POST":

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        if not email:

            flash(
                "Please enter your registered email address.",
                "danger"
            )

            return redirect(
                url_for("auth.forgot_password")
            )

        cur = mysql.connection.cursor()

        cur.execute("""
            SELECT
                user_id,
                email,
                status
            FROM users
            WHERE email=%s
            LIMIT 1
        """, (email,))

        user = cur.fetchone()
        cur.close()

        if not user:

            flash(
                "No VoteHub account was found with this email address.",
                "danger"
            )

            return redirect(
                url_for("auth.forgot_password")
            )

        otp = save_otp(
            email,
            "forgot_password"
        )

        sent, msg = send_otp_email(
            email,
            otp,
            purpose="forgot_password"
        )

        session["reset_email"] = email
        session["reset_otp_verified"] = False

        if sent:

            flash(
                "Password reset OTP has been sent to your email.",
                "success"
            )

        else:

            flash(
                f"Email sending failed. Demo OTP: {otp}. Error: {msg}",
                "warning"
            )

        return redirect(
            url_for("auth.forgot_password_otp")
        )

    return render_template(
        "auth/forgot_password.html"
    )


# ============================================================
# VERIFY PASSWORD RESET OTP
# ============================================================

@auth_bp.route(
    "/forgot-password/verify-otp",
    methods=["GET", "POST"]
)
def forgot_password_otp():

    email = session.get("reset_email")

    if not email:

        flash(
            "Please start the password recovery process again.",
            "warning"
        )

        return redirect(
            url_for("auth.forgot_password")
        )

    if session.get("reset_otp_verified"):

        return redirect(
            url_for("auth.reset_password")
        )

    if request.method == "POST":

        otp_code = request.form.get(
            "otp_code",
            ""
        ).strip()

        if len(otp_code) != 6 or not otp_code.isdigit():

            flash(
                "Please enter a valid 6-digit OTP.",
                "danger"
            )

            return redirect(
                url_for("auth.forgot_password_otp")
            )

        is_valid, message = verify_otp_code(
            email,
            otp_code,
            "forgot_password"
        )

        if not is_valid:

            flash(
                message,
                "danger"
            )

            return redirect(
                url_for("auth.forgot_password_otp")
            )

        session["reset_otp_verified"] = True

        flash(
            "OTP verified successfully. Create your new password.",
            "success"
        )

        return redirect(
            url_for("auth.reset_password")
        )

    return render_template(
        "auth/forgot_password_otp.html",
        email=email
    )


# ============================================================
# RESEND PASSWORD RESET OTP
# ============================================================

@auth_bp.route("/forgot-password/resend-otp")
def resend_password_otp():

    email = session.get("reset_email")

    if not email:

        flash(
            "Please enter your email address again.",
            "warning"
        )

        return redirect(
            url_for("auth.forgot_password")
        )

    otp = save_otp(
        email,
        "forgot_password"
    )

    sent, msg = send_otp_email(
        email,
        otp,
        purpose="forgot_password"
    )

    session["reset_otp_verified"] = False

    if sent:

        flash(
            "A new password reset OTP has been sent to your email.",
            "info"
        )

    else:

        flash(
            f"Email sending failed. Demo OTP: {otp}. Error: {msg}",
            "warning"
        )

    return redirect(
        url_for("auth.forgot_password_otp")
    )


# ============================================================
# RESET PASSWORD
# ============================================================

@auth_bp.route("/reset-password", methods=["GET", "POST"])
def reset_password():

    email = session.get("reset_email")

    otp_verified = session.get(
        "reset_otp_verified",
        False
    )

    if not email or not otp_verified:

        flash(
            "Please verify your password reset OTP first.",
            "warning"
        )

        return redirect(
            url_for("auth.forgot_password")
        )

    if request.method == "POST":

        new_password = request.form.get(
            "new_password",
            ""
        )

        confirm_password = request.form.get(
            "confirm_password",
            ""
        )

        if not new_password or not confirm_password:

            flash(
                "Please enter and confirm your new password.",
                "danger"
            )

            return redirect(
                url_for("auth.reset_password")
            )

        if len(new_password) < 8:

            flash(
                "Password must contain at least 8 characters.",
                "danger"
            )

            return redirect(
                url_for("auth.reset_password")
            )

        if new_password != confirm_password:

            flash(
                "New password and confirm password do not match.",
                "danger"
            )

            return redirect(
                url_for("auth.reset_password")
            )

        cur = mysql.connection.cursor()

        cur.execute("""
            SELECT
                user_id,
                password_hash
            FROM users
            WHERE email=%s
            LIMIT 1
        """, (email,))

        user = cur.fetchone()

        if not user:

            cur.close()

            session.pop(
                "reset_email",
                None
            )

            session.pop(
                "reset_otp_verified",
                None
            )

            flash(
                "Account could not be found. Please try again.",
                "danger"
            )

            return redirect(
                url_for("auth.forgot_password")
            )

        try:

            if check_password(
                new_password,
                user["password_hash"]
            ):

                cur.close()

                flash(
                    "New password must be different from your current password.",
                    "warning"
                )

                return redirect(
                    url_for("auth.reset_password")
                )

        except Exception:
            pass

        new_password_hash = hash_password(
            new_password
        )

        cur.execute("""
            UPDATE users
            SET password_hash=%s
            WHERE email=%s
        """, (
            new_password_hash,
            email
        ))

        mysql.connection.commit()
        cur.close()

        session.pop(
            "reset_email",
            None
        )

        session.pop(
            "reset_otp_verified",
            None
        )

        flash(
            "Password changed successfully. Please login using your new password.",
            "success"
        )

        return redirect(
            url_for("auth.login")
        )

    return render_template(
        "auth/reset_password.html",
        email=email
    )


# ============================================================
# LOGOUT
# ============================================================

@auth_bp.route("/logout")
def logout():

    session.clear()

    flash(
        "Logged out successfully.",
        "info"
    )

    return redirect(
        url_for("auth.login")
    )
