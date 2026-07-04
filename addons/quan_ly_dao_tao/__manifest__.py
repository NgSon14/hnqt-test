# -*- coding: utf-8 -*-
{
    'name': 'Quan ly dao tao',
    'version': '15.0.1.0.0',
    'summary': 'Quan ly dao tao nhan vien',

    'description': """
Module quản lý đào tạo nhân viên.

Chức năng:
- Quản lý khóa học
- Đăng ký đào tạo
- Quản lý chứng chỉ
- Liên kết với module Nhân sự
""",

    'author': 'HN-QTDN',
    'category': 'Human Resources',

    'depends': [
        'base',
        'nhan_su',
    ],

    'data': [
        'security/ir.model.access.csv',

        'views/menu.xml',

        'views/dao_tao_khoa_hoc.xml',
        'views/dao_tao_dang_ky.xml',
        'views/dao_tao_chung_chi.xml',
        'views/nhan_vien_extend.xml',
    ],

    'installable': True,
    'application': True,
}
