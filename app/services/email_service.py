import os
import smtplib

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv


load_dotenv()


def send_otp_email(to_email, otp, purpose="register"):

    sender_email = os.getenv("MAIL_USERNAME")
    app_password = os.getenv("MAIL_APP_PASSWORD")

    if not sender_email or not app_password:

        return (
            False,
            "MAIL_USERNAME or MAIL_APP_PASSWORD missing in .env"
        )

    if purpose == "forgot_password":

        subject = "VoteHub Password Reset OTP"

        heading = "Reset Your VoteHub Password"

        message_text = (
            "We received a request to reset your VoteHub password. "
            "Use the secure OTP below to continue."
        )

        warning_text = (
            "If you did not request a password reset, "
            "please ignore this email."
        )

        label = "PASSWORD RESET"

    else:

        subject = "VoteHub OTP Verification"

        heading = "Verify Your VoteHub Account"

        message_text = (
            "Use the OTP below to verify your VoteHub account."
        )

        warning_text = (
            "If you did not create this VoteHub account, "
            "please ignore this email."
        )

        label = "EMAIL VERIFICATION"

    html_body = f"""
    <html>
    <body style="
        margin:0;
        padding:0;
        background:#f4f7fb;
        font-family:Arial,sans-serif;
    ">

        <div style="
            padding:40px 15px;
        ">

            <div style="
                max-width:560px;
                margin:0 auto;
                background:#ffffff;
                border-radius:24px;
                overflow:hidden;
                box-shadow:0 18px 45px rgba(15,23,42,0.12);
            ">

                <div style="
                    padding:28px 32px;
                    background:linear-gradient(
                        135deg,
                        #2563eb,
                        #7c3aed
                    );
                    color:#ffffff;
                ">

                    <div style="
                        font-size:12px;
                        font-weight:bold;
                        letter-spacing:1.4px;
                        opacity:.85;
                    ">
                        {label}
                    </div>

                    <h2 style="
                        margin:8px 0 0;
                        font-size:26px;
                    ">
                        {heading}
                    </h2>

                </div>

                <div style="padding:32px;">

                    <p style="
                        color:#334155;
                        font-size:15px;
                    ">
                        Hello,
                    </p>

                    <p style="
                        color:#334155;
                        font-size:15px;
                        line-height:1.7;
                    ">
                        {message_text}
                    </p>

                    <div style="
                        background:#eef4ff;
                        border:1px solid #dbeafe;
                        border-radius:18px;
                        padding:24px;
                        text-align:center;
                        margin:26px 0;
                    ">

                        <div style="
                            color:#64748b;
                            font-size:11px;
                            font-weight:bold;
                            letter-spacing:1px;
                            margin-bottom:10px;
                        ">
                            YOUR SECURE OTP
                        </div>

                        <h1 style="
                            letter-spacing:9px;
                            color:#0f172a;
                            margin:0;
                            font-size:36px;
                        ">
                            {otp}
                        </h1>

                    </div>

                    <p style="
                        color:#475569;
                        font-size:14px;
                        font-weight:bold;
                    ">
                        This OTP is valid for 10 minutes.
                    </p>

                    <p style="
                        color:#64748b;
                        font-size:13px;
                        line-height:1.6;
                    ">
                        {warning_text}
                    </p>

                    <div style="
                        margin-top:26px;
                        padding-top:20px;
                        border-top:1px solid #e2e8f0;
                        color:#94a3b8;
                        font-size:12px;
                    ">
                        VoteHub - Secure Online Voting System
                    </div>

                </div>

            </div>

        </div>

    </body>
    </html>
    """

    message = MIMEMultipart(
        "alternative"
    )

    message["Subject"] = subject
    message["From"] = sender_email
    message["To"] = to_email

    message.attach(
        MIMEText(
            html_body,
            "html"
        )
    )

    try:

        server = smtplib.SMTP(
            "smtp.gmail.com",
            587,
            timeout=30
        )

        server.ehlo()
        server.starttls()
        server.ehlo()

        server.login(
            sender_email,
            app_password
        )

        server.sendmail(
            sender_email,
            to_email,
            message.as_string()
        )

        server.quit()

        return (
            True,
            "OTP sent successfully"
        )

    except Exception as e:

        return (
            False,
            str(e)
        )
