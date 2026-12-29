# Changelog

Tutte le modifiche rilevanti del modulo `l10n_it_forfettario_sale` sono descritte in questo file.

Il formato segue [Keep a Changelog 1.1.0](https://keepachangelog.com/it/1.1.0/). La versione è quella del manifest, `<serie Odoo>.<x.y.z>`: la parte `x.y.z` segue il [Semantic Versioning 2.0.0](https://semver.org/lang/it/spec/v2.0.0.html).

## [Unreleased]

## [18.0.1.0.1] - 2026-12-29

### Fixed

- Un venditore senza permessi di Fatturazione può confermare, fatturare e annullare un ordine in un'azienda forfettaria: prima riceveva un errore di accesso. Il pulsante *Lavoro Previsto* sull'ordine resta riservato a chi ha accesso alla Fatturazione.

## [18.0.1.0.0] - 2026-12-29

Prima versione pubblica. Le funzionalità del modulo:

### Added

- Alla conferma di un ordine di vendita si crea il lavoro previsto, con importo imponibile, cliente e data di incasso stimata dai termini di pagamento.
- Alla fatturazione dell'ordine il lavoro previsto passa a *Fatturato* e si collega alla fattura; all'annullamento dell'ordine si annulla, se non è già fatturato.
- Pulsante sull'ordine che apre il lavoro previsto collegato.
- Installazione automatica quando nel database ci sono sia `sale` sia `l10n_it_forfettario`.
