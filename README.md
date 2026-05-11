# AI Voice Agent

Un assistente vocale AI per il supporto clienti, basato sulle tecnologie di **Deepgram** (per la trascrizione e la sintesi vocale) e **OpenAI** (per la logica e l'elaborazione del linguaggio naturale). L'agente è progettato per interagire verbalmente con gli utenti, fornire informazioni sui servizi dell'agenzia e, all'occorrenza, aprire ticket di supporto inviando email tramite SMTP.

## ✨ Funzionalità Principali

*   **Ascolto in tempo reale (STT)**: Utilizza il modello Deepgram `nova-3` per trascrivere l'audio dell'utente in testo in modo rapido e preciso.
*   **Intelligenza Artificiale**: Sfrutta OpenAI `gpt-4o-mini` per comprendere le richieste dell'utente e generare risposte coerenti, seguendo rigorose linee guida (guardrails) per prevenire allucinazioni e proteggere i dati sensibili.
*   **Sintesi Vocale Naturale (TTS)**: Utilizza Deepgram Aura (modello `aura-2-livia-it`) per rispondere all'utente con una voce naturale e fluida in lingua italiana.
*   **Gestione Ticket (Function Calling)**: L'agente è in grado di raccogliere in autonomia i dettagli dell'utente (nome, agenzia, email, telefono, motivo del contatto) e inviare automaticamente un'email al team di supporto.

## 📋 Prerequisiti

Prima di iniziare, assicurati di avere a disposizione:

*   **Python 3.8+** installato sul tuo sistema.
*   Una chiave API di **Deepgram**.
*   Un account Twilio dotato di un numero di telefono (https://console.twilio.com/us1/develop/phone-numbers/manage/incoming)
*   Un account Twilio configurato con Ngrok (https://developers.deepgram.com/docs/twilio-and-deepgram-voice-agent)
*   Installazione di Ngrok e configurazione del suo token (https://dashboard.ngrok.com/get-started/setup/windows)
*   Un account email con accesso SMTP (es. account Gmail con "Password per le app" abilitata) per l'invio delle comunicazioni.

## 🚀 Installazione

1.  **Clona il repository**:
    ```bash
    git clone <URL_DEL_TUO_REPO>
    cd DeepgramVoiceAgent-main
    ```

2.  **Crea un ambiente virtuale (consigliato)**:
    Questo ti permetterà di mantenere isolate le dipendenze del progetto.
    ```bash
    uv init .
    ```
    Attiva l'ambiente virtuale:
    *   Su **Windows**: `venv\Scripts\activate`
    *   Su **macOS/Linux**: `source venv/bin/activate`

3.  **Installa le dipendenze**:
    Assicurati di installare tutte le librerie necessarie:
    ```bash
    uv add websockets python-dotenv
    ```

4.  **Installazione e configurazione di ngrok e Twilio**:
    Assicurati di installare ngrok per il tuo OS, disponibile al seguente link:

    ```bash
    https://dashboard.ngrok.com/get-started/setup/windows
    ```
    
    Una volta installato, esegui il comando seguente per creare il file contenente i token ngrok.yml:
    (token trovabile nell'indirizzo precedentemente citato)

    ```bash
    ngrok config add-authtoken InsertYourTokenHere
    ```

    **Importante**
    1) Eseguire il seguente comando:
    ```bash
    ngrok http 5000
    ```

    2) Una volta eseguito, comparirà la seguente interfaccia:
    ![alt text](/README/image-1.png)
    Comparirà una Stream URL sotto "Web Interface".
    Essa andrà inserita nello step successivo.

    3) Successivamente bisogna configurare Twilio, in particolare il TwiML Bin che andremo ad utilizzare:
    ```bash
    https://console.twilio.com/us1/develop/twiml-bins/twiml-bins?frameUrl=%2Fconsole%2Ftwiml-bins%2FEHd7b0cea2375ff57d7c2eb7e80cae38ee%3F__override_layout__%3Dembed%26bifrost%3Dtrue%26x-target-region%3Dus1&currentFrameUrl=%2Fconsole%2Ftwiml-bins%2FEHd7b0cea2375ff57d7c2eb7e80cae38ee%3F__override_layout__%3Dembed%26bifrost%3Dtrue%26x-target-region%3Dus1
    ```

    ![alt text](/README/image.png)

    **Attenzione**
    E' importante impostare la Stream Url con il seguente formato:
    wss://yoururlstream/twilio

    Mantenendo:
    1) wss (websocketsecure) al posto di http.
    2) /twilio alla fine dell'Url.
    

5.  **Configura le Variabili d'Ambiente**:
    Crea un file chiamato `.env` nella cartella principale del progetto e compila i campi con le tue credenziali, come richiesto in `email_functions.py`:
    ```env
    # API Keys
    DEEPGRAM_API_KEY=la_tua_chiave_api_deepgram_qui

    # Configurazione Email (SMTP)
    EMAIL_MITTENTE=tua_email@gmail.com
    EMAIL_PASSWORD=tua_password_o_app_password
    EMAIL_AGENZIA=supporto@tuaagenzia.com
    SMTP_SERVER=smtp.gmail.com
    SMTP_PORT=587
    ```

## ⚙️ Configurazione Avanzata

Il file `config.json` è il cuore del comportamento dell'agente. Puoi modificarlo per personalizzare l'esperienza:

*   **`agent.think.prompt`**: Personalizza la personalità, gli obiettivi e i limiti ("guardrails") del tuo assistente vocale.
*   **`agent.think.functions`**: Definisce le azioni esterne che l'AI può intraprendere (come la funzione per l'invio della mail).
*   **`agent.speak` & `agent.listen`**: Ti permette di cambiare i modelli vocali, le lingue e aggiungere parole chiave ("keyterms") per migliorare la comprensione di termini specifici (es. "DevQ").

## 💻 Utilizzo

Per avviare l'assistente vocale, assicurati di aver attivato l'ambiente virtuale e di avere un microfono e degli altoparlanti collegati.

1) Esegui ngrok nel terminale principale come primo script su porta 5000:
```bash
ngrok http 5000
```

2) Apri un altro terminale ed esegui lo script principale:

```bash
uv run .\main.py
```
*(Nota: se il file principale del tuo progetto ha un nome diverso, come `app.py` o `agent.py`, esegui quello al posto di `main.py`).*

Non appena l'agente è pronto e in ascolto, ti accoglierà con il suo messaggio di benvenuto configurato: *"Ciao! Sono l'assistente per il supporto clienti di DevQ. Come posso aiutarti oggi?"*.
Inizia a parlare al microfono in modo naturale per interagire!
