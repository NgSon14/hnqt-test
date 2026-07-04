from odoo import models, fields, api


class DaoTaoChungChi(models.Model):
    _name = "dao_tao_chung_chi"
    _description = "Chứng chỉ đào tạo"
    _rec_name = "ten_chung_chi"
    _order = "ngay_cap desc"

    ma_chung_chi = fields.Char(
        string="Mã chứng chỉ",
        readonly=True,
        copy=False
    )

    ten_chung_chi = fields.Char(
        string="Tên chứng chỉ",
        required=True
    )

    nhan_vien_id = fields.Many2one(
        'nhan_vien',
        string="Nhân viên",
        required=True
    )

    khoa_hoc_id = fields.Many2one(
        'dao_tao_khoa_hoc',
        string="Khóa học",
        required=True
    )

    ngay_cap = fields.Date(
        string="Ngày cấp",
        default=fields.Date.today
    )

    ngay_het_han = fields.Date(
        string="Ngày hết hạn"
    )

    trang_thai = fields.Selection([
        ('con_hieu_luc', 'Còn hiệu lực'),
        ('het_hieu_luc', 'Hết hiệu lực')
    ],
        string="Trạng thái",
        default='con_hieu_luc'
    )

    ghi_chu = fields.Text(
        string="Ghi chú"
    )

    @api.model
    def create(self, vals):

        counter = 1
        ma = f"CCDT{counter:04d}"

        while self.search([
            ('ma_chung_chi', '=', ma)
        ], limit=1):

            counter += 1
            ma = f"CCDT{counter:04d}"

        vals['ma_chung_chi'] = ma

        return super().create(vals)
