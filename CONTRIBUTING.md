# Contribuire

Segnalazioni e proposte sono benvenute.

## Segnalare un problema

Apri una [issue](https://github.com/MindContact/l10n_it_forfettario_sale/issues) con versione di Odoo, versione di questo modulo e di `l10n_it_forfettario`, passi per riprodurre, risultato atteso e risultato ottenuto. Usa dati inventati: niente nomi di clienti, partite IVA o importi reali.

Se il problema riguarda calcoli, scadenze o dashboard, la issue va sul [modulo base](https://github.com/MindContact/l10n_it_forfettario/issues): questo modulo collega soltanto gli ordini di vendita ai lavori previsti.

## Proporre una modifica

1. Fai un fork e lavora su un ramo dedicato, partendo da `18.0` (il ramo porta il nome della serie Odoo).
2. Tieni la modifica piccola e con un solo scopo.
3. Aggiungi o aggiorna i test in `tests/`.
4. Aggiorna nella stessa modifica `README.md` e la sezione `[Unreleased]` di `CHANGELOG.md`.
5. Apri una pull request verso `18.0` che spiega cosa cambia per chi usa il modulo.

Sul ramo `18.0` non si scrive direttamente: ogni modifica passa da una pull request, e la suite dei test gira da sola a ogni aggiornamento. La pull request si integra solo con i test verdi.

Le regole del codice sono quelle del modulo base, in [CONTRIBUTING.md](https://github.com/MindContact/l10n_it_forfettario/blob/18.0/CONTRIBUTING.md): identificatori in inglese, testi in italiano dentro `_()`, commit secondo Conventional Commits in inglese.

## Test

```bash
odoo-bin -d <database_di_prova> -i l10n_it_forfettario_sale --test-enable --test-tags /l10n_it_forfettario_sale --stop-after-init
```

La suite deve chiudersi senza fallimenti né errori.

## Versioni

La versione è `<serie Odoo>.<x.y.z>` e la parte `x.y.z` segue il Semantic Versioning. Manifest e `CHANGELOG.md` cambiano insieme, al rilascio: nelle pull request non toccare la versione.

## Licenza

I contributi sono rilasciati con la licenza del modulo, [LGPL-3](LICENSE).
