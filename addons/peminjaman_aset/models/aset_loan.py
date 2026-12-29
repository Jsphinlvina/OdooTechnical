from odoo import fields, models


class AsetLoan(models.Model):
    _name = "aset.loan"
    _description = "Peminjaman Aset"
    _rec_name = "asset_id"

    asset_id = fields.Many2one("aset.item", string="Aset", required=True)
    user_id = fields.Many2one("res.users", string="Peminjaman", required=True)
    date_start = fields.Date(string="Tanggal Pinjam", required=True, default=fields.Date.today)
    date_end = fields.Date(string="Rencana Kembali")