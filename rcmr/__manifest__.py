# -*- coding: utf-8 -*-
{
    'name': "Resource Conservation Monitoring Register",

    'summary': "Resource Conservation Monitoring Register",

    'description': """
          Resource Conservation Monitoring Register
    """,

    'author': "Huda",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'RCMR',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base','report_xlsx'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/rcmr_water_consumption_views.xml',
        'views/rcmr_electricity_bill_views.xml',
        'views/rcmr_diesel_consumption_views.xml',
        'views/rcmr91_petrol_consumption_views.xml',
        'views/rcmr95_petrol_consumption_views.xml',
        'views/rcmr_oil_consumption_views.xml',
        'views/rcmr_hazard_waste_disposal_views.xml',
        'views/rcmr_general_waste_disposal_views.xml',
        'views/rcmr_waste_water_disposal_views.xml',
        'views/rcmr_waste_reuse_views.xml',
        'views/rcmr_waste_recycle_views.xml',
        'views/rcmr_scrap_views.xml',
        'wizard/rcmr_report_wizard_views.xml',
        'reports/reports.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

