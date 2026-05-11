import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

def send_email(user_name, agency_name, subject_email, subject_phone_number, body):
    """
    Invia un'email all'agenzia DevQ con i dettagli raccolti dall'agente AI.
    """
    print("\n" + "="*30)
    print("Preparazione invio Email tramite SMTP...")
    
    # Recupera le credenziali dal file .env
    email_mittente = os.getenv("EMAIL_MITTENTE")
    password_mittente = os.getenv("EMAIL_PASSWORD")
    
    # L'email a cui arriveranno i ticket (la tua agenzia)
    email_destinazione = os.getenv("EMAIL_AGENZIA", "supporto@tuaagenzia.com") 
    
    # Server SMTP (esempio con Gmail, cambialo se usi un altro provider)
    smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", 587))

    if not email_mittente or not password_mittente:
        print("Errore: Credenziali SMTP non trovate nel file .env")
        return {"error": "Configurazione email mancante nel server."}

    # 1. Creazione dell'oggetto e del corpo formattato
    oggetto = f"Nuovo Ticket DevQ da: {user_name} - {agency_name}"
    
    corpo_completo = f"""
Hai ricevuto una nuova richiesta di supporto tramite l'Assistente AI.

DETTAGLI CLIENTE:
-----------------
Nome: {user_name}
Agenzia: {agency_name}
Email Cliente: {subject_email}
Telefono: {subject_phone_number}

MESSAGGIO DEL CLIENTE:
----------------------
{body}
"""

    # 2. Costruzione del messaggio MIME
    msg = MIMEMultipart()
    msg['From'] = email_mittente
    msg['To'] = email_destinazione
    msg['Subject'] = oggetto
    msg.attach(MIMEText(corpo_completo, 'plain'))

    # 3. Connessione SMTP e invio
    try:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(email_mittente, password_mittente)
        server.sendmail(email_mittente, email_destinazione, msg.as_string())
        server.quit()
        
        print("Email inviata con successo all'agenzia!")
        print("="*30 + "\n")
        
        return {
            "status": "success",
            "message": "Email inviata con successo al team di DevQ."
        }
        
    except Exception as e:
        print(f"Errore durante l'invio SMTP: {e}")
        print("="*30 + "\n")
        return {
            "error": f"Errore durante l'invio dell'email: {str(e)}"
        }

# Function mapping dictionary aggiornato
FUNCTION_MAP = {
    'send_email': send_email
}