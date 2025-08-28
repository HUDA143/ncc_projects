from odoo import models
from datetime import datetime


class WasteRecycleXlsxReport(models.AbstractModel):
    _name = 'report.rcmr.waste_recycle_xlsx_report'
    _inherit = 'report.report_xlsx.abstract'
    _description = 'Waste Recycle XLSX Report'

    def generate_xlsx_report(self, workbook, data, records):
        # Get data from wizard
        start_date = datetime.strptime(data['start_date'], '%Y-%m-%d').date()
        end_date = datetime.strptime(data['end_date'], '%Y-%m-%d').date()

        # Fetch waste recycle records based on date range
        domain = [
            ('effective_date', '>=', start_date),
            ('effective_date', '<=', end_date),
        ]

        waste_records = self.env['waste.recycle'].search(domain)

        # Create worksheet
        sheet = workbook.add_worksheet('Waste Recycle')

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
            'num_format': '0'
        })

        # Set column widths to match image
        sheet.set_column('A:A', 3)  # S#
        sheet.set_column('B:B', 25)  # Project/Location
        # Set columns for each material type (Paper, Wood, Metal, Plastic) for each month
        for col in range(2, 50):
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

        # Write main headers
        sheet.merge_range('B1:AP1', 'Resources Conservation Monitoring Register\n Waste Recycle', main_header_format)
        sheet.merge_range('AQ1:AX1',
                          'Document No: NCC.T&D.S.FRM.006.2-K\n Issue No: 0 \n Rev. No: 0 \n Effective Date: May 04 2023\n',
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
            # Merge 4 columns for each month (Paper, Wood, Metal, Plastic)
            sheet.merge_range(1, col, 1, col + 3, month, month_format)
            col += 4

        # Write sub-headers row 3 (index 2) - material types for each month
        sheet.write(2, 0, '', subheader_format)
        sheet.write(2, 1, '', subheader_format)

        col = 2
        for month in months:
            sheet.write(2, col, 'Paper', subheader_format)
            sheet.write(2, col + 1, 'Wood', subheader_format)
            sheet.write(2, col + 2, 'Metal', subheader_format)
            sheet.write(2, col + 3, 'Plastic', subheader_format)
            col += 4

        # Create matrix data structure and collect actual locations
        locations_data = {}
        actual_locations = set()

        # Month name mapping - matches your model's selection field
        month_mapping = {
            'january': 1, 'february': 2, 'march': 3, 'april': 4,
            'may': 5, 'june': 6, 'july': 7, 'august': 8,
            'september': 9, 'october': 10, 'november': 11, 'december': 12
        }

        # Process waste recycle records
        for record in waste_records:
            print(f"Processing record: {record.id}, Month: {record.select_month}, Year: {record.select_year}")

            for line in record.waste_recycle_ids:
                if line.project_location_id:
                    # FIXED: Handle project_location_id field properly (Many2one field)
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
                            'paper': 0,
                            'wood': 0,
                            'metal': 0,
                            'plastic': 0
                        }

                    try:
                        # FIXED: Handle string fields properly like in water consumption
                        paper = float(line.paper) if line.paper and str(line.paper).strip() else 0
                        wood = float(line.wood) if line.wood and str(line.wood).strip() else 0
                        metal = float(line.metal) if line.metal and str(line.metal).strip() else 0
                        plastic = float(line.plastic) if line.plastic and str(line.plastic).strip() else 0

                        locations_data[location][month_year]['paper'] += paper
                        locations_data[location][month_year]['wood'] += wood
                        locations_data[location][month_year]['metal'] += metal
                        locations_data[location][month_year]['plastic'] += plastic

                        print(f"Added - Paper: {paper}, Wood: {wood}, Metal: {metal}, Plastic: {plastic}")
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
            year = start_date.year

            for month_num in range(1, 13):
                month_year = f"{year}_{month_num:02d}"

                if location in locations_data and month_year in locations_data[location]:
                    paper = locations_data[location][month_year]['paper']
                    wood = locations_data[location][month_year]['wood']
                    metal = locations_data[location][month_year]['metal']
                    plastic = locations_data[location][month_year]['plastic']
                else:
                    paper = 0
                    wood = 0
                    metal = 0
                    plastic = 0

                # Write values (empty string for zero values to keep cells clean)
                sheet.write(row, col, paper if paper > 0 else '', number_format)
                sheet.write(row, col + 1, wood if wood > 0 else '', number_format)
                sheet.write(row, col + 2, metal if metal > 0 else '', number_format)
                sheet.write(row, col + 3, plastic if plastic > 0 else '', number_format)
                col += 4

            row += 1

        # Write totals row - Total for each material type
        sheet.write(row, 0, '', subheader_format)
        sheet.write(row, 1, 'Total', subheader_format)

        # Calculate and write totals for each material type
        col = 2
        year = start_date.year

        for month_num in range(1, 13):
            month_year = f"{year}_{month_num:02d}"
            total_paper = 0
            total_wood = 0
            total_metal = 0
            total_plastic = 0

            for location in locations_data:
                if month_year in locations_data[location]:
                    total_paper += locations_data[location][month_year]['paper']
                    total_wood += locations_data[location][month_year]['wood']
                    total_metal += locations_data[location][month_year]['metal']
                    total_plastic += locations_data[location][month_year]['plastic']

            # Write totals for each material type
            sheet.write(row, col, total_paper if total_paper > 0 else 0, subheader_format)
            sheet.write(row, col + 1, total_wood if total_wood > 0 else 0, subheader_format)
            sheet.write(row, col + 2, total_metal if total_metal > 0 else 0, subheader_format)
            sheet.write(row, col + 3, total_plastic if total_plastic > 0 else 0, subheader_format)
            col += 4

        # Add note at the bottom if needed
        row += 2
        note_format = workbook.add_format({
            'italic': True,
            'font_size': 8,
            'align': 'left',
            'valign': 'vcenter'
        })
        sheet.write(row, 0, 'Note: All quantities are in Kg', note_format)