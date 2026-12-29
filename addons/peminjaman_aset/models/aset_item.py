from odoo import fields, models

class AsetItem(models.Model):
    _name = "aset.item"
    _description = "Aset Item"

    name = fields.Char(string="Nama Aset", required=True)
    code = fields.Char(string="Kode", required=True)
    category = fields.Selection(
        [ ("laptop", "Laptop"), ("proyektor", "Proyektor"), ("lainnya", "Lainnya") ],
        string="Kategori",
    )
    condition = fields.Selection(
        [ ("baik", "Baik"), ("rusak", "Rusak") ],
        string="Kondisi",
        default="baik",
    )
    note = fields.Text(string="Catatan")
    
    purchase_date = fields.Date(string="Tanggal Beli")
    price = fields.Float(string="Harga")
    
    loan_ids = fields.One2many("aset.loan", "asset_id", string="Riwayat Peminjaman")