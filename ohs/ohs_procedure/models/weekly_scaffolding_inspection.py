from odoo import models, fields, api


class ScaffoldInspection(models.Model):
    _name = 'weekly.scaffold.inspection'
    _description = 'Weekly Scaffold Inspection'
    _order = 'inspection_date desc'

    name = fields.Char(string='Inspection Reference', required=True, copy=False, readonly=True, default='New')

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    # Inspection Details
    inspection_date = fields.Date(string='Inspection Date', default=fields.Date.context_today)
    inspector_id = fields.Many2one('res.users', string='Inspector', default=lambda self: self.env.user)
    area_manager_id = fields.Many2one('res.users', string='Area Manager')

    # Inspection Items
    inspection_line_ids = fields.One2many(
        'weekly.scaffold.inspection.line',
        'inspection_id',
        string='Inspection Items',
        auto_join=True  # This ensures proper tracking of changes
    )

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('weekly.scaffold.inspection') or 'New'
        inspection = super(ScaffoldInspection, self).create(vals)
        inspection._create_default_inspection_lines()
        return inspection

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_weekly_scaffold_inspection').report_action(self)

    def _create_default_inspection_lines(self):
        inspection_items = [
            # FOUNDATIONS
            ('foundations', 'Ground, firm, and level? (Capable of carrying a load)'),
            ('foundations', 'Sole plates used? (at least 225 mm wide x 45 mm thick)'),
            ('foundations', 'Are the base plates/jacks in good condition and fitted?'),

            # TIES AND BRACING
            ('ties_bracing', 'Secured to the structure? (Where practical)'),
            ('ties_bracing', 'Correct type and quantity used?'),
            ('ties_bracing', 'Evenly spaced and resist movement?'),
            ('ties_bracing', 'Ledger bracing at right angles to the structure?'),
            ('ties_bracing', 'Diagonal bracing parallel and evenly spaced?'),
            ('ties_bracing', 'Correct type and quantity used? (Inner and outer)'),

            # PLATFORMS
            ('platforms', 'All boards inspected for defects? (275 mm wide X 38 mm thick)'),
            ('platforms', 'Working area completely boarded over?'),
            ('platforms', 'All boards rest squarely and are secured to supports?'),
            ('platforms', 'Higher than 2 m; handrails secured? (900 mm high)'),
            ('platforms', 'Toe boards secured? (150 mm high timber, 25 mm thick)'),
            ('platforms', 'Guard rails and toe boards on all sides except the side facing the structure?'),

            # SCAFF TAGS
            ('scaff_tags', 'Correct Scaff tag applied and information up to date'),

            # ACCESS
            ('access', 'Safe access provided?'),
            ('access', 'Ladders are in good condition, secured, extending 900 mm above the platform?'),

            # DESIGN
            ('design', 'Structure comply with the design specifications?'),

            # OTHER
            ('other', ''),
        ]

        lines_to_create = []
        sequence = 1
        for category, description in inspection_items:
            lines_to_create.append({
                'inspection_id': self.id,
                'category': category,
                'description': description,
                'sequence': sequence,
            })
            sequence += 1

        # Create all lines at once for better performance
        self.env['weekly.scaffold.inspection.line'].create(lines_to_create)


class ScaffoldInspectionLine(models.Model):
    _name = 'weekly.scaffold.inspection.line'
    _description = 'Scaffold Inspection Line'
    _order = 'sequence, id'

    inspection_id = fields.Many2one(
        'weekly.scaffold.inspection',
        string='Inspection',
        ondelete='cascade',
        required=True,
        index=True  # Improves performance for queries
    )
    sequence = fields.Integer(string='Sequence', default=10)

    category = fields.Selection([
        ('foundations', 'FOUNDATIONS'),
        ('ties_bracing', 'TIES AND BRACING'),
        ('platforms', 'PLATFORMS'),
        ('scaff_tags', 'SCAFF TAGS'),
        ('access', 'ACCESS'),
        ('design', 'DESIGN'),
        ('other', 'OTHER')
    ], string='Category', required=True)

    description = fields.Text(string='Item Description & Reference', required=True)

    # Inspection Results
    result_yes = fields.Boolean(string='Yes')
    result_no = fields.Boolean(string='No')
    result_na = fields.Boolean(string='N/A')

    observation = fields.Text(string='Observation & Recommendation')
    due_date = fields.Date(string='Due Date')
    responsible_person = fields.Char(string='Responsible Person')
    closed_out = fields.Boolean(string='Closed Out')

    @api.onchange('result_yes', 'result_no', 'result_na')
    def _onchange_results(self):
        """Automatically save the record when any result field changes"""
        if self.inspection_id and any([self.result_yes, self.result_no, self.result_na]):
            # Ensure only one result is selected
            if self.result_yes:
                self.result_no = False
                self.result_na = False
            elif self.result_no:
                self.result_yes = False
                self.result_na = False
            elif self.result_na:
                self.result_yes = False
                self.result_no = False

            # Save the record immediately
            self._origin.write({
                'result_yes': self.result_yes,
                'result_no': self.result_no,
                'result_na': self.result_na,
            })

    @api.onchange('observation', 'due_date', 'responsible_person', 'closed_out')
    def _onchange_other_fields(self):
        """Automatically save when other fields change"""
        if self.inspection_id and self._origin:
            self._origin.write({
                'observation': self.observation,
                'due_date': self.due_date,
                'responsible_person': self.responsible_person,
                'closed_out': self.closed_out,
            })