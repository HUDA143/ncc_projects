
from odoo import models, fields, api
from odoo.exceptions import UserError


class RcmrReportWizard(models.TransientModel):
    _name = 'rcmr.report.wizard'
    _description = 'RCMR Report Wizard'

    start_date = fields.Date(string='Start Date', required=True)
    end_date = fields.Date(string='End Date', required=True)
    report_type = fields.Selection([
        ('rcmr', 'Resources Conservation Monitoring Register'),
        ('water_consumption', 'Water Consumption'),
        ('electric_bills', 'Electric Bills'),
        ('diesel_consumption', 'Diesel Consumption'),
        ('petrol_consumption', '91-Petrol Consumption'),
        ('95_petrol_consumption', '95-Petrol Consumption'),
        ('oil_consumption', 'Oil Consumption'),
        ('haz_waste', 'Hazardous Waste Disposal'),
        ('gen_waste', 'General Waste Disposal'),
        ('waste_water', 'Waste Water Disposal'),
        ('waste_reuse', 'Waste Reuse'),
        ('waste_recycle', 'Waste Recycle'),
        ('scrap', 'Scrap'),
    ], string='Report Type', required=True, default='rcmr')

    @api.constrains('start_date', 'end_date')
    def _check_dates(self):
        for record in self:
            if record.start_date and record.end_date and record.start_date > record.end_date:
                raise UserError("Start date must be before end date.")

    def generate_xlsx_report(self):
        """Generate XLSX report based on selected criteria"""
        # Map report types to their respective report names
        report_mapping = {
            'rcmr' : 'rcmr.rcmr_xlsx_report',
            'water_consumption': 'rcmr.water_consumption_xlsx_report',
            'diesel_consumption': 'rcmr.diesel_consumption_xlsx_report',
            'electric_bills': 'rcmr.electric_bills_xlsx_report',
            'petrol_consumption': 'rcmr.petrol_consumption_xlsx_report',
            '95_petrol_consumption': 'rcmr.95_petrol_consumption_xlsx_report',
            'oil_consumption': 'rcmr.oil_consumption_xlsx_report',
            'haz_waste': 'rcmr.haz_waste_xlsx_report',
            'gen_waste': 'rcmr.gen_waste_xlsx_report',
            'waste_water': 'rcmr.waste_water_xlsx_report',
            'waste_reuse': 'rcmr.waste_reuse_xlsx_report',
            'waste_recycle': 'rcmr.waste_recycle_xlsx_report',
            'scrap': 'rcmr.scrap_xlsx_report',
        }

        # Check which reports are currently implemented
        implemented_reports = ['rcmr','water_consumption', 'diesel_consumption','electric_bills','petrol_consumption','95_petrol_consumption',
                               'oil_consumption','haz_waste','gen_waste','waste_water','waste_reuse','waste_recycle','scrap']

        if self.report_type not in implemented_reports:
            available_reports = ', '.join([report.replace('_', ' ').title() for report in implemented_reports])
            raise UserError(
                f"Report type '{self.report_type.replace('_', ' ').title()}' is not implemented yet. "
                f"Available reports: {available_reports}"
            )

        report_name = report_mapping.get(self.report_type)
        if not report_name:
            raise UserError(f"Report configuration error for type '{self.report_type}'.")

        return {
            'type': 'ir.actions.report',
            'report_name': report_name,
            'report_type': 'xlsx',
            'data': {
                'start_date': self.start_date.strftime('%Y-%m-%d'),
                'end_date': self.end_date.strftime('%Y-%m-%d'),
                'report_type': self.report_type,
            },
            'context': self.env.context,
        }