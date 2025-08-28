from odoo import models
from datetime import datetime


class OilConsumptionXlsxReport(models.AbstractModel):
    _name = 'report.rcmr.oil_consumption_xlsx_report'
    _inherit = 'report.report_xlsx.abstract'
    _description = 'Oil Consumption XLSX Report'

    def generate_xlsx_report(self, workbook, data, records):
        # Get data from wizard
        start_date = datetime.strptime(data['start_date'], '%Y-%m-%d').date()
        end_date = datetime.strptime(data['end_date'], '%Y-%m-%d').date()

        # Fetch oil consumption records based on date range
        domain = [
            ('effective_date', '>=', start_date),
            ('effective_date', '<=', end_date),
        ]

        oil_records = self.env['oil.consumption'].search(domain)

        # Create worksheet
        sheet = workbook.add_worksheet('Oil Consumption')

        # Define formats matching the water consumption report
        # NCC logo format
        ncc_format = workbook.add_format({
            'bold': True,
            'font_size': 16,
            'align': 'center',
            'valign': 'vcenter',
            'bg_color': '#FFD700',  # Yellow background
            'border': 1,
            'font_color': 'black'
        })

        # Header formats
        main_header_format = workbook.add_format({
            'bold': True,
            'font_size': 12,
            'align': 'center',
            'valign': 'vcenter',
            'bg_color': '#FFFFFF',
            'border': 1,
            'text_wrap': True
        })

        # Document info format (top right)
        doc_info_format = workbook.add_format({
            'bold': True,
            'font_size': 8,
            'align': 'left',
            'valign': 'vcenter',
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

        location_format = workbook.add_format({
            'align': 'left',
            'valign': 'vcenter',
            'border': 1,
            'font_size': 8
        })

        number_format = workbook.add_format({
            'align': 'center',
            'valign': 'vcenter',
            'border': 1,
            'font_size': 8,
            'num_format': '0.00'
        })

        # Set column widths
        sheet.set_column('A:A', 3)  # S#
        sheet.set_column('B:B', 25)  # Project/Location

        # Set widths for all month columns (3 columns per month)
        for col in range(2, 38):  # 12 months * 3 columns = 36 columns starting from C
            sheet.set_column(col, col, 10)

        # Write NCC logo (cell A1) - Only if image exists
        try:
            sheet.insert_image('A1', 'rcmr/static/img/ncc.jpeg', {
                'x_scale': 0.3,
                'y_scale': 0.3
            })
        except:
            # If image doesn't exist, write text instead
            sheet.write('A1', 'NCC', ncc_format)

        # Write main headers
        sheet.merge_range('B1:AF1', 'Resources Conservation Monitoring Register\nOil Consumption', main_header_format)
        sheet.merge_range('AG1:AL1',
                          'Document No: NCC.T&D.S.FRM.006.2-F\nIssue No: 0\nRev. No: 0\nEffective Date: May 04 2023',
                          doc_info_format)

        # Write column headers row 2 (index 1)
        sheet.write(1, 0, 'S#', subheader_format)
        sheet.write(1, 1, 'Project/Location', subheader_format)

        # Month headers with alternating colors
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                  'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

        col = 2
        for i, month in enumerate(months):
            month_format = workbook.add_format({
                'bold': True,
                'font_size': 9,
                'align': 'center',
                'valign': 'vcenter',
                'border': 1,
                'bg_color': month_colors[i]
            })
            sheet.merge_range(1, col, 1, col + 2, month, month_format)
            col += 3

        # Write sub-headers row 3 (index 2)
        sheet.write(2, 0, '', subheader_format)
        sheet.write(2, 1, '', subheader_format)

        col = 2
        for month in months:
            sheet.write(2, col, 'Diesel Engine Oil', subheader_format)
            sheet.write(2, col + 1, 'Petrol Engine Oil', subheader_format)
            sheet.write(2, col + 2, 'Hydraulic Oil', subheader_format)
            col += 3

        # Create matrix data structure and collect actual locations
        locations_data = {}
        actual_locations = set()

        # Month name mapping - matches your model's selection field
        month_mapping = {
            'january': 1, 'february': 2, 'march': 3, 'april': 4,
            'may': 5, 'june': 6, 'july': 7, 'august': 8,
            'september': 9, 'october': 10, 'november': 11, 'december': 12
        }

        # Process oil records
        for record in oil_records:
            print(f"Processing record: {record.id}, Month: {record.select_month}, Year: {record.select_year}")

            for line in record.oil_consumption_ids:
                if line.project_location_id:
                    # FIXED: Access the name of the Many2one field (assuming same structure as water consumption)
                    location = line.project_location_id.name.strip()
                    actual_locations.add(location)

                    if location not in locations_data:
                        locations_data[location] = {}

                    # Get the month number from the selection
                    month_num = month_mapping.get(record.select_month, 1)
                    month_year = f"{record.select_year}_{month_num:02d}"

                    print(f"Month-Year key: {month_year}, Location: {location}")

                    if month_year not in locations_data[location]:
                        locations_data[location][month_year] = {
                            'diesel': 0,
                            'petrol': 0,
                            'hydraulic': 0
                        }

                    try:
                        # FIXED: Handle string fields properly (assuming same structure as water consumption)
                        diesel = float(line.diesel_engine_oil) if line.diesel_engine_oil and str(line.diesel_engine_oil).strip() else 0
                        petrol = float(line.petrol_engine_oil) if line.petrol_engine_oil and str(line.petrol_engine_oil).strip() else 0
                        hydraulic = float(line.hydraulic_oil) if line.hydraulic_oil and str(line.hydraulic_oil).strip() else 0

                        locations_data[location][month_year]['diesel'] += diesel
                        locations_data[location][month_year]['petrol'] += petrol
                        locations_data[location][month_year]['hydraulic'] += hydraulic
                        print(f"Added - Diesel: {diesel}, Petrol: {petrol}, Hydraulic: {hydraulic}")
                    except (ValueError, TypeError) as e:
                        print(f"Error converting values: {e}")
                        pass

        print(f"Actual locations found: {actual_locations}")
        print(f"Locations data: {locations_data}")

        # Convert actual locations to sorted list for consistent ordering
        sorted_locations = sorted(list(actual_locations))

        # Write location data - only for locations with actual data
        row = 3  # Start from row 4 (index 3)
        for idx, location in enumerate(sorted_locations, 1):
            # Write S# and Location
            sheet.write(row, 0, idx, cell_format)
            sheet.write(row, 1, location, location_format)

            # Write data for each month
            col = 2
            # Get the year range from the data
            years_in_range = list(range(start_date.year, end_date.year + 1))

            # For now, use the start year (you can modify this logic as needed)
            year = start_date.year

            for month_num in range(1, 13):
                month_year = f"{year}_{month_num:02d}"

                if location in locations_data and month_year in locations_data[location]:
                    diesel = locations_data[location][month_year]['diesel']
                    petrol = locations_data[location][month_year]['petrol']
                    hydraulic = locations_data[location][month_year]['hydraulic']
                else:
                    diesel = 0
                    petrol = 0
                    hydraulic = 0

                # Write values (empty string for zero values to keep cells clean)
                sheet.write(row, col, diesel if diesel > 0 else '', number_format)
                sheet.write(row, col + 1, petrol if petrol > 0 else '', number_format)
                sheet.write(row, col + 2, hydraulic if hydraulic > 0 else '', number_format)
                col += 3

            row += 1

        # Write totals row - Total Consumption
        sheet.write(row, 0, '', subheader_format)
        sheet.write(row, 1, 'Total Consumption', subheader_format)

        # Calculate and write totals for each oil type
        col = 2
        year = start_date.year

        for month_num in range(1, 13):
            month_year = f"{year}_{month_num:02d}"
            total_diesel = 0
            total_petrol = 0
            total_hydraulic = 0

            for location in locations_data:
                if month_year in locations_data[location]:
                    total_diesel += locations_data[location][month_year]['diesel']
                    total_petrol += locations_data[location][month_year]['petrol']
                    total_hydraulic += locations_data[location][month_year]['hydraulic']

            # Write totals for each oil type
            sheet.write(row, col, total_diesel if total_diesel > 0 else 0, subheader_format)
            sheet.write(row, col + 1, total_petrol if total_petrol > 0 else 0, subheader_format)
            sheet.write(row, col + 2, total_hydraulic if total_hydraulic > 0 else 0, subheader_format)
            col += 3

        # Add note at the bottom
        row += 2
        sheet.merge_range(row, 0, row, 10, 'Note: All oil consumption is measured in liters', cell_format)