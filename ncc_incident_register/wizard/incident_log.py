from odoo import models, fields, api
from odoo.exceptions import UserError
from datetime import datetime, timedelta
import io
import base64
from odoo.tools import pycompat


class IncidentLogWizard(models.TransientModel):
    _name = 'incident.log.wizard'
    _description = 'T&D Incident Log Wizard'

    date_from = fields.Date(
        string='From Date',
        required=True
    )
    date_to = fields.Date(
        string='To Date',
        required=True,
    )

    def generate_xlsx_report(self):
        """Generate XLSX report for Investigation Reports"""
        if self.date_from > self.date_to:
            raise UserError("From Date cannot be greater than To Date")

        # Get data based on date range
        domain = [
            ('occurrence_date', '>=', self.date_from),
            ('occurrence_date', '<=', self.date_to)
        ]

        investigation_reports = self.env['investigation.report'].search(domain, order='occurrence_date desc')

        if not investigation_reports:
            raise UserError("No investigation reports found in the selected date range.")

        # Create XLSX report
        return self._generate_investigation_xlsx(investigation_reports)

    def _generate_investigation_xlsx(self, reports):
        """Generate the actual XLSX file"""
        try:
            import xlsxwriter
        except ImportError:
            raise UserError("xlsxwriter module is not installed. Please install it using: pip install xlsxwriter")

        # Create a bytes buffer for the Excel file
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        worksheet = workbook.add_worksheet('T&D Incident Log')

        # Define formats
        header_format = workbook.add_format({
            'bold': True,
            'bg_color': '#90EE90',  # Light green
            'border': 1,
            'align': 'center',
            'valign': 'vcenter',
            'text_wrap': True,
            'font_size': 10
        })

        cell_format = workbook.add_format({
            'border': 1,
            'align': 'left',
            'valign': 'top',
            'text_wrap': True,
            'font_size': 9
        })

        date_format = workbook.add_format({
            'border': 1,
            'align': 'center',
            'valign': 'vcenter',
            'num_format': 'dd/mm/yyyy',
            'font_size': 9
        })

        currency_format = workbook.add_format({
            'border': 1,
            'align': 'right',
            'valign': 'vcenter',
            'num_format': '#,##0.00',
            'font_size': 9
        })

        # Define column headers based on your Excel sheet
        headers = [
            'Involved Person',  # A
            'Nationality',  # B
            'Badge No.',  # C
            'Designation',  # D
            'Company',  # E
            'Project Name',  # F
            'Contract No.',  # G
            'Occurrence date',  # H
            'Incident Classification',  # I
            'Incident Group',  # J
            'Incident Description',  # K
            'Injury type',  # L
            'Total Lost days',  # M
            'NCC Fleet No.',  # N
            'Plate No.',  # O
            'Equipment Name/Model',  # P
            'Immediate Causes',  # Q
            'Root Cause/s',  # R
            'Cost (SAR)',  # S
            'Recommendations/Corrective Action Plan',  # T
            'Status of Recommendations/Corrective Action Plan',  # U
            'Status of Implementation of Recommendations/Corrective Action Plan',  # V
            'HSE Alerts Communication',  # W
            'Incident Review - TAD team',  # X
            'Remarks'  # Y
        ]

        # Set column widths
        column_widths = [15, 12, 10, 15, 12, 20, 15, 12, 15, 12, 25, 12, 10, 12, 12, 20, 25, 25, 12, 30, 25, 30, 15, 20,
                         25]

        for col, width in enumerate(column_widths):
            worksheet.set_column(col, col, width)

        # Write headers
        for col, header in enumerate(headers):
            worksheet.write(0, col, header, header_format)

        # Set header row height
        worksheet.set_row(0, 30)

        # Write data rows
        row = 1
        for report in reports:
            # Get employee data (assuming first employee or main involved person)
            # employee = report.employee_ids[0] if report.employee_ids else False

            # Get machinery/vehicle data
            machinery = report.machinery_ids[0] if report.machinery_ids else False

            # Get recommendations
            recommendations = ', '.join([rec.proposed_action or '' for rec in report.recommendation_ids])
            rec_status = ', '.join([rec.action_influence or '' for rec in report.recommendation_ids])
            impl_status = ', '.join([
                f"Target: {rec.target_date.strftime('%d/%m/%Y') if rec.target_date else 'N/A'}, "
                f"Closure: {rec.closure_date.strftime('%d/%m/%Y') if rec.closure_date else 'Pending'}"
                for rec in report.recommendation_ids
            ])

            # Write data
            col_data = [
                report.name if report else '',  # A - Involved Person
                report.nationality if report else '',  # B - Nationality
                report.badge_no if report else '',  # C - Badge No.
                report.designation if report else '',  # D - Designation
                'NCC',  # E - Company (assuming NCC)
                report.project_name or '',  # F - Project Name
                report.contract_no or '',  # G - Contract No.
                report.occurrence_date,  # H - Occurrence date
                report.incident_classification or '',  # I - Incident Classification
                report.actual_severity or '',  # J - Incident Group (using actual_severity)
                report.event_description or '',  # K - Incident Description
                report.injured_body_parts or '',  # L - Injury type
                report.lost_days or 0,  # M - Total Lost days
                report.ncc_fleet_no or '',  # N - NCC Fleet No.
                report.plate_no or '',  # O - Plate No.
                f"{report.manufacturer or ''} {report.model or ''}".strip(),  # P - Equipment Name/Model
                report.immediate_causes or '',  # Q - Immediate Causes
                report.lesson_learnt or '',  # R - Root Cause/s
                report.cost_sar or 0,  # S - Cost (SAR)
                recommendations,  # T - Recommendations
                rec_status,  # U - Status of Recommendations
                impl_status,  # V - Status of Implementation
                '',  # W - HSE Alerts Communication
                report.hse_ho_review or '',  # X - Incident Review - TAD team
                ''  # Y - Remarks
            ]

            for col, data in enumerate(col_data):
                if col == 7:  # Occurrence date column
                    if isinstance(data, (datetime, type(fields.Date.today()))):
                        worksheet.write_datetime(row, col, data, date_format)
                    else:
                        worksheet.write(row, col, data or '', cell_format)
                elif col in [12, 18]:  # Lost days and Cost columns
                    if isinstance(data, (int, float)):
                        if col == 18:  # Cost column
                            worksheet.write_number(row, col, data, currency_format)
                        else:
                            worksheet.write_number(row, col, data, cell_format)
                    else:
                        worksheet.write(row, col, 0, cell_format)
                else:
                    worksheet.write(row, col, data or '', cell_format)

            # Set row height for better readability
            worksheet.set_row(row, 25)
            row += 1

        # Add filters to the header row
        worksheet.autofilter(0, 0, row - 1, len(headers) - 1)

        # Freeze the header row
        worksheet.freeze_panes(1, 0)

        # Close workbook
        workbook.close()
        output.seek(0)

        # Create attachment
        filename = f"T&D_Incident_Log_{self.date_from.strftime('%Y%m%d')}_{self.date_to.strftime('%Y%m%d')}.xlsx"
        attachment = self.env['ir.attachment'].create({
            'name': filename,
            'type': 'binary',
            'datas': base64.b64encode(output.read()),
            'res_model': 'incident.log.wizard',
            'res_id': self.id,
            'mimetype': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        })

        # Return download action
        return {
            'type': 'ir.actions.act_url',
            'url': f'/web/content/{attachment.id}?download=true',
            'target': 'self',
        }