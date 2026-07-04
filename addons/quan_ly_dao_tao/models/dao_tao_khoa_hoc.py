from odoo import models, fields, api


class DaoTaoKhoaHoc(models.Model):
    _name = "dao_tao_khoa_hoc"
    _description = "Quản lý khóa học"
    _rec_name = "ten_khoa_hoc"
    _order = "ngay_bat_dau desc"

    ma_khoa_hoc = fields.Char(
        string="Mã khóa học",
        readonly=True,
        copy=False
    )

    ten_khoa_hoc = fields.Char(
        string="Tên khóa học",
        required=True
    )

    mo_ta = fields.Text(
        string="Mô tả"
    )

    ngay_bat_dau = fields.Date(
        string="Ngày bắt đầu",
        required=True
    )

    ngay_ket_thuc = fields.Date(
        string="Ngày kết thúc",
        required=True
    )

    giang_vien = fields.Char(
        string="Giảng viên"
    )

    dia_diem = fields.Char(
        string="Địa điểm"
    )

    so_luong_toi_da = fields.Integer(
        string="Số lượng tối đa",
        default=30
    )

    # Đổi từ trang_thai -> state
    state = fields.Selection(
        [
            ('sap_dien_ra', 'Sắp diễn ra'),
            ('dang_dien_ra', 'Đang diễn ra'),
            ('hoan_thanh', 'Hoàn thành'),
            ('huy', 'Hủy')
        ],
        string="Trạng thái",
        default="sap_dien_ra"
    )

    dang_ky_ids = fields.One2many(
        'dao_tao_dang_ky',
        'khoa_hoc_id',
        string="Danh sách đăng ký"
    )

    so_luong_dang_ky = fields.Integer(
        string="Số người đăng ký",
        compute="_compute_so_luong_dang_ky",
        store=True
    )

    @api.depends('dang_ky_ids')
    def _compute_so_luong_dang_ky(self):
        for record in self:
            record.so_luong_dang_ky = len(record.dang_ky_ids)

    @api.model
    def create(self, vals):
        counter = 1
        ma = f"KHDT{counter:04d}"

        while self.search([
            ('ma_khoa_hoc', '=', ma)
        ], limit=1):
            counter += 1
            ma = f"KHDT{counter:04d}"

        vals['ma_khoa_hoc'] = ma

        return super().create(vals)

    def action_bat_dau(self):
        self.write({
            'state': 'dang_dien_ra'
        })

    def action_hoan_thanh(self):
        self.write({
            'state': 'hoan_thanh'
        })

    def action_huy(self):
        self.write({
            'state': 'huy'
        })
