from odoo import models
from odoo.tools.translate import _
import base64
import io
from bs4 import BeautifulSoup
import html



class NCCProjectXlsxReport(models.AbstractModel):
    _name = 'report.ncc_project.ncc_project_xlsx'
    _inherit = 'report.report_xlsx.abstract'
    _description = 'NCC Project XLSX Report'

    def generate_xlsx_report(self, workbook, data, projects):
        """Generate the main XLSX report"""
        for project in projects:
            # Create worksheet for each project
            sheet_name = f"{project.name[:20]}_{project.pjt_year}" if project.name else f"Project_{project.id}"
            worksheet = workbook.add_worksheet(sheet_name)

            # Define formats
            header_format = workbook.add_format({
                'bold': True,
                'font_size': 12,
                'bg_color': '#BCE4FB',
                'border': 1,
                'align': 'left',
                'valign': 'vcenter',
                'text_wrap': True
            })
            remark_format = workbook.add_format({
                'text_wrap': True,
                'valign': 'top',
                'border': 0,
                'bg_color': '#FFD966',
                'align': 'center',
                'bold': True
            })

            remarks_format = workbook.add_format({
                'text_wrap': True,
                'valign': 'top',
                'border': 1,
                'bg_color': '#FFFFFF',
                'align': 'left'
            })
            manning_format = workbook.add_format({
                'bold': True,
                'align': 'center',
                'valign': 'vcenter',
                'bg_color': '2094D6',  # Light Yellow
                'border': 1
            })

            reactive_format = workbook.add_format({
                'bold': True,
                'align': 'center',
                'valign': 'vcenter',
                'bg_color': 'F57F53',  # Light Orange
                'border': 1
            })

            general_status_format = workbook.add_format({
                'bold': True,
                'align': 'center',
                'valign': 'vcenter',
                'bg_color': '#ACAFAC',  # Light Green
                'border': 1
            })

            training_format = workbook.add_format({
                'bold': True,
                'align': 'center',
                'valign': 'vcenter',
                'bg_color': '#0C970C',  # Light Blue
                'border': 1
            })

            proactive_format = workbook.add_format({
                'bold': True,
                'align': 'center',
                'valign': 'vcenter',
                'bg_color': '#42FA34',  # Light Purple
                'border': 1
            })

            title_format = workbook.add_format({
                'bold': True,
                'font_size': 14,
                'bg_color': '#FFFFFF',
                'border': 1,
                'align': 'left',
                'valign': 'vcenter'
            })

            data_format = workbook.add_format({
                'font_size': 10,
                'border': 1,
                'align': 'left',
                'valign': 'vcenter'
            })

            category_format = workbook.add_format({
                'bold': True,
                'font_size': 11,
                'bg_color': '#DCDBDB',
                'border': 1,
                'align': 'left',
                'valign': 'vcenter'
            })

            # Index format for Manning Levels
            index_format = workbook.add_format({
                'font_size': 10,
                'border': 1,
                'align': 'center',
                'valign': 'vcenter',
                'bg_color': '#E8F4FD'
            })

            # Set column widths to match the Excel file
            worksheet.set_column('A:A', 5)  # Index column
            worksheet.set_column('B:B', 35)  # Description column
            for col in range(2, 14):  # Month columns C-N (Jan-Dec)
                worksheet.set_column(col, col, 10)
            worksheet.set_column('O:O', 12)  # YTD column

            # Write project header
            worksheet.merge_range('B1:O1', f'Project Title: {project.name}', title_format)
            worksheet.write('N1', f'Contract No: {project.contract_no or ""}', title_format)

            # Write month headers
            months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                      'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec', 'YTD']
            worksheet.write('A2', 'INDEX', header_format)
            worksheet.write('B2', 'Month', header_format)
            for i, month in enumerate(months):
                worksheet.write(1, i + 2, month, header_format)

            current_row = 2

            # Manning Levels Section
            if project.manning_level_ids:
                current_row = self._write_manning_levels(worksheet, project, current_row,
                                                         header_format, data_format, manning_format, index_format)

            # Proactive Indicators Section
            if project.proactive_indicators_ids:
                current_row = self._write_proactive_indicators(worksheet, project, current_row,proactive_format,
                                                                data_format, category_format,
                                                               index_format)

            # Reactive Indicators Section (from same proactive_indicators model)
            if project.proactive_indicators_ids:
                current_row = self._write_reactive_indicators(worksheet, project, current_row,
                                                              header_format, data_format, category_format, index_format)

            # Reactive Indicators Section (from reactive_indicators model)
            if project.reactive_indicators_ids:
                current_row = self._write_reactive_incidents(worksheet, project, current_row,
                                                             category_format, data_format, reactive_format, index_format)

            # General Status Section
            if project.general_status_ids:
                current_row = self._write_general_status(worksheet, project, current_row,
                                                         general_status_format, data_format, category_format, index_format)

            # Training & Certification Section
            if project.training_certification_ids:
                current_row = self._write_training_certification(worksheet, project, current_row,
                                                                 training_format, data_format, category_format,
                                                                 index_format)

            # Remarks Section
            if project.pjt_remark_ids:
                current_row = self._write_remarks(worksheet, project, current_row,
                                                  remark_format, remarks_format, category_format, index_format)

    def _write_remarks(self, worksheet, project, start_row, remark_format, remarks_format, category_format,
                       index_format):
        """Write remarks data to worksheet"""
        current_row = start_row + 1  # Add an empty row before remarks

        # Remarks header
        worksheet.merge_range(current_row, 1, current_row, 14, 'REMARKS', remark_format)
        current_row += 1

        # Get remarks data organized by month
        remarks_data = self._organize_remarks_data(project.pjt_remark_ids)

        months = ['January', 'February', 'March', 'April', 'May', 'June',
                  'July', 'August', 'September', 'October', 'November', 'December']

        for month in months:
            month_remarks = remarks_data.get(month, {}).get('remarks', '')
            if month_remarks:
                # Write month + year header
                worksheet.write(current_row, 0, '', index_format)
                worksheet.merge_range(current_row, 1, current_row, 14, f"Remarks-{month} {project.pjt_year or ''}", category_format)
                # worksheet.write(current_row, 1, f"Remarks-{month} {project.pjt_year or ''}", category_format)
                current_row += 1

                # Write remarks content (merge cells for better readability)
                worksheet.merge_range(
                    current_row, 1, current_row, 14,  # Merge columns B to O
                    month_remarks,
                    remarks_format
                )
                current_row += 1

        return current_row + 1

    def _clean_html_text(self, html_text):
        """Convert HTML to plain text with line breaks."""
        if not html_text:
            return ''
        # Decode HTML entities like &nbsp;
        decoded = html.unescape(html_text)
        # Parse HTML and extract text with proper newlines
        soup = BeautifulSoup(decoded, 'html.parser')
        # Replace <br> and <p> with newline for better paragraph formatting
        for br in soup.find_all("br"):
            br.replace_with("\n")
        for p in soup.find_all("p"):
            p.insert_after("\n")
        # Get clean text and remove excessive blank lines
        text = soup.get_text()
        text = "\n".join(line.strip() for line in text.splitlines() if line.strip())
        return text

    def _organize_remarks_data(self, remarks_records):
        """Organize remarks data by month (HTML cleaned)."""
        data = {}
        for record in remarks_records:
            if record.month_sel:
                if record.month_sel not in data:
                    data[record.month_sel] = {'remarks': ''}

                clean_text = self._clean_html_text(record.remarks)
                if data[record.month_sel]['remarks']:
                    data[record.month_sel]['remarks'] += '\n'
                data[record.month_sel]['remarks'] += clean_text
        return data

    def _write_manning_levels(self, worksheet, project, start_row, header_format, data_format, manning_format,
                              index_format):
        """Write manning levels data to worksheet"""
        current_row = start_row

        # Manning levels header
        worksheet.merge_range(current_row, 1, current_row, 14, 'MANNING LEVELS', manning_format)
        current_row += 1

        # Get manning level data organized by month
        manning_data = self._organize_manning_data(project.manning_level_ids)

        # Manning level categories with index - exactly matching the Excel structure
        manning_categories = [
            (1, [
                ('manhours_total', 'Manhours - Total'),
                ('manpower_total', 'Manpower - Total'),
                ('manhours_ncc', 'Manhours - NCC'),
                ('manpower_ncc', 'Manpower - NCC'),
                ('manhours_subcon', 'Manhours - Subcon'),
                ('manpower_subcon', 'Manpower - Subcon'),
            ]),
            (2, [
                ('total_managers_site', 'Total number of Managers on site'),
            ]),
            (3, [
                ('total_engineers_site', 'Total number of Engineers  on site'),
            ]),
            (4, [
                ('total_supervisors_site', 'Total number of Supervisors on site'),
            ]),
            (5, [
                ('total_hse_staff_site', 'Total number of HSE Staff on site'),
                ('ncc_hse_staff', 'NCC HSE Staff'),
                ('ncc_hired_hse_staff', 'NCC Hired HSE Staff'),
                ('subcon_hse_staff', 'Subcon HSE Staff'),
            ]),
        ]

        for index, fields in manning_categories:
            for i, (field, label) in enumerate(fields):
                # Write index number only for the first item in each category
                if i == 0:
                    worksheet.write(current_row, 0, index, index_format)
                else:
                    worksheet.write(current_row, 0, '', data_format)  # Empty cell for sub-items

                row_data = self._get_monthly_data(manning_data, field)
                worksheet.write(current_row, 1, label, data_format)

                # Write monthly data
                for col, value in enumerate(row_data):
                    worksheet.write(current_row, col + 2, value or 0, data_format)

                current_row += 1

        return current_row

    def _write_reactive_incidents(self, worksheet, project, start_row, category_format, data_format, reactive_format,
                                  index_format):
        """Write reactive incidents data to worksheet (from reactive_indicators model)"""
        current_row = start_row

        # Reactive Incidents header
        worksheet.merge_range(current_row, 1, current_row, 14, 'REACTIVE INDICATORS', reactive_format)
        current_row += 1

        # Get reactive indicators data organized by month
        reactive_incidents_data = self._organize_reactive_incidents_data(project.reactive_indicators_ids)

        # Exactly match the structure from the Excel file
        reactive_incidents_fields = [
            (1, 'Enviromental Incidents', [('environmental_incidents', 'Enviromental Incidents')]),
            (2, 'Nearmiss', [('nearmiss', 'Nearmiss')]),
            (3, 'Dangerous Occurrences', [('dangerous_occur', 'Dangerous Occurrences')]),
            (4, 'MVI', [('mvi', 'MVI')]),
            (5, 'Property Damage', [('property_damage', 'Property Damage')]),
            (6, 'First Aid Cases', [('first_aid_cases', 'First Aid Cases')]),
            (7, 'Medical Treatment Case', [('medical_treatment_cases', 'Medical Treatment Case')]),
            (8, 'Restricted Work Day Case', [('restricted_workday_cases', 'Restricted Work Day Case')]),
            (9, 'Lost Work Days', [('lost_workday', 'Lost Work Days')]),
            (10, 'OWR - LTI', [('owr_lti', 'OWR - LTI')]),
            (11, 'WR - LTI', [('wr_lti', 'WR - LTI')]),
        ]

        for idx, section_name, fields in reactive_incidents_fields:
            worksheet.write(current_row, 0, idx, index_format)
            worksheet.write(current_row, 1, section_name, category_format)
            current_row += 1

            for field, label in fields:
                worksheet.write(current_row, 0, '', data_format)  # Empty for sub-items
                row_data = self._get_monthly_data(reactive_incidents_data, field)
                worksheet.write(current_row, 1, label, data_format)

                for col, value in enumerate(row_data):
                    worksheet.write(current_row, col + 2, value or 0, data_format)

                current_row += 1

        return current_row + 1

    def _write_general_status(self, worksheet, project, start_row, general_status_format, data_format, category_format,
                              index_format):
        """Write general status data to worksheet"""
        current_row = start_row

        # General Status header

        worksheet.merge_range(current_row, 1, current_row, 14, 'GENERAL STATUS', general_status_format)
        current_row += 1

        # Get general status data organized by month
        general_status_data = self._organize_general_status_data(project.general_status_ids)

        # Exactly match the structure from the Excel file
        general_status_fields = [
            (1, 'Incidents Investigated', [
                ('inv_best_practice', 'Best Practice'),
                ('inv_satisfactory', 'Satisfactory'),
                ('inv_requires_improvement', 'Requires Improvement'),
            ]),
            (2, 'Completed Actions', [
                ('com_best_practice', 'Best Practice'),
                ('com_satisfactory', 'Satisfactory'),
                ('com_requires_improvement', 'Requires Improvement'),
            ]),
            (3, 'HSE Alerts', [
                ('hse_alerts', 'HSE Alerts'),
            ]),
            (4, 'Suggestions/Feedback', [
                ('sugg_best_practice', 'Best Practice'),
                ('sugg_satisfactory', 'Satisfactory'),
                ('sugg_requires_improvement', 'Requires Improvement'),
            ]),
            (5, 'Approx Cost of Every Incident', [
                ('approx_cost_incident', 'Approx Cost of Every Incident'),
            ]),
        ]

        for idx, section_name, fields in general_status_fields:
            worksheet.write(current_row, 0, idx, index_format)
            worksheet.write(current_row, 1, section_name, category_format)
            current_row += 1

            for field, label in fields:
                worksheet.write(current_row, 0, '', data_format)  # Empty for sub-items
                row_data = self._get_monthly_data(general_status_data, field)
                worksheet.write(current_row, 1, label, data_format)

                for col, value in enumerate(row_data):
                    worksheet.write(current_row, col + 2, value or 0, data_format)

                current_row += 1

        return current_row + 1

    def _write_training_certification(self, worksheet, project, start_row, training_format, data_format, category_format,
                                      index_format):
        """Write training & certification data to worksheet"""
        current_row = start_row

        # Training & Certification header
        worksheet.merge_range(current_row, 1, current_row, 14, 'TRAINING & CERTIFICATION DETAILS', training_format)

        current_row += 1

        # Get training certificate data organized by month
        training_data = self._organize_training_data(project.training_certification_ids)

        # Exactly match the structure from the Excel file
        training_fields = [
            (1, 'IIRSM - Managing Risk - The Essentials',
             [('iirsm_managing_risk', 'IIRSM - Managing Risk - The Essentials')]),
            (2, 'Risk Assessor', [('risk_assessor', 'Risk Assessor')]),
            (3, 'Incident Investigators', [('incidents_investigators', 'Incidents Investigators')]),
            (4, 'Fire Warden', [('fire_warden', 'Fire Warden')]),
            (5, 'First Aider', [('first_aider', 'First Aider')]),
            (6, 'PTW - Issuer', [('ptw_issuer', 'PTW - Issuer')]),
            (7, 'PTW - Receiver', [('ptw_receiver', 'PTW - Receiver')]),
            (8, 'Emergency Coordinator', [('emergency_coordinator', 'Emergency Coordinator')]),
            (9, 'Work & Height', [('work_height', 'Work & Height')]),
            (10, 'Working at Height and Emergency Rescue',
             [('work_height_emergency', 'Work & Height Emergency Rescue')]),
            (11, 'Rigger - 1', [('rigger1', 'Rigger - 1')]),
            (12, 'Rigger - 2', [('rigger2', 'Rigger - 2')]),
            (13, 'Rigger - 3', [('rigger3', 'Rigger - 3')]),
            (14, 'Scaffolding Inspector', [('scaffolding_inspector', 'Scaffolding Inspector')]),
            (15, 'Scaffolding Supervisor', [('scaffolding_supervisor', 'Scaffolding Supervisor')]),
            (16, 'Scaffolder/Erectors', [('scaffolder_erectors', 'Scaffolder/Erectors')]),
            (17, 'Loto', [('loto', 'Loto')]),
            (18, 'Hazcom', [('hazcom', 'Hazcom')]),
        ]

        for idx, section_name, fields in training_fields:
            worksheet.write(current_row, 0, idx, index_format)
            worksheet.write(current_row, 1, section_name, category_format)
            current_row += 1

            for field, label in fields:
                worksheet.write(current_row, 0, '', data_format)  # Empty for sub-items
                row_data = self._get_monthly_data(training_data, field)
                worksheet.write(current_row, 1, label, data_format)

                for col, value in enumerate(row_data):
                    worksheet.write(current_row, col + 2, value or 0, data_format)

                current_row += 1

        return current_row + 1

    def _write_proactive_indicators(self, worksheet, project, start_row, proactive_format, data_format, category_format,
                                    index_format):
        """Write proactive indicators data to worksheet"""
        current_row = start_row

        # Proactive indicators header
        worksheet.merge_range(current_row, 1, current_row, 14, 'PROACTIVE INDICATORS', proactive_format)
        current_row += 1

        # Get proactive indicators data organized by month
        proactive_data = self._organize_proactive_data(project.proactive_indicators_ids)

        # Exactly match the structure from the Excel file
        proactive_sections = [
            (6, 'Safety Inductions - Total', [
                ('best_practice', 'Best Practice'),
                ('satisfactory', 'Satisfactory'),
                ('requires_improvement', 'Requires Improvement'),
            ]),
            (7, 'Task Specific Trainings - Total', [
                ('task_best_practice', 'Best Practice'),
                ('task_satisfactory', 'Satisfactory'),
                ('task_req_improvement', 'Requires Improvement'),
            ]),
            (8, 'Pre-Task Meeting - Total', [
                ('pre_task_best_practice', 'Best Practice'),
                ('pre_task_satisfactory', 'Satisfactory'),
                ('pre_task_req_improvement', 'Requires Improvement'),
            ]),
            (9, 'OHS Meetings Total', [
                ('ohs_best_practice', 'Best Practice'),
                ('ohs_satisfactory', 'Satisfactory'),
                ('ohs_req_improvement', 'Requires Improvement'),
            ]),
            (10, 'OHS Inspections - Total', [
                ('ohs_insp_best_practice', 'Best Practice'),
                ('ohs_insp_satisfactory', 'Satisfactory'),
                ('ohs_insp_req_improvement', 'Requires Improvement'),
            ]),
            (11, 'Leadership Site Visits (PM/CM)', [
                ('leadership_site_target', 'Target'),
                ('leadership_site_archieved', 'Achieved'),
            ]),
            (12, 'OHS Audits - Total', [
                ('ohs_internal', 'Internal'),
                ('ohs_audits_best_practice', 'Best Practice'),
                ('ohs_audits_satisfactory', 'Satisfactory'),
                ('ohs_audits_req_improvement', 'Requires Improvement'),
                ('major_non_conformity', 'Major - Nonconformity'),
                ('minor_non_conformity', 'Minor - Nonconformity'),
                ('oppor_improvement', 'Opportunity for Improvement'),
                ('ohs_external', 'External'),
                ('major_nonconformity', 'Major - Nonconformity'),
                ('minor_nonconformity', 'Minor - Nonconformity'),
                ('ext_oppor_improvement', 'Opportunity for Improvement'),
            ]),
            (13, 'Observations - Total', [
                ('observ_best_practice', 'Best Practice'),
                ('observ_satisfactory', 'Satisfactory'),
                ('observ_req_improvement', 'Requires Improvement'),
                ('observ_wps1', 'WPS 1'),
                ('observ_wps2', 'WPS 2'),
                ('observ_wps3', 'WPS 3'),
                ('observ_wps4', 'WPS 4'),
                ('observ_wps5', 'WPS 5'),
                ('observ_open', 'Open'),
                ('observ_close', 'Close'),
            ]),
            (14, 'Stop Work - Total', [
                ('stop_work_wps3', 'WPS 3'),
                ('stop_work_wps4', 'WPS 4'),
                ('stop_work_wps5', 'WPS 5'),
            ]),
            (15, 'Change Work - Total', [
                ('change_work_wps1', 'WPS 1'),
                ('change_work_wps2', 'WPS 2'),
                ('change_work_wps3', 'WPS 3'),
                ('change_work_wps4', 'WPS 4'),
                ('change_work_wps5', 'WPS 5'),
            ]),
            (16, 'Stop Work Compliance Action Status - Total', [
                ('stop_work_status_wps3', 'WPS 3'),
                ('stop_work_status_wps4', 'WPS 4'),
                ('stop_work_status_wps5', 'WPS 5'),
            ]),
            (17, 'Change Work Compliance Action Status - Total', [
                ('change_work_status_wps1', 'WPS 1'),
                ('change_work_status_wps2', 'WPS 2'),
                ('change_work_status_wps3', 'WPS 3'),
                ('change_work_status_wps4', 'WPS 4'),
                ('change_work_status_wps5', 'WPS 5'),
            ]),
            (18, 'RA/MS Review and Update', [
                ('review_best_practice', 'Best Practice'),
                ('review_satisfactory', 'Satisfactory'),
                ('review_req_improvement', 'Requires Improvement'),
            ]),
            (19, 'Subcon/Vendor Prequalifications', [
                ('subcon_best_practice', 'Best Practice'),
                ('subcon_satisfactory', 'Satisfactory'),
                ('subcon_req_improvement', 'Requires Improvement'),
            ]),
            (20, 'Subcon OHS Performance', [
                ('subcon_ohs_best_practice', 'Best Practice'),
                ('subcon_ohs_satisfactory', 'Satisfactory'),
                ('subcon_ohs_req_improvement', 'Requires Improvement'),
            ]),
            (21, 'Vehicles and Equipment', [
                ('vehicle_total', 'Vehicle - Total'),
                ('equipment_total', 'Equipment - Total'),
            ]),
            (22, 'Recognitions', [
                ('vehicle_recognitions', 'Recognitions'),
            ]),
            (23, 'Mock Drills', [
                ('mock_drills', 'Mock Drills'),
            ]),
            (24, 'Safety Initiatives', [
                ('safety_initiatives', 'Safety Initiatives'),
            ]),
            (25, 'Campaigns', [
                ('campaigns', 'Campaigns'),
            ]),
            (26, 'Client Recognitions', [
                ('client_recognitions', 'Client Recognitions'),
            ]),
        ]

        for idx, section_name, fields in proactive_sections:
            worksheet.write(current_row, 0, idx, index_format)
            worksheet.write(current_row, 1, section_name, category_format)
            current_row += 1

            for field, label in fields:
                worksheet.write(current_row, 0, '', data_format)  # Empty for sub-items
                row_data = self._get_monthly_data(proactive_data, field)
                worksheet.write(current_row, 1, label, data_format)

                for col, value in enumerate(row_data):
                    worksheet.write(current_row, col + 2, value or 0, data_format)

                current_row += 1

        return current_row + 1

    def _write_reactive_indicators(self, worksheet, project, start_row, header_format, data_format, category_format,
                                   index_format):
        """Write reactive indicators data to worksheet (from proactive_indicators model)"""
        # This is now handled in _write_proactive_indicators to match the Excel structure
        return start_row

    def _organize_manning_data(self, manning_records):
        """Organize manning level data by month"""
        months = ['January', 'February', 'March', 'April', 'May', 'June',
                  'July', 'August', 'September', 'October', 'November', 'December']

        data = {}
        for month in months:
            data[month] = {}

        for record in manning_records:
            if record.month_sel:
                month_data = data.get(record.month_sel, {})
                month_data.update({
                    'manhours_ncc': record.manhours_ncc,
                    'manpower_ncc': record.manpower_ncc,
                    'manhours_subcon': record.manhours_subcon,
                    'manpower_subcon': record.manpower_subcon,
                    'manhours_total': record.total_manhours,
                    'manpower_total': record.total_manpower,
                    'total_managers_site': record.total_managers_site,
                    'total_engineers_site': record.total_engineers_site,
                    'total_supervisors_site': record.total_supervisors_site,
                    'total_hse_staff_site': record.total_hse_staff_site,
                    'ncc_hse_staff': record.ncc_hse_staff,
                    'ncc_hired_hse_staff': record.ncc_hired_hse_staff,
                    'subcon_hse_staff': record.subcon_hse_staff,
                })
                data[record.month_sel] = month_data

        return data

    def _get_monthly_data(self, organized_data, field):
        """Extract monthly data for a specific field"""
        months = ['January', 'February', 'March', 'April', 'May', 'June',
                  'July', 'August', 'September', 'October', 'November', 'December']

        # Ensure organized_data is not None and is a dictionary
        if not organized_data or not isinstance(organized_data, dict):
            return [0] * 13  # 12 months + YTD

        row_data = []
        ytd_total = 0

        for month in months:
            month_data = organized_data.get(month, {})
            if isinstance(month_data, dict):
                value = month_data.get(field, 0)
            else:
                value = 0

            row_data.append(value)
            ytd_total += value or 0

        row_data.append(ytd_total)  # Add YTD total
        return row_data

    def _organize_proactive_data(self, proactive_records):
        """Organize proactive indicators data by month (includes reactive fields too)"""
        months = ['January', 'February', 'March', 'April', 'May', 'June',
                  'July', 'August', 'September', 'October', 'November', 'December']

        data = {}
        for month in months:
            data[month] = {}

        if not proactive_records:
            return data

        for record in proactive_records:
            if hasattr(record, 'month_sel') and record.month_sel:
                month_data = data.get(record.month_sel, {})

                # Add all proactive indicator fields
                proactive_fields = [
                    'best_practice', 'satisfactory', 'requires_improvement',
                    'task_best_practice', 'task_satisfactory', 'task_req_improvement',
                    'pre_task_best_practice', 'pre_task_satisfactory', 'pre_task_req_improvement',
                    'ohs_best_practice', 'ohs_satisfactory', 'ohs_req_improvement',
                    'ohs_insp_best_practice', 'ohs_insp_satisfactory', 'ohs_insp_req_improvement',
                    'leadership_site_target', 'leadership_site_archieved',
                    'ohs_internal', 'ohs_audits_best_practice', 'ohs_audits_satisfactory',
                    'ohs_audits_req_improvement', 'major_non_conformity', 'minor_non_conformity',
                    'oppor_improvement', 'ohs_external', 'major_nonconformity', 'minor_nonconformity',
                    'ext_oppor_improvement', 'observ_best_practice', 'observ_satisfactory',
                    'observ_req_improvement', 'observ_wps1', 'observ_wps2', 'observ_wps3',
                    'observ_wps4', 'observ_wps5', 'observ_open', 'observ_close',
                    # Reactive fields from the same model
                    'stop_work_wps3', 'stop_work_wps4', 'stop_work_wps5',
                    'change_work_wps1', 'change_work_wps2', 'change_work_wps3', 'change_work_wps4', 'change_work_wps5',
                    'stop_work_status_wps3', 'stop_work_status_wps4', 'stop_work_status_wps5',
                    'change_work_status_wps1', 'change_work_status_wps2', 'change_work_status_wps3',
                    'change_work_status_wps4', 'change_work_status_wps5',
                    'review_best_practice', 'review_satisfactory', 'review_req_improvement',
                    'subcon_best_practice', 'subcon_satisfactory', 'subcon_req_improvement',
                    'subcon_ohs_best_practice', 'subcon_ohs_satisfactory', 'subcon_ohs_req_improvement',
                    'vehicle_total', 'equipment_total', 'vehicle_recognitions', 'mock_drills',
                    'safety_initiatives', 'campaigns', 'client_recognitions'
                ]

                for field in proactive_fields:
                    if hasattr(record, field):
                        month_data[field] = getattr(record, field, 0)

                data[record.month_sel] = month_data

        return data

    def _organize_reactive_incidents_data(self, reactive_records):
        """Organize reactive incidents data by month"""
        months = ['January', 'February', 'March', 'April', 'May', 'June',
                  'July', 'August', 'September', 'October', 'November', 'December']

        data = {}
        for month in months:
            data[month] = {}

        if not reactive_records:
            return data

        for record in reactive_records:
            if hasattr(record, 'month_sel') and record.month_sel:
                month_data = data.get(record.month_sel, {})
                # Add all reactive incident fields
                reactive_fields = [
                    'environmental_incidents', 'nearmiss', 'dangerous_occur', 'mvi',
                    'property_damage', 'first_aid_cases', 'medical_treatment_cases',
                    'restricted_workday_cases', 'lost_workday', 'owr_lti', 'wr_lti'
                ]

                for field in reactive_fields:
                    if hasattr(record, field):
                        month_data[field] = getattr(record, field, 0)

                data[record.month_sel] = month_data

        return data

    def _organize_general_status_data(self, general_records):
        """Organize general status data by month"""
        months = ['January', 'February', 'March', 'April', 'May', 'June',
                  'July', 'August', 'September', 'October', 'November', 'December']

        data = {}
        for month in months:
            data[month] = {}

        if not general_records:
            return data

        for record in general_records:
            if hasattr(record, 'month_sel') and record.month_sel:
                month_data = data.get(record.month_sel, {})
                # Add all general status fields
                general_fields = [
                    'inv_best_practice', 'inv_satisfactory', 'inv_requires_improvement',
                    'com_best_practice', 'com_satisfactory', 'com_requires_improvement',
                    'hse_alerts', 'sugg_best_practice', 'sugg_satisfactory',
                    'sugg_requires_improvement', 'approx_cost_incident'
                ]

                for field in general_fields:
                    if hasattr(record, field):
                        month_data[field] = getattr(record, field, 0)

                data[record.month_sel] = month_data

        return data

    def _organize_training_data(self, training_records):
        """Organize training certificate data by month"""
        months = ['January', 'February', 'March', 'April', 'May', 'June',
                  'July', 'August', 'September', 'October', 'November', 'December']

        data = {}
        for month in months:
            data[month] = {}

        if not training_records:
            return data

        for record in training_records:
            if hasattr(record, 'month_sel') and record.month_sel:
                month_data = data.get(record.month_sel, {})

                # Add all training certificate fields
                training_fields = [
                    'iirsm_managing_risk', 'risk_assessor', 'incidents_investigators', 'fire_warden',
                    'first_aider', 'ptw_issuer', 'ptw_receiver', 'emergency_coordinator',
                    'work_height', 'work_height_emergency', 'rigger1', 'rigger2', 'rigger3',
                    'scaffolding_inspector', 'scaffolding_supervisor', 'scaffolder_erectors',
                    'loto', 'hazcom'
                ]

                for field in training_fields:
                    if hasattr(record, field):
                        month_data[field] = getattr(record, field, 0)

                data[record.month_sel] = month_data

        return data