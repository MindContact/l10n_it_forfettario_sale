# -*- coding: utf-8 -*-

from odoo.tests import new_test_user, tagged

from odoo.addons.l10n_it_forfettario.tests.common import ForfettarioCommon


@tagged('post_install', '-at_install')
class TestSaleBridge(ForfettarioCommon):
    """Ponte ordini → lavori previsti: l'invariante è il non doppio conteggio."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.payment_term = cls.env['account.payment.term'].create({
            'name': 'Test 60 giorni',
            'company_id': cls.company.id,
            'line_ids': [(0, 0, {
                'value': 'percent',
                'value_amount': 100.0,
                'nb_days': 60,
            })],
        })

    def _order(self, amount=1000.0, payment_term=None):
        return self.env['sale.order'].create({
            'partner_id': self.partner_a.id,
            'company_id': self.company.id,
            'payment_term_id': payment_term.id if payment_term else False,
            'order_line': [(0, 0, {
                'product_id': self.product_a.id,
                'product_uom_qty': 1.0,
                'price_unit': amount,
                'tax_id': [(5, 0, 0)],
            })],
        })

    def test_conferma_crea_il_lavoro_previsto(self):
        order = self._order()
        order.action_confirm()

        expected = order.l10n_it_forfettario_expected_revenue_id
        self.assertTrue(expected)
        self.assertEqual(expected.state, 'confirmed')
        self.assertAlmostEqual(expected.amount, 1000.0, 2)
        self.assertEqual(expected.partner_id, self.partner_a)
        self.assertEqual(expected.probability, 100.0,
                         "un ordine confermato è un impegno, non un'ipotesi")

    def test_data_di_incasso_dai_termini_di_pagamento(self):
        order = self._order(payment_term=self.payment_term)
        order.action_confirm()
        expected = order.l10n_it_forfettario_expected_revenue_id
        self.assertEqual(expected.payment_term_days, 60)
        self.assertEqual(
            (expected.date_expected_payment - expected.date_expected_invoice).days, 60)

    def test_termine_di_ripiego_a_30_giorni(self):
        order = self._order()
        order.action_confirm()
        expected = order.l10n_it_forfettario_expected_revenue_id
        self.assertEqual(expected.payment_term_days, 30)

    def test_nessun_lavoro_fuori_dal_regime(self):
        self.company.l10n_it_is_forfettario = False
        order = self._order()
        order.action_confirm()
        self.assertFalse(order.l10n_it_forfettario_expected_revenue_id)

    def test_conferma_ripetuta_non_duplica(self):
        # Odoo 18 vieta di riconfermare un ordine già in stato 'sale': il rischio di
        # duplicato nasce quando l'ordine torna in bozza e viene riconfermato. La
        # guardia su l10n_it_forfettario_expected_revenue_id deve riusare lo stesso
        # lavoro invece di crearne un secondo.
        order = self._order()
        order.action_confirm()
        expected = order.l10n_it_forfettario_expected_revenue_id
        order._action_cancel()
        order.action_draft()
        order.action_confirm()
        self.assertEqual(order.l10n_it_forfettario_expected_revenue_id, expected)

    def test_fatturazione_chiude_il_lavoro(self):
        order = self._order()
        order.action_confirm()
        expected = order.l10n_it_forfettario_expected_revenue_id

        order.order_line.qty_delivered = 1.0
        invoices = order._create_invoices()

        self.assertEqual(expected.state, 'invoiced')
        self.assertEqual(expected.invoice_id, invoices[:1])

    def test_niente_doppio_conteggio_dopo_la_fattura(self):
        """Il ricavo deve stare o nelle previsioni o nel fatturato, mai in entrambi."""
        order = self._order()
        order.action_confirm()
        expected = order.l10n_it_forfettario_expected_revenue_id
        year = expected.date_expected_payment.year

        forecast = self.company._l10n_it_forfettario_forecast_revenue(year)
        self.assertAlmostEqual(forecast['unbilled_weighted'], 1000.0, 2)

        order.order_line.qty_delivered = 1.0
        order._create_invoices()

        forecast = self.company._l10n_it_forfettario_forecast_revenue(year)
        self.assertAlmostEqual(forecast['unbilled_weighted'], 0.0, 2)

    def test_annullamento_annulla_il_lavoro(self):
        order = self._order()
        order.action_confirm()
        expected = order.l10n_it_forfettario_expected_revenue_id
        order._action_cancel()
        self.assertEqual(expected.state, 'cancelled')

    def test_lavoro_fatturato_non_viene_annullato(self):
        order = self._order()
        order.action_confirm()
        expected = order.l10n_it_forfettario_expected_revenue_id
        order.order_line.qty_delivered = 1.0
        order._create_invoices()
        order._action_cancel()
        self.assertEqual(expected.state, 'invoiced',
                         "annullare l'ordine non deve riaprire un lavoro fatturato")

    def test_venditore_senza_permessi_contabili(self):
        salesman = new_test_user(
            self.env, 'venditore', groups='sales_team.group_sale_salesman',
            company_id=self.company.id, company_ids=[(6, 0, self.company.ids)])
        order = self._order()
        # "own documents only": the salesperson works on their own order
        order.user_id = salesman
        order = order.with_user(salesman)
        order.action_confirm()
        expected = order.sudo().l10n_it_forfettario_expected_revenue_id
        self.assertEqual(expected.state, 'confirmed')
        self.assertEqual(expected.company_id, self.company)

        order._action_cancel()
        self.assertEqual(expected.state, 'cancelled')
