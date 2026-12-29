# Italia · Regime Forfettario — Ponte Vendite

Modulo Odoo 18 che collega gli **ordini di vendita** ai **Lavori da Fatturare** di [`l10n_it_forfettario`](https://github.com/MindContact/l10n_it_forfettario).

[![Odoo](https://img.shields.io/badge/Odoo-18.0-purple)](https://www.odoo.com) [![Licenza](https://img.shields.io/badge/licenza-LGPL--3-blue)](https://www.gnu.org/licenses/lgpl-3.0)

> [!WARNING]
> Le previsioni che questo modulo alimenta sono **stime**: il modulo base non sostituisce il commercialista e per la dichiarazione dei redditi valgono solo i suoi dati.

Esiste separato dal modulo base per una ragione precisa: chi emette fatture senza passare dal ciclo attivo non deve installarsi `sale`.

## Cosa fa

| Evento sull'ordine | Effetto sul lavoro previsto |
|---|---|
| **Conferma** | Crea l'entrata prevista: importo imponibile, cliente, data di incasso stimata dai termini di pagamento |
| **Creazione fattura** | Lo porta in stato *Fatturato* e lo collega alla fattura — il Salvadanaio smette di contarlo tra le previsioni e inizia a contarlo tra il fatturato |
| **Annullamento** | Lo annulla, se non è già stato fatturato |

Sull'ordine compare un pulsante che apre il lavoro previsto collegato.

La data di incasso prevista è `data di consegna concordata (o oggi) + giorni del termine di pagamento`; senza termine di pagamento si usano 30 giorni. È una stima modificabile a mano sul lavoro previsto: nel regime forfettario è l'incasso a determinare l'anno d'imposta, quindi vale la pena correggerla quando si sa già che il cliente pagherà tardi.

## Installazione

Serve Odoo 18.0 con `sale` e [`l10n_it_forfettario`](https://github.com/MindContact/l10n_it_forfettario), nella stessa cartella degli addons:

```bash
cd /percorso/dei/tuoi/addons
git clone -b 18.0 https://github.com/MindContact/l10n_it_forfettario.git
git clone -b 18.0 https://github.com/MindContact/l10n_it_forfettario_sale.git
```

Riavvia Odoo e aggiorna la lista delle app. Il modulo è `auto_install`: si installa da solo quando nel database ci sono sia `sale` sia `l10n_it_forfettario`. A mano:

```bash
odoo-bin -d <database> -i l10n_it_forfettario_sale --stop-after-init   # installazione
odoo-bin -d <database> -u l10n_it_forfettario_sale --stop-after-init   # aggiornamento
```

Non c'è nulla da configurare: vale la configurazione del modulo base ([guida all'installazione](https://github.com/MindContact/l10n_it_forfettario/blob/18.0/doc/installazione.md)). Il ponte agisce solo sulle aziende con *Regime Forfettario* attivo.

La disinstallazione toglie il collegamento fra ordini e lavori previsti; i lavori già creati restano nel modulo base.

## Test

```bash
odoo-bin -d <database_di_prova> -i l10n_it_forfettario_sale --test-enable --test-tags /l10n_it_forfettario_sale --stop-after-init
```

10 test: creazione alla conferma, nessun doppione alla riconferma, passaggio a *Fatturato*, annullamento, data di incasso dai termini di pagamento.

## Dipendenze

* **Odoo 18.0**
* `sale`
* `l10n_it_forfettario`

## Limiti noti

* Gli ordini confermati **prima** dell'installazione non generano lavori previsti: vanno inseriti a mano se servono nelle previsioni.
* La probabilità di incasso è fissata al 100%: un ordine confermato è un impegno, non un'ipotesi. Abbassala a mano se il cliente è a rischio.
* Ordini in valuta estera: l'importo viene copiato senza conversione, perché il lavoro previsto usa la valuta aziendale.

## Segnalazioni e contributi

Bug e richieste: [issue su GitHub](https://github.com/MindContact/l10n_it_forfettario_sale/issues), con dati inventati. Vulnerabilità: [SECURITY.md](SECURITY.md). Regole per le modifiche: [CONTRIBUTING.md](CONTRIBUTING.md). Modifiche per versione: [CHANGELOG](CHANGELOG.md).

## Autore e licenza

Sviluppato da [MindContact](https://www.mindcontact.net). Licenza [LGPL-3](LICENSE).
