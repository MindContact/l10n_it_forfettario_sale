# Sicurezza

## Versioni supportate

Riceve correzioni di sicurezza l'ultima versione pubblicata della serie Odoo 18.0 (`18.0.1.x`).

## Segnalare una vulnerabilità

Non aprire una issue pubblica. Usa la segnalazione privata di GitHub: scheda **Security** del repository → **Report a vulnerability**.

Indica versione di Odoo e del modulo, i passi per riprodurre il problema e l'impatto che ti aspetti. Usa dati inventati: niente nomi di clienti, partite IVA o importi reali.

Riceverai una risposta appena possibile; la correzione viene pubblicata con una nuova versione e annotata nel [CHANGELOG](CHANGELOG.md) alla voce *Security*.

## Cosa rientra

Il modulo gira dentro Odoo e ne usa permessi e regole di accesso. Rientrano, per esempio: dati fiscali di un'azienda visibili a un'altra, operazioni eseguibili senza il gruppo richiesto, file caricati che vengono trattati in modo non sicuro. Errori di calcolo fiscale non sono vulnerabilità: vanno nelle issue normali.
