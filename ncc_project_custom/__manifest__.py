# -*- coding: utf-8 -*-
{
    "name": "NCC Project Custom",
    "summary": "NCC Project Custom",
    "version": "17.0.0.0",
    "author": "NCC",
    "website": "",
    "support": "",
    "maintainer":"",
    "depends": ["report_xlsx",
        "project",
    ],
    "data": [
        'security/ir.model.access.csv',
        "views/ncc_project.xml",
        'views/manning_level.xml',
        'views/ncc_proactive_indicators.xml',
        'views/ncc_reactive_indicators.xml',
        'views/ncc_general_status.xml',
        'views/training_certificate.xml',
        'views/ncc_project_dashboard.xml',
        'views/project_remarks.xml',
        'views/menu.xml',
        'reports/ncc_project_report_action.xml',
    ],
'assets': {
        'web.assets_backend': [
            'ncc_project_custom/static/src/xml/ncc_pjt_dashboard_btn.xml',
            'ncc_project_custom/static/src/js/ncc_pjt_dashboard_btn.js',
            ],
        },
    "license": "OPL-1",
}