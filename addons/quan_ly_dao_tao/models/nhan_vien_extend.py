from odoo import models, fields


class NhanVien(models.Model):
    _inherit = "nhan_vien"

    dang_ky_dao_tao_ids = fields.One2many(
        'dao_tao_dang_ky',
        'nhan_vien_id',
        string="Đăng ký đào tạo"
    )

    chung_chi_ids = fields.One2many(
        'dao_tao_chung_chi',
        'nhan_vien_id',
        string="Chứng chỉ"
    )

    so_khoa_hoc = fields.Integer(
        string="Số khóa học",
        compute="_compute_so_khoa_hoc"
    )

    so_chung_chi = fields.Integer(
        string="Số chứng chỉ",
        compute="_compute_so_chung_chi"
    )

    def _compute_so_khoa_hoc(self):
        for record in self:
            record.so_khoa_hoc = len(record.dang_ky_dao_tao_ids)

    def _compute_so_chung_chi(self):
        for record in self:
            record.so_chung_chi = len(record.chung_chi_ids)
