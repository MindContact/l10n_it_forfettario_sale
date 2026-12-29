# -*- coding: utf-8 -*-

from datetime import timedelta

from odoo import models, fields, _

# Termine di pagamento di ripiego quando l'ordine non ne ha uno
DEFAULT_PAYMENT_TERM_DAYS = 30


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    l10n_it_forfettario_expected_revenue_id = fields.Many2one(
        'l10n_it_forfettario.expected.revenue', string="Lavoro da Fatturare",
        readonly=True, copy=False,
        help="Entrata prevista generata alla conferma dell'ordine.")

    def _l10n_it_forfettario_payment_term_days(self):
        """Giorni di dilazione dell'ordine, per stimare la data di incasso."""
        self.ensure_one()
        lines = self.payment_term_id.line_ids
        if not lines:
            return DEFAULT_PAYMENT_TERM_DAYS
        return max(lines.mapped('nb_days') or [DEFAULT_PAYMENT_TERM_DAYS])

    def _l10n_it_forfettario_expected_revenue_vals(self):
        self.ensure_one()
        days = self._l10n_it_forfettario_payment_term_days()
        date_invoice = (self.commitment_date.date() if self.commitment_date
                        else fields.Date.context_today(self))
        return {
            'name': _("Ordine %s") % self.name,
            'company_id': self.company_id.id,
            'partner_id': self.partner_id.id,
            # Imponibile: in regime forfettario non ci sono imposte da scorporare
            'amount': self.amount_untaxed,
            'probability': 100.0,
            'date_expected_invoice': date_invoice,
            'payment_term_days': days,
            'date_expected_payment': date_invoice + timedelta(days=days),
            'state': 'confirmed',
            'note': _("Generato automaticamente dall'ordine di vendita %s.") % self.name,
        }

    def action_confirm(self):
        res = super().action_confirm()
        # sudo: salespeople confirm orders without accounting rights; the forecast
        # is created from the order itself, in the order's company
        Expected = self.env['l10n_it_forfettario.expected.revenue'].sudo()
        for order in self.sudo():
            if order.l10n_it_forfettario_expected_revenue_id:
                continue
            if not order.company_id.l10n_it_is_forfettario or not order.amount_untaxed:
                continue
            expected = Expected.create(order._l10n_it_forfettario_expected_revenue_vals())
            order.l10n_it_forfettario_expected_revenue_id = expected
        return res

    def _create_invoices(self, grouped=False, final=False, date=None):
        moves = super()._create_invoices(grouped=grouped, final=final, date=date)
        # Fatturato l'ordine, il lavoro previsto esce dalle previsioni: niente doppi conteggi
        for order in self.sudo():
            expected = order.l10n_it_forfettario_expected_revenue_id
            if not expected or expected.state in ('invoiced', 'cancelled'):
                continue
            invoice = moves.filtered(lambda m: order in m.line_ids.sale_line_ids.order_id)[:1]
            expected.write({
                'state': 'invoiced',
                'invoice_id': invoice.id if invoice else False,
            })
        return moves

    def _action_cancel(self):
        res = super()._action_cancel()
        for order in self.sudo():
            expected = order.l10n_it_forfettario_expected_revenue_id
            if expected and expected.state not in ('invoiced', 'cancelled'):
                expected.action_cancel()
        return res

    def action_open_expected_revenue(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _("Lavoro da Fatturare"),
            'res_model': 'l10n_it_forfettario.expected.revenue',
            'res_id': self.l10n_it_forfettario_expected_revenue_id.id,
            'view_mode': 'form',
            'target': 'current',
        }
