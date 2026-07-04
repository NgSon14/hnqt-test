# -*- coding: utf-8 -*-
from odoo import fields, models, api
from odoo.exceptions import ValidationError


class DaoTaoKhoaHoc(models.Model):
    _name = 'dao.tao.khoa.hoc'
    _description = 'Khóa học đào tạo'
    _order = 'ngay_bat_dau desc, name'

    name = fields.Char(string='Tên khóa học', required=True)
    ma_khoa_hoc = fields.Char(string='Mã khóa học', required=True, copy=False)
    mo_ta = fields.Text(string='Mô tả')
    
    ngay_bat_dau = fields.Date(string='Ngày bắt đầu', required=True)
    ngay_ket_thuc = fields.Date(string='Ngày kết thúc', required=True)
    
    so_luong_hoc_vien = fields.Integer(string='Số lượng học viên tối đa', default=20)
    so_luong_da_dang_ky = fields.Integer(
        string='Đã đăng ký', 
        compute='_compute_so_luong_da_dang_ky',
        store=True
    )
    
    trang_thai = fields.Selection([
        ('draft', 'Nháp'),
        ('open', 'Đang mở'),
        ('done', 'Đã kết thúc'),
        ('cancel', 'Hủy')
    ], string='Trạng thái', default='draft', required=True)
    
    dang_ky_ids = fields.One2many('dao.tao.dang.ky', 'khoa_hoc_id', string='Đăng ký')
    
    @api.depends('dang_ky_ids')
    def _compute_so_luong_da_dang_ky(self):
        for record in self:
            record.so_luong_da_dang_ky = len(record.dang_ky_ids.filtered(lambda x: x.trang_thai == 'confirmed'))
    
    @api.constrains('ngay_bat_dau', 'ngay_ket_thuc')
    def _check_ngay_thang(self):
        for record in self:
            if record.ngay_bat_dau and record.ngay_ket_thuc:
                if record.ngay_bat_dau > record.ngay_ket_thuc:
                    raise ValidationError('Ngày bắt đầu không thể lớn hơn ngày kết thúc!')
    
    @api.constrains('so_luong_da_dang_ky', 'so_luong_hoc_vien')
    def _check_so_luong(self):
        for record in self:
            if record.so_luong_da_dang_ky > record.so_luong_hoc_vien:
                raise ValidationError('Số lượng đã đăng ký không thể vượt quá số lượng học viên tối đa!')
    
    def action_open(self):
        self.trang_thai = 'open'
    
    def action_done(self):
        self.trang_thai = 'done'
    
    def action_cancel(self):
        self.trang_thai = 'cancel'
    
    def action_draft(self):
        self.trang_thai = 'draft'