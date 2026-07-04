# -*- coding: utf-8 -*-
from odoo import fields, models, api
from odoo.exceptions import ValidationError


class DaoTaoDangKy(models.Model):
    _name = 'dao.tao.dang.ky'
    _description = 'Đăng ký đào tạo'
    _order = 'ngay_dang_ky desc'
    
    nhan_vien_id = fields.Many2one('nhan.su.nhan.vien', string='Nhân viên', required=True)
    khoa_hoc_id = fields.Many2one('dao.tao.khoa.hoc', string='Khóa học', required=True)
    
    ngay_dang_ky = fields.Date(string='Ngày đăng ký', default=fields.Date.today, required=True)
    ngay_hoan_thanh = fields.Date(string='Ngày hoàn thành')
    
    trang_thai = fields.Selection([
        ('draft', 'Nháp'),
        ('confirmed', 'Xác nhận'),
        ('in_progress', 'Đang học'),
        ('completed', 'Hoàn thành'),
        ('cancel', 'Hủy')
    ], string='Trạng thái', default='draft', required=True)
    
    diem_so = fields.Float(string='Điểm số', digits=(4, 2))
    ket_qua = fields.Selection([
        ('pass', 'Đạt'),
        ('fail', 'Không đạt'),
        ('none', 'Chưa có')
    ], string='Kết quả', default='none')
    
    ghi_chu = fields.Text(string='Ghi chú')
    
    chung_chi_id = fields.Many2one('dao.tao.chung.chi', string='Chứng chỉ')
    
    @api.constrains('nhan_vien_id', 'khoa_hoc_id')
    def _check_trung_dang_ky(self):
        for record in self:
            if record.trang_thai != 'cancel':
                existing = self.search([
                    ('nhan_vien_id', '=', record.nhan_vien_id.id),
                    ('khoa_hoc_id', '=', record.khoa_hoc_id.id),
                    ('trang_thai', '!=', 'cancel'),
                    ('id', '!=', record.id)
                ])
                if existing:
                    raise ValidationError('Nhân viên này đã đăng ký khóa học này!')
    
    def action_confirm(self):
        self.trang_thai = 'confirmed'
        # Cập nhật số lượng đã đăng ký của khóa học
        self.khoa_hoc_id._compute_so_luong_da_dang_ky()
    
    def action_in_progress(self):
        self.trang_thai = 'in_progress'
    
    def action_complete(self):
        self.trang_thai = 'completed'
        self.ngay_hoan_thanh = fields.Date.today()
        
        # Tạo chứng chỉ nếu đạt
        if self.ket_qua == 'pass':
            self._create_chung_chi()
    
    def action_cancel(self):
        self.trang_thai = 'cancel'
    
    def _create_chung_chi(self):
        """Tạo chứng chỉ khi hoàn thành khóa học"""
        chung_chi = self.env['dao.tao.chung.chi'].create({
            'name': f'CC-{self.khoa_hoc_id.ma_khoa_hoc}-{self.nhan_vien_id.ma_nhan_vien}',
            'nhan_vien_id': self.nhan_vien_id.id,
            'khoa_hoc_id': self.khoa_hoc_id.id,
            'ngay_cap': fields.Date.today(),
            'ngay_het_han': fields.Date.today().replace(year=fields.Date.today().year + 2),
            'diem_so': self.diem_so,
            'trang_thai': 'active'
        })
        self.chung_chi_id = chung_chi.id