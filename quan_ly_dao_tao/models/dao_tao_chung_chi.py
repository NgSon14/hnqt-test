# -*- coding: utf-8 -*-
from odoo import fields, models, api
from odoo.exceptions import ValidationError


class DaoTaoChungChi(models.Model):
    _name = 'dao.tao.chung.chi'
    _description = 'Chứng chỉ đào tạo'
    _order = 'ngay_cap desc'
    
    name = fields.Char(string='Mã chứng chỉ', required=True, copy=False)
    nhan_vien_id = fields.Many2one('nhan.su.nhan.vien', string='Nhân viên', required=True)
    khoa_hoc_id = fields.Many2one('dao.tao.khoa.hoc', string='Khóa học', required=True)
    
    ngay_cap = fields.Date(string='Ngày cấp', required=True)
    ngay_het_han = fields.Date(string='Ngày hết hạn')
    
    diem_so = fields.Float(string='Điểm số', digits=(4, 2))
    
    trang_thai = fields.Selection([
        ('active', 'Hiệu lực'),
        ('expired', 'Hết hạn'),
        ('revoked', 'Thu hồi')
    ], string='Trạng thái', default='active')
    
    ghi_chu = fields.Text(string='Ghi chú')
    
    @api.constrains('ngay_cap', 'ngay_het_han')
    def _check_ngay_thang(self):
        for record in self:
            if record.ngay_cap and record.ngay_het_han:
                if record.ngay_cap > record.ngay_het_han:
                    raise ValidationError('Ngày cấp không thể lớn hơn ngày hết hạn!')
    
    def action_revoke(self):
        self.trang_thai = 'revoked'
    
    def action_check_expired(self):
        """Kiểm tra và cập nhật chứng chỉ hết hạn"""
        today = fields.Date.today()
        expired = self.search([
            ('ngay_het_han', '<', today),
            ('trang_thai', '=', 'active')
        ])
        expired.write({'trang_thai': 'expired'})