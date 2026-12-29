{
    'name': "Italia - Regime Forfettario (Vendite)",
    'summary': """
        Ponte tra gli ordini di vendita e i lavori da fatturare del Regime Forfettario.
    """,
    'description': """
        Modulo ponte fra `sale` e `l10n_it_forfettario`.

        - Alla conferma di un ordine di vendita crea il corrispondente "Lavoro da
          Fatturare", con data di incasso prevista ricavata dai termini di pagamento.
        - Alla creazione della fattura il lavoro passa a "Fatturato": nessun doppio
          conteggio fra previsione e fatturato nel Salvadanaio.

        Esiste come modulo separato per non aggiungere `sale` alle dipendenze del
        modulo base: chi fattura senza ciclo attivo non ne ha bisogno.
    """,
    'author': "MindContact",
    'maintainer': "MindContact",
    'website': "https://www.mindcontact.net",
    'category': 'Accounting/Localizations',
    'version': '18.0.1.0.0',
    'depends': ['sale', 'l10n_it_forfettario'],
    'data': [
        'views/sale_order_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': True,
    'license': 'LGPL-3',
}
