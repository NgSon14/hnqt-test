from odoo import models, fields, api
from odoo.exceptions import ValidationError


class DaoTaoDangKy(models.Model):
    _name = "dao_tao_dang_ky"
    _description = "Đăng ký đào tạo"
    _rec_name = "nhan_vien_id"
    _order = "ngay_dang_ky desc"

    ma_dang_ky = fields.Char(
        string="Mã đăng ký",
        readonly=True,
        copy=False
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

    ngay_dang_ky = fields.Date(
        string="Ngày đăng ký",
        default=fields.Date.today
    )

    trang_thai = fields.Selection([
        ('cho_duyet', 'Chờ duyệt'),
        ('da_duyet', 'Đã duyệt'),
        ('dang_hoc', 'Đang học'),
        ('hoan_thanh', 'Hoàn thành'),
        ('huy', 'Hủy')
    ],
        string="Trạng thái",
        default='cho_duyet'
    )

    diem = fields.Float(
        string="Điểm"
    )

    ket_qua = fields.Selection([
        ('dat', 'Đạt'),
        ('khong_dat', 'Không đạt')
    ],
        string="Kết quả",
        compute="_compute_ket_qua",
        store=True
    )

    ghi_chu = fields.Text(
        string="Ghi chú"
    )

    @api.depends('diem')
    def _compute_ket_qua(self):
        for record in self:
            if record.diem >= 5:
                record.ket_qua = 'dat'
            else:
                record.ket_qua = 'khong_dat'

    @api.constrains('nhan_vien_id', 'khoa_hoc_id')
    def _check_duplicate_registration(self):
        for record in self:
            duplicate = self.search([
                ('id', '!=', record.id),
                ('nhan_vien_id', '=', record.nhan_vien_id.id),
                ('khoa_hoc_id', '=', record.khoa_hoc_id.id),
            ], limit=1)

            if duplicate:
                raise ValidationError(
                    "Nhân viên đã đăng ký khóa học này."
                )

    @api.model
    def create(self, vals):

        khoa_hoc = self.env['dao_tao_khoa_hoc'].browse(
            vals['khoa_hoc_id']
        )

        if khoa_hoc.so_luong_dang_ky >= khoa_hoc.so_luong_toi_da:
            raise ValidationError(
                "Khóa học đã đủ số lượng."
            )

        counter = 1
        ma = f"DKDT{counter:04d}"

        while self.search([
            ('ma_dang_ky', '=', ma)
        ], limit=1):

            counter += 1
            ma = f"DKDT{counter:04d}"

        vals['ma_dang_ky'] = ma

        return super().create(vals)

    def action_duyet(self):
        self.write({
            'trang_thai': 'da_duyet'
        })

    def action_bat_dau(self):
        self.write({
            'trang_thai': 'dang_hoc'
        })

    def action_hoan_thanh(self):

        self.write({
            'trang_thai': 'hoan_thanh'
        })

        ChungChi = self.env['dao_tao_chung_chi']

        for record in self:

            if record.ket_qua == 'dat':

                existed = ChungChi.search([
                    ('nhan_vien_id', '=', record.nhan_vien_id.id),
                    ('khoa_hoc_id', '=', record.khoa_hoc_id.id)
                ], limit=1)

                if not existed:

                    ChungChi.create({

                        'ten_chung_chi':
                            record.khoa_hoc_id.ten_khoa_hoc,

                        'nhan_vien_id':
                            record.nhan_vien_id.id,

                        'khoa_hoc_id':
                            record.khoa_hoc_id.id

                    })

    def action_huy(self):
        self.write({
            'trang_thai': 'huy'
        })
