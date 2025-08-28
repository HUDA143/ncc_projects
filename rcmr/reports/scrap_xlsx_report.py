from odoo import models
from datetime import datetime


class ScrapXlsxReport(models.AbstractModel):
    _name = 'report.rcmr.scrap_xlsx_report'
    _inherit = 'report.report_xlsx.abstract'
    _description = 'Scrap XLSX Report'

    def generate_xlsx_report(self, workbook, data, records):
        # Get data from wizard
        start_date = datetime.strptime(data['start_date'], '%Y-%m-%d').date()
        end_date = datetime.strptime(data['end_date'], '%Y-%m-%d').date()

        # Fetch scrap records based on date range
        domain = [
            ('effective_date', '>=', start_date),
            ('effective_date', '<=', end_date),
        ]

        scrap_records = self.env['rcmr.scrap'].search(domain)

        # Create worksheet
        sheet = workbook.add_worksheet('Scrap Report')

        # Define formats matching the water consumption report
        # NCC logo format
        ncc_format = workbook.add_format({
            'bold': True,
            'font_size': 16,
            'align': 'center',
            'valign': 'vcenter',
            'bg_color': '#FFD700',  # Yellow background (same as water)
            'border': 1,
            'font_color': 'black'
        })

        # Header formats
        main_header_format = workbook.add_format({
            'bold': True,
            'font_size': 12,
            'align': 'center',
            'valign': 'vcenter',
            'bg_color': '#FFFFFF',  # White background (same as water)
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
        # Set columns for each scrap type (6 columns per month: Wood, Empty Drum, Tyres, Filters, Battery, Used Oil)
        for col in range(2, 74):  # 12 months * 6 columns = 72 columns + 2 initial columns
            sheet.set_column(col, col, 8)

        # Write NCC logo (cell A1) - Only if image exists
        try:
            sheet.insert_image('A1', 'rcmr/static/img/ncc.jpeg', {
                'x_scale': 0.3,
                'y_scale': 0.3
            })
        except:
            # If image doesn't exist, write text instead
            sheet.write('A1', 'NCC', ncc_format)

        # Write main headers - adjust range for 6 columns per month
        sheet.merge_range('B1:BP1', 'Resources Conservation Monitoring Register\nScrap Report', main_header_format)
        sheet.merge_range('BQ1:BV1',
                          'Document No: NCC.T&D.S.FRM.006.5-K\nIssue No: 0\nRev. No: 0\nEffective Date: May 04 2023',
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
            # Merge 6 columns for each month (Wood, Empty Drum, Tyres, Filters, Battery, Used Oil)
            sheet.merge_range(1, col, 1, col + 5, month, month_format)
            col += 6

        # Write sub-headers row 3 (index 2) - scrap types for each month
        sheet.write(2, 0, '', subheader_format)
        sheet.write(2, 1, '', subheader_format)

        col = 2
        for month in months:
            sheet.write(2, col, 'Wood (Ton)', subheader_format)
            sheet.write(2, col + 1, 'Empty Drum (Pcs)', subheader_format)
            sheet.write(2, col + 2, 'Tyres (Pcs)', subheader_format)
            sheet.write(2, col + 3, 'Filters (Pcs)', subheader_format)
            sheet.write(2, col + 4, 'Battery (Pcs)', subheader_format)
            sheet.write(2, col + 5, 'Used Oil (Liters)', subheader_format)
            col += 6

        # Create matrix data structure and collect actual locations
        locations_data = {}
        actual_locations = set()

        # Month name mapping - same as water consumption report
        month_mapping = {
            'january': 1, 'february': 2, 'march': 3, 'april': 4,
            'may': 5, 'june': 6, 'july': 7, 'august': 8,
            'september': 9, 'october': 10, 'november': 11, 'december': 12
        }

        # Process scrap records
        for record in scrap_records:
            print(f"Processing record: {record.id}, Month: {record.select_month}, Year: {record.select_year}")

            for line in record.rcmr_scrap_ids:
                if line.project_location_id:  # FIXED: Use project_location_id (Many2one field)
                    # FIXED: Access the name of the Many2one field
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
                            'wood': 0,
                            'empty_drum': 0,
                            'tyres': 0,
                            'filters': 0,
                            'battery': 0,
                            'used_oil': 0
                        }

                    try:
                        # FIXED: Handle string fields properly (same as water consumption)
                        wood = float(line.wood) if line.wood and line.wood.strip() else 0
                        empty_drum = float(line.empty_drum) if line.empty_drum and line.empty_drum.strip() else 0
                        tyres = float(line.tyres) if line.tyres and line.tyres.strip() else 0
                        filters = float(line.filters) if line.filters and line.filters.strip() else 0
                        battery = float(line.battery) if line.battery and line.battery.strip() else 0
                        used_oil = float(line.used_oil) if line.used_oil and line.used_oil.strip() else 0

                        locations_data[location][month_year]['wood'] += wood
                        locations_data[location][month_year]['empty_drum'] += empty_drum
                        locations_data[location][month_year]['tyres'] += tyres
                        locations_data[location][month_year]['filters'] += filters
                        locations_data[location][month_year]['battery'] += battery
                        locations_data[location][month_year]['used_oil'] += used_oil

                        print(f"Added - Wood: {wood}, Empty Drum: {empty_drum}, Tyres: {tyres}, Filters: {filters}, Battery: {battery}, Used Oil: {used_oil}")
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
                    wood = locations_data[location][month_year]['wood']
                    empty_drum = locations_data[location][month_year]['empty_drum']
                    tyres = locations_data[location][month_year]['tyres']
                    filters = locations_data[location][month_year]['filters']
                    battery = locations_data[location][month_year]['battery']
                    used_oil = locations_data[location][month_year]['used_oil']
                else:
                    wood = empty_drum = tyres = filters = battery = used_oil = 0

                # Write values (empty string for zero values to keep cells clean)
                sheet.write(row, col, wood if wood > 0 else '', number_format)
                sheet.write(row, col + 1, empty_drum if empty_drum > 0 else '', number_format)
                sheet.write(row, col + 2, tyres if tyres > 0 else '', number_format)
                sheet.write(row, col + 3, filters if filters > 0 else '', number_format)
                sheet.write(row, col + 4, battery if battery > 0 else '', number_format)
                sheet.write(row, col + 5, used_oil if used_oil > 0 else '', number_format)
                col += 6

            row += 1

        # Write totals row - Total for each scrap type
        sheet.write(row, 0, '', subheader_format)
        sheet.write(row, 1, 'Total', subheader_format)

        # Calculate and write totals for each scrap type
        col = 2
        year = start_date.year

        for month_num in range(1, 13):
            month_year = f"{year}_{month_num:02d}"
            totals = {'wood': 0, 'empty_drum': 0, 'tyres': 0, 'filters': 0, 'battery': 0, 'used_oil': 0}

            for location in locations_data:
                if month_year in locations_data[location]:
                    for scrap_type in totals:
                        totals[scrap_type] += locations_data[location][month_year][scrap_type]

            # Write totals for each scrap type
            sheet.write(row, col, totals['wood'] if totals['wood'] > 0 else 0, subheader_format)
            sheet.write(row, col + 1, totals['empty_drum'] if totals['empty_drum'] > 0 else 0, subheader_format)
            sheet.write(row, col + 2, totals['tyres'] if totals['tyres'] > 0 else 0, subheader_format)
            sheet.write(row, col + 3, totals['filters'] if totals['filters'] > 0 else 0, subheader_format)
            sheet.write(row, col + 4, totals['battery'] if totals['battery'] > 0 else 0, subheader_format)
            sheet.write(row, col + 5, totals['used_oil'] if totals['used_oil'] > 0 else 0, subheader_format)
            col += 6

        # Add note at the bottom
        row += 2
        note_format = workbook.add_format({
            'italic': True,
            'font_size': 8,
            'align': 'left',
            'valign': 'vcenter'
        })
        sheet.write(row, 0, 'Note: Quantities are in respective units as shown in headers', note_format)