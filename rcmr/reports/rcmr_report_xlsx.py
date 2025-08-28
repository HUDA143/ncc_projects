from odoo import models
from datetime import datetime


class RcmrXlsxReport(models.AbstractModel):
    _name = 'report.rcmr.rcmr_xlsx_report'
    _inherit = 'report.report_xlsx.abstract'
    _description = 'Resources Conservation Monitoring Register XLSX Report'

    def generate_xlsx_report(self, workbook, data, records):
        # Get data from wizard
        start_date = datetime.strptime(data['start_date'], '%Y-%m-%d').date()
        end_date = datetime.strptime(data['end_date'], '%Y-%m-%d').date()

        # Create worksheet
        sheet = workbook.add_worksheet('RCMR Report')

        # Define formats
        # NCC logo format
        ncc_format = workbook.add_format({
            'bold': True,
            'font_size': 16,
            'align': 'center',
            'valign': 'vcenter',
            'bg_color': '#FFD700',
            'border': 1,
            'font_color': 'black'
        })

        # Main header format
        main_header_format = workbook.add_format({
            'bold': True,
            'font_size': 12,
            'align': 'center',
            'valign': 'vcenter',
            'bg_color': '#FFD700',
            'border': 1,
            'text_wrap': True
        })

        # Document info format
        doc_info_format = workbook.add_format({
            'bold': True,
            'font_size': 8,
            'align': 'left',
            'valign': 'vcenter',
            'border': 1,
            'text_wrap': True
        })

        # Category header format
        category_format = workbook.add_format({
            'bold': True,
            'font_size': 10,
            'align': 'left',
            'valign': 'vcenter',
            'bg_color': '#E6E6FA',
            'border': 1,
            'text_wrap': True
        })

        # Month header format with colors
        month_colors = ['#FFA500', '#90EE90', '#FFB6C1', '#87CEEB', '#DDA0DD', '#F0E68C',
                        '#FFA07A', '#98FB98', '#87CEFA', '#DEB887', '#F5DEB3', '#FFE4E1']

        # Subheader format
        subheader_format = workbook.add_format({
            'bold': True,
            'font_size': 9,
            'align': 'center',
            'valign': 'vcenter',
            'border': 1,
            'bg_color': '#E8F5E8'
        })

        # Cell formats
        cell_format = workbook.add_format({
            'align': 'center',
            'valign': 'vcenter',
            'border': 1,
            'font_size': 8
        })

        indicator_format = workbook.add_format({
            'align': 'left',
            'valign': 'vcenter',
            'border': 1,
            'font_size': 8,
            'text_wrap': True
        })

        number_format = workbook.add_format({
            'align': 'center',
            'valign': 'vcenter',
            'border': 1,
            'font_size': 8,
            'num_format': '0.00'
        })

        # Set column widths
        sheet.set_column('A:A', 25)  # Environmental Key Performance Indicator
        for col in range(1, 16):  # Extended to accommodate more columns
            sheet.set_column(col, col, 8)

        # Write NCC logo (cell A1)
        try:
            sheet.insert_image('A1', 'rcmr/static/img/ncc.jpeg', {
                'x_scale': 0.3,
                'y_scale': 0.3
            })
        except:
            sheet.write(0, 0, 'NCC', ncc_format)

        # Write main headers
        sheet.merge_range('B1:L1', 'Resources Conservation Monitoring Register', main_header_format)
        sheet.merge_range('M1:O1',
                          'Document No: NCC.T&D.S.FRM.006.2\nIssue No: 0\nRev. No: 0\nEffective Date: May 04 2023',
                          doc_info_format)

        # Write column headers - Row 2 and 3 structure
        sheet.merge_range('A2:A3', 'Environmental Key Performance Indicator', subheader_format)
        sheet.merge_range('B2:M2', 'Quantity per Month', subheader_format)
        sheet.merge_range('N2:N3', 'Absolute Qty', subheader_format)
        sheet.merge_range('O2:O3', 'Normalized Qty 5% (Target)', subheader_format)

        # Month headers with colors - Row 3
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                  'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

        for i, month in enumerate(months):
            month_format = workbook.add_format({
                'bold': True,
                'font_size': 9,
                'align': 'center',
                'valign': 'vcenter',
                'border': 1,
                'bg_color': month_colors[i]
            })
            sheet.write(2, i + 1, month, month_format)

        # Create month mapping dictionary
        month_mapping = {
            'january': 1, 'jan': 1, '1': 1, 1: 1,
            'february': 2, 'feb': 2, '2': 2, 2: 2,
            'march': 3, 'mar': 3, '3': 3, 3: 3,
            'april': 4, 'apr': 4, '4': 4, 4: 4,
            'may': 5, '5': 5, 5: 5,
            'june': 6, 'jun': 6, '6': 6, 6: 6,
            'july': 7, 'jul': 7, '7': 7, 7: 7,
            'august': 8, 'aug': 8, '8': 8, 8: 8,
            'september': 9, 'sep': 9, '9': 9, 9: 9,
            'october': 10, 'oct': 10, '10': 10, 10: 10,
            'november': 11, 'nov': 11, '11': 11, 11: 11,
            'december': 12, 'dec': 12, '12': 12, 12: 12,
        }

        # Initialize data structure
        report_data = {}
        for month_num in range(1, 13):
            report_data[month_num] = {
                'water_consumption': 0,
                'electricity_units': 0,
                'diesel': 0,
                'petrol_91': 0,
                'petrol_95': 0,
                'diesel_engine_oil': 0,
                'petrol_engine_oil': 0,
                'hydraulic_oil': 0,
                'hazardous_waste': 0,
                'general_waste': 0,
                'waste_water': 0,
                'paper_reuse': 0,
                'wood_reuse': 0,
                'metal_reuse': 0,
                'plastic_reuse': 0,
                'paper_recycle': 0,
                'wood_recycle': 0,
                'metal_recycle': 0,
                'plastic_recycle': 0,
                'wood_scrap': 0,
                'empty_drum_scrap': 0,
                'tyres_scrap': 0,
                'filters_scrap': 0,
                'battery_scrap': 0,
                'used_oil_scrap': 0,
            }

        # Fetch and process data from all models
        domain = [
            ('effective_date', '>=', start_date),
            ('effective_date', '<=', end_date),
        ]

        # Process Water Consumption
        water_records = self.env['water.consumption'].search(domain)
        for record in water_records:
            month_num = month_mapping.get(str(record.select_month).lower().strip())
            if month_num:
                report_data[month_num]['water_consumption'] += record.total_liters or 0

        # Process Electricity Bills
        electricity_records = self.env['electricity.bill'].search(domain)
        for record in electricity_records:
            month_num = month_mapping.get(str(record.select_month).lower().strip())
            if month_num:
                report_data[month_num]['electricity_units'] += record.total_liters or 0

        # Process Diesel Consumption
        diesel_records = self.env['diesel.consumption'].search(domain)
        for record in diesel_records:
            month_num = month_mapping.get(str(record.select_month).lower().strip())
            if month_num:
                report_data[month_num]['diesel'] += record.total_liters or 0

        # Process Petrol Consumption
        petrol_records = self.env['petrol.consumption'].search(domain)
        for record in petrol_records:
            month_num = month_mapping.get(str(record.select_month).lower().strip())
            if month_num:
                report_data[month_num]['petrol_91'] += record.total_liters or 0

        # Process Petrol P95 Consumption
        petrol_95_records = self.env['petrol.p95.consumption'].search(domain)
        for record in petrol_95_records:
            month_num = month_mapping.get(str(record.select_month).lower().strip())
            if month_num:
                report_data[month_num]['petrol_95'] += record.total_liters or 0

        # Process Oil Consumption
        oil_records = self.env['oil.consumption'].search(domain)
        for record in oil_records:
            month_num = month_mapping.get(str(record.select_month).lower().strip())
            if month_num:
                report_data[month_num]['diesel_engine_oil'] += record.total_diesel_engine_oil or 0
                report_data[month_num]['petrol_engine_oil'] += record.total_petrol_engine_oil or 0
                report_data[month_num]['hydraulic_oil'] += record.total_hydraulic_oil or 0

        # Process Hazardous Waste Disposal
        hazard_records = self.env['hazard.waste.disposal'].search(domain)
        for record in hazard_records:
            month_num = month_mapping.get(str(record.select_month).lower().strip())
            if month_num:
                report_data[month_num]['hazardous_waste'] += record.total_liters or 0

        # Process General Waste Disposal
        general_records = self.env['general.waste.disposal'].search(domain)
        for record in general_records:
            month_num = month_mapping.get(str(record.select_month).lower().strip())
            if month_num:
                report_data[month_num]['general_waste'] += record.total_liters or 0

        # Process Waste Water Disposal
        waste_water_records = self.env['waste.water.disposal'].search(domain)
        for record in waste_water_records:
            month_num = month_mapping.get(str(record.select_month).lower().strip())
            if month_num:
                report_data[month_num]['waste_water'] += record.total_liters or 0

        # Process Waste Reuse
        reuse_records = self.env['waste.reuse'].search(domain)
        for record in reuse_records:
            month_num = month_mapping.get(str(record.select_month).lower().strip())
            if month_num:
                report_data[month_num]['paper_reuse'] += record.total_paper or 0
                report_data[month_num]['wood_reuse'] += record.total_wood or 0
                report_data[month_num]['metal_reuse'] += record.total_metal or 0
                report_data[month_num]['plastic_reuse'] += record.total_plastic or 0

        # Process Waste Recycle
        recycle_records = self.env['waste.recycle'].search(domain)
        for record in recycle_records:
            month_num = month_mapping.get(str(record.select_month).lower().strip())
            if month_num:
                report_data[month_num]['paper_recycle'] += record.total_paper or 0
                report_data[month_num]['wood_recycle'] += record.total_wood or 0
                report_data[month_num]['metal_recycle'] += record.total_metal or 0
                report_data[month_num]['plastic_recycle'] += record.total_plastic or 0

        # Process Scrap
        scrap_records = self.env['rcmr.scrap'].search(domain)
        for record in scrap_records:
            month_num = month_mapping.get(str(record.select_month).lower().strip())
            if month_num:
                report_data[month_num]['wood_scrap'] += record.total_wood or 0
                report_data[month_num]['empty_drum_scrap'] += record.total_empty_drum or 0
                report_data[month_num]['tyres_scrap'] += record.total_tyres or 0
                report_data[month_num]['filters_scrap'] += record.total_filters or 0
                report_data[month_num]['battery_scrap'] += record.total_battery or 0
                report_data[month_num]['used_oil_scrap'] += record.total_used_oil or 0

        # Define report structure exactly as shown in the image
        report_structure = [
            # Water Consumption section
            {'indicator': 'Water Consumption (Liters)', 'key': None, 'is_category': True},
            {'indicator': 'Total Water Consumption', 'key': 'water_consumption', 'is_category': False},

            # Electricity Consumption section
            {'indicator': 'Electricity Consumption (Units)', 'key': None, 'is_category': True},
            {'indicator': 'Total Units', 'key': 'electricity_units', 'is_category': False},

            # Vehicle Fuel Consumption section
            {'indicator': 'Vehicle Fuel Consumption (Litres)', 'key': None, 'is_category': True},
            {'indicator': 'Diesel', 'key': 'diesel', 'is_category': False},
            {'indicator': 'Petrol 91', 'key': 'petrol_91', 'is_category': False},
            {'indicator': 'Petrol 95', 'key': 'petrol_95', 'is_category': False},

            # Oil Consumption section
            {'indicator': 'Oil Consumption (Litres)', 'key': None, 'is_category': True},
            {'indicator': 'Diesel Engine Oil', 'key': 'diesel_engine_oil', 'is_category': False},
            {'indicator': 'Petrol Engine Oil', 'key': 'petrol_engine_oil', 'is_category': False},
            {'indicator': 'Hydraulic Oil', 'key': 'hydraulic_oil', 'is_category': False},

            # Waste Disposal section
            {'indicator': 'Waste Disposal', 'key': None, 'is_category': True},
            {'indicator': 'Hazardous Waste (m³)', 'key': 'hazardous_waste', 'is_category': False},
            {'indicator': 'Solid (General) Waste (m³)', 'key': 'general_waste', 'is_category': False},
            {'indicator': 'Waste Water (Liters)', 'key': 'waste_water', 'is_category': False},

            # Waste Reuse section
            {'indicator': 'Waste Reuse', 'key': None, 'is_category': True},
            {'indicator': 'Paper (Kg)', 'key': 'paper_reuse', 'is_category': False},
            {'indicator': 'Wood (Kg)', 'key': 'wood_reuse', 'is_category': False},
            {'indicator': 'Metals (Kg)', 'key': 'metal_reuse', 'is_category': False},
            {'indicator': 'Plastics (Kg)', 'key': 'plastic_reuse', 'is_category': False},

            # Waste Recycled section
            {'indicator': 'Waste Recycled', 'key': None, 'is_category': True},
            {'indicator': 'Paper (Kg)', 'key': 'paper_recycle', 'is_category': False},
            {'indicator': 'Wood (Kg)', 'key': 'wood_recycle', 'is_category': False},
            {'indicator': 'Metals (Kg)', 'key': 'metal_recycle', 'is_category': False},
            {'indicator': 'Plastics (Kg)', 'key': 'plastic_recycle', 'is_category': False},

            # Scrap section
            {'indicator': 'Scrap', 'key': None, 'is_category': True},
            {'indicator': 'Wood (Ton)', 'key': 'wood_scrap', 'is_category': False},
            {'indicator': 'Empty Drum (Pcs)', 'key': 'empty_drum_scrap', 'is_category': False},
            {'indicator': 'Tyres (Pcs)', 'key': 'tyres_scrap', 'is_category': False},
            {'indicator': 'Filters (Pcs)', 'key': 'filters_scrap', 'is_category': False},
            {'indicator': 'Battery (Pcs)', 'key': 'battery_scrap', 'is_category': False},
            {'indicator': 'Used Oil (Liters)', 'key': 'used_oil_scrap', 'is_category': False},
        ]

        # Write data rows starting from row 4 (index 3)
        row = 3
        for item in report_structure:
            if item['is_category']:
                # Write category header spanning all columns
                sheet.write(row, 0, item['indicator'], category_format)
                for col in range(1, 15):
                    sheet.write(row, col, '', category_format)
            else:
                # Write data row
                sheet.write(row, 0, item['indicator'], indicator_format)

                # Write monthly data
                total_value = 0
                for month_num in range(1, 13):
                    if item['key']:
                        value = report_data[month_num][item['key']]
                        total_value += value
                        sheet.write(row, month_num, value if value > 0 else '', number_format)
                    else:
                        sheet.write(row, month_num, '', number_format)

                # Write absolute quantity (total)
                sheet.write(row, 13, total_value if total_value > 0 else '', number_format)

                # Write normalized quantity (empty for now)
                sheet.write(row, 14, '', number_format)

            row += 1

        # Add note at the bottom
        row += 2
        note_format = workbook.add_format({
            'italic': True,
            'font_size': 8,
            'align': 'left',
            'valign': 'vcenter'
        })
        sheet.write(row, 0,
                    'Note: All quantities are in respective units as indicated in the Environmental Key Performance Indicator column',
                    note_format)