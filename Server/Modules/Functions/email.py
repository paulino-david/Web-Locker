
from email.message import EmailMessage
import os, smtplib

def enviar_codigo_verificacion(nombre,to,codigo):
    remitente = os.getenv("FROM_EMAIL")
    passwd = os.getenv("TOKEN_EMAIL")
    try:
        msg = EmailMessage()
        msg["Subject"] = "Código de verificación"
        msg["From"] = remitente
        msg["To"] = to

        html = """
        <!DOCTYPE html>
        <html lang="es">
        <body style="margin:0; padding:0; background-color:#f4f5f7; font-family:Arial, Helvetica, sans-serif;">
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0">
            <tr>
                <td align="center" style="padding:32px 16px;">
                <table role="presentation" width="480" cellpadding="0" cellspacing="0"
                        style="background-color:#ffffff; border-radius:8px; padding:32px;">
                    <tr>
                    <td style="font-size:22px; font-weight:bold; color:#1f2937;">
                        WEB-LOCKER
                    </td>
                    </tr>
                    <tr>
                    <td style="padding-top:16px; font-size:16px; color:#374151;">
                        Hola, {nombre} usa el siguiente código para verificar tu identidad:
                    </td>
                    </tr>
                    <tr>
                    <td align="center" style="padding:24px 0;">
                        <span style="display:inline-block; font-size:32px; font-weight:bold;
                                    letter-spacing:8px; color:#1a73e8; background-color:#eef4ff;
                                    padding:16px 24px; border-radius:6px;">
                        {codigo}
                        </span>
                    </td>
                    </tr>
                    <tr>
                    <td style="font-size:14px; color:#6b7280; line-height:1.5;">
                        Este código caduca en 2 minutos. Si no solicitaste este código,
                        puedes ignorar este correo; tu cuenta seguirá segura.
                    </td>
                    </tr>
                    <tr>
                    <td style="padding-top:24px; font-size:12px; color:#9ca3af;">
                        No compartas este código con nadie, ni siquiera con el equipo de Web-locker.
                    </td>
                    </tr>
                </table>
                </td>
            </tr>
            </table>
        </body>
        </html>
        """.format(nombre=nombre,codigo=codigo)


        msg.add_alternative(html,subtype="html")

        with smtplib.SMTP("smtp.gmail.com", 587) as servidor:
            #servidor.set_debuglevel(1)
            servidor.starttls()
            servidor.login(remitente,passwd)
            servidor.send_message(msg)



    except:
        print("Error al enviar el correo")        

