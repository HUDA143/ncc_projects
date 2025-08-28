from odoo import models
from datetime import datetime


class BaseXlsxReport(models.AbstractModel):
    _name = 'report.base.xlsx.abstract'
    _inherit = 'report.report_xlsx.abstract'
    _description = 'Base XLSX Report'

    def get_workbook_formats(self, workbook):
        """Define common formats for all reports"""
        return {
            'header_format': workbook.add_format({
                'bold': True,
                'font_size': 14,
                'align': 'center',
                'valign': 'vcenter',
                'bg_color': '#4CAF50',
                'font_color': 'white',
                'border': 1
            }),
            'subheader_format': workbook.add_format({
                'bold': True,
                'font_size': 12,
                'align': 'center',
                'valign': 'vcenter',
                'bg_color': '#E8F5E8',
                'border': 1
            }),
            'cell_format': workbook.add_format({
                'align': 'center',
                'valign': 'vcenter',
                'border': 1,
                'font_size': 10
            }),
            'number_format': workbook.add_format({
                'align': 'center',
                'valign': 'vcenter',
                'border': 1,
                'font_size': 10,
                'num_format': '#,##0.00'
            })
        }

    def write_header(self, sheet, formats, title, date_range):
        """Write common header for all reports"""
        sheet.merge_range('A1:H1', 'NCC - Resources Conservation Monitoring Register', formats['header_format'])
        sheet.merge_range('A2:H2', title, formats['header_format'])
        sheet.merge_range('A3:H3', date_range, formats['subheader_format'])