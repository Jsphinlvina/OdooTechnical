from odoo import api, fields, models
from odoo.exceptions import ValidationError

class AsetLoan(models.Model):
    _name = "aset.loan"
    _description = "Peminjaman Aset"
    _rec_name = "asset_id"

    asset_id = fields.Many2one("aset.item", string="Aset", required=True)
    user_id = fields.Many2one("res.users", string="Peminjaman", required=True)
    date_start = fields.Date(string="Tanggal Pinjam", required=True, default=fields.Date.today)
    date_end = fields.Date(string="Rencana Kembali", required=True)
    duration = fields.Integer(string="Lama (hari)", compute="_compute_duration", store=True)

    @api.depends("date_start", "date_end")
    def _compute_duration(self):
      for loan in self:
        if loan.date_start and loan.date_end:
          loan.duration = (loan.date_end - loan.date_start).days + 1
        else:
          loan.duration = 0

    @api.constrains("asset_id", "date_start", "date_end")
    def _check_tanggal(self):
        for loan in self:
            if loan.date_end < loan.date_start:
                raise ValidationError("Tanggal kembali tidak boleh sebelum tanggal pinjam.")

            bentrok = self.search_count([
                ("id", "!=", loan.id),
                ("asset_id", "=", loan.asset_id.id),
                ("date_start", "<=", loan.date_end),
                ("date_end", ">=", loan.date_start),
            ])
            if bentrok:
                raise ValidationError("Aset ini sudah dipinjam pada tanggal tersebut.")