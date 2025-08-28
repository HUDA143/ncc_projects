from odoo import models
from datetime import datetime


class WasteWaterDisposalXlsxReport(models.AbstractModel):
    _name = 'report.rcmr.waste_water_xlsx_report'
    _inherit = 'report.report_xlsx.abstract'
    _description = 'Waste Water Disposal XLSX Report'

    def generate_xlsx_report(self, workbook, data, records):
        # Get data from wizard
        start_date = datetime.strptime(data['start_date'], '%Y-%m-%d').date()
        end_date = datetime.strptime(data['end_date'], '%Y-%m-%d').date()

        # Fetch waste water disposal records based on date range
        domain = [
            ('effective_date', '>=', start_date),
            ('effective_date', '<=', end_date),
        ]

        waste_records = self.env['waste.water.disposal'].search(domain)

        # Create worksheet
        sheet = workbook.add_worksheet('Waste Water Disposal')

        # Define formats matching the image exactly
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

        # Set column widths to match image
        sheet.set_column('A:A', 3)  # S#
        sheet.set_column('B:B', 25)  # Project/Location

        # Set widths for all month columns
        for col in range(2, 26):
            if col % 2 == 0:  # Even columns (Liters)
                sheet.set_column(col, col, 8)
            else:  # Odd columns (Amount)
                sheet.set_column(col, col, 12)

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
        sheet.merge_range('B1:V1', 'Resources Conservation Monitoring Register\nWaste Water Disposal',
                          main_header_format)
        sheet.merge_range('W1:Z1',
                          'Document No: NCC.T&D.S.FRM.006.2-A\nIssue No: 0\nRev. No: 0\nEffective Date: May 04 2023',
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
            sheet.merge_range(1, col, 1, col + 1, month, month_format)
            col += 2

        # Write sub-headers row 3 (index 2)
        sheet.write(2, 0, '', subheader_format)
        sheet.write(2, 1, '', subheader_format)

        col = 2
        for month in months:
            sheet.write(2, col, 'Liters', subheader_format)
            sheet.write(2, col + 1, 'Amount (SAR)', subheader_format)
            col += 2

        # Create matrix data structure and collect actual locations
        locations_data = {}
        actual_locations = set()

        # Month name mapping - matches your model's selection field
        month_mapping = {
            'january': 1, 'february': 2, 'march': 3, 'april': 4,
            'may': 5, 'june': 6, 'july': 7, 'august': 8,
            'september': 9, 'october': 10, 'november': 11, 'december': 12
        }

        # Process waste water records
        for record in waste_records:
            print(f"Processing record: {record.id}, Month: {record.select_month}, Year: {record.select_year}")

            for line in record.waste_water_disposal_ids:
                if line.project_location_id:  # Changed from project_location to project_location_id
                    # Handle project_location_id field properly (assuming it's a Many2one)
                    location = line.project_location_id.name.strip() if line.project_location_id.name else ""

                    if location:
                        actual_locations.add(location)

                        if location not in locations_data:
                            locations_data[location] = {}

                        # Get the month number from the selection
                        month_num = month_mapping.get(record.select_month, 1)
                        month_year = f"{record.select_year}_{month_num:02d}"

                        print(f"Month-Year key: {month_year}, Location: {location}")

                        if month_year not in locations_data[location]:
                            locations_data[location][month_year] = {'liters': 0, 'amount': 0}

                        try:
                            # Handle string fields properly
                            liters = float(line.liter) if line.liter and str(line.liter).strip() else 0
                            amount = float(line.amount) if line.amount and str(line.amount).strip() else 0

                            locations_data[location][month_year]['liters'] += liters
                            locations_data[location][month_year]['amount'] += amount
                            print(f"Added - Liters: {liters}, Amount: {amount}")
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
            # For now, use the start year (you can modify this logic as needed)
            year = start_date.year

            for month_num in range(1, 13):
                month_year = f"{year}_{month_num:02d}"

                if location in locations_data and month_year in locations_data[location]:
                    liters = locations_data[location][month_year]['liters']
                    amount = locations_data[location][month_year]['amount']
                else:
                    liters = 0
                    amount = 0

                # Write values (empty string for zero values to keep cells clean)
                sheet.write(row, col, liters if liters > 0 else '', number_format)
                sheet.write(row, col + 1, amount if amount > 0 else '', number_format)
                col += 2

            row += 1

        # Write totals row - Total Disposal (Liters only)
        sheet.write(row, 0, '', subheader_format)
        sheet.write(row, 1, 'Total Disposal', subheader_format)

        # Calculate and write totals for LITERS only
        col = 2
        year = start_date.year

        for month_num in range(1, 13):
            month_year = f"{year}_{month_num:02d}"
            total_liters = 0

            for location in locations_data:
                if month_year in locations_data[location]:
                    total_liters += locations_data[location][month_year]['liters']

            # Write liters total
            sheet.write(row, col, total_liters if total_liters > 0 else 0, subheader_format)
            # Write blank for amount column
            sheet.write(row, col + 1, '', subheader_format)
            col += 2

        # Add the second total row (Total Amount) - Amount only
        row += 1
        sheet.write(row, 0, '', subheader_format)
        sheet.write(row, 1, 'Total Amount', subheader_format)

        # Calculate and write totals for AMOUNT only
        col = 2
        for month_num in range(1, 13):
            month_year = f"{year}_{month_num:02d}"
            total_amount = 0

            for location in locations_data:
                if month_year in locations_data[location]:
                    total_amount += locations_data[location][month_year]['amount']

            # Write blank for liters column
            sheet.write(row, col, '', subheader_format)
            # Write amount total
            sheet.write(row, col + 1, total_amount if total_amount > 0 else 0, subheader_format)
            col += 2

        # Add note at the bottom
        row += 2
        note_format = workbook.add_format({
            'italic': True,
            'font_size': 8,
            'align': 'left',
            'valign': 'vcenter'
        })
        sheet.write(row, 0, 'Note: All quantities are in Liters', note_format)