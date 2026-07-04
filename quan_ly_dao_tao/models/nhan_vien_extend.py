# -*- coding: utf-8 -*-
from odoo import fields, models


class NhanVienExtend(models.Model):
    _inherit = 'nhan.su.nhan.vien'
    
    # Thêm các field liên quan đến đào tạo
    so_luong_khoa_hoc_da_hoan_thanh = fields.Integer(
        string='Số khóa học đã hoàn thành',
        compute='_compute_so_luong_khoa_hoc'
    )
    
    so_luong_khoa_hoc_dang_hoc = fields.Integer(
        string='Số khóa học đang học',
        compute='_compute_so_luong_khoa_hoc'
    )
    
    so_luong_chung_chi = fields.Integer(
        string='Số chứng chỉ',
        compute='_compute_so_luong_chung_chi'
    )
    
    # Quan hệ
    dang_ky_ids = fields.One2many('dao.tao.dang.ky', 'nhan_vien_id', string='Đăng ký đào tạo')
    chung_chi_ids = fields.One2many('dao.tao.chung.chi', 'nhan_vien_id', string='Chứng chỉ')
    
    def _compute_so_luong_khoa_hoc(self):
        for record in self:
            record.so_luong_khoa_hoc_da_hoan_thanh = len(
                record.dang_ky_ids.filtered(lambda x: x.trang_thai == 'completed')
            )
            record.so_luong_khoa_hoc_dang_hoc = len(
                record.dang_ky_ids.filtered(lambda x: x.trang_thai in ['confirmed', 'in_progress'])
            )
    
    def _compute_so_luong_chung_chi(self):
        for record in self:
            record.so_luong_chung_chi = len(
                record.chung_chi_ids.filtered(lambda x: x.trang_thai == 'active')
            )