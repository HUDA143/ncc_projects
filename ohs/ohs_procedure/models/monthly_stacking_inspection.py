from datetime import datetime

from odoo import models, fields, api


class StackingInspection(models.Model):
    _name = 'monthly.stacking.inspection'
    _description = 'Monthly Stacking Inspection Checklist'

    name = fields.Char(string='Reference', readonly=True, default='New')
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    project_type = fields.Char(string='Project Type')
    contractor_name = fields.Char(string='Contractor Name')
    contract_no = fields.Char(string='Contract No.')
    date = fields.Date(string='Date of Inspection', default=fields.Date.today)

    inspection_line_ids = fields.One2many('monthly.stacking.inspection.line', 'stacking_id', string='Stacking Inspection')
    chemical_and_flammable_materials_ids = fields.One2many('chemical.and.flammable.materials.store', 'chemical_and_flammable_materials_id', string='Stacking Inspection')
    compressed_gas_cylinder_ids = fields.One2many('compressed.gas.cylinder.store', 'compressed_gas_cylinder_id', string='Stacking Inspection')
    outdoor_storage_ids = fields.One2many('outdoor.storage', 'outdoor_storage_id', string='Stacking Inspection')

    ohs_forms = fields.Char(string='OHS Forms')
    revision_number = fields.Char(string='Revision Number', default='0')
    revision_date = fields.Char(string='Revision Date', default=lambda self: datetime.now().strftime('%b %Y').upper())
    approved_by = fields.Char(string='Approved By')
    procedure_reference = fields.Char(string='Procedure Reference', default='OHS-PR-09-09-F26 (A)')

    # Inspection Information
    inspector_name = fields.Char(string='INSPECTOR NAME')
    site_manager_name = fields.Char(string='SITE MANAGER NAME')
    date_of_inspection = fields.Date(string='DATE OF INSPECTION')
    date_of_approval = fields.Date(string='DATE OF APPROVAL')
    inspector_signature = fields.Binary(string='Inspector Signature')
    manager_signature = fields.Binary(string='Manager Signature')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')



    # MISSING FIELDS FROM XML VIEW - Observations and Remarks
    observations = fields.Text(string='Observations & Recommendations')
    remarks = fields.Text(string='Remarks')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code('stacking.inspection') or 'New'
        return super(StackingInspection, self).create(vals_list)

    def action_print_report(self):
        """Print the safety signs report."""
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_monthly_stacking_inspection').report_action(self)


class StackingInspectionLine(models.Model):
    _name = 'monthly.stacking.inspection.line'
    _description = 'Monthly Stacking Inspection Checklist Line'

    # Electromechanical Store
    stacking_id = fields.Many2one('monthly.stacking.inspection', string='Stacking Inspection', required=True,
                                  ondelete='cascade')
    observations = fields.Text(string='Observations & Recommendations')
    remarks = fields.Text(string='Remarks')
    electromechanical_store= fields.Selection([
        ('em_base_uneven', 'Is base uneven and unable to sustain weight exerted by stacks?'),
        ('em_stacking_neat', 'Are stacking neat and arranged?'),
        ('em_hazardous_materials', 'Are stacking free from hazardous materials?'),
        ('em_articles_consistent', 'Are articles consistently of the same size, shape, and mass?'),
        ('em_storage_demarcated', 'Are storage areas demarcated?'),
        ('em_pallets_condition', 'Are pallets and containers in good condition?'),
        ('em_stacks_stable', 'Is stacking stable?'),
        ('em_collapse_danger', 'Are stacks in danger of collapsing?'),
        ('em_items_labeled', 'Are stored items clearly identified and labeled?'),
        ('em_cabinets_sills', 'Are staking over cabinets and windows sills?'),
        ('em_stacking_height', 'Is staking height as per standard (3 times width)?'),
        ('em_height_displayed', 'Is stack heights displayed?'),
        ('em_safe_access', 'Is safe access and egress provided?'),
        ('em_appropriate_ladder', 'Is appropriate ladder or lift provided to gain access to stacks?'),
        ('em_clearance', 'Is adequate clearance provided from power source, firefighting equipment, lighting, ventilation, sprinkler or detectors (minimum 1m clearance)'),
        ],string ="Electromechanical Store")
    true_false = fields.Selection([
        ('yes', 'YES'),
        ('no', 'NO'),
        ('na', 'NA')
        ],string="Yes or No pr NA")
class ChemicalFlammableMaterialsStore(models.Model):
    _name = 'chemical.and.flammable.materials.store'
    _description = 'Chemical & Flammable Materials Store'

    chemical_and_flammable_materials_id = fields.Many2one('stacking.inspection', string='Stacking Inspection', required=True,
                                  ondelete='cascade')
    observations = fields.Text(string='Observations & Recommendations')
    remarks = fields.Text(string='Remarks')
    true_false = fields.Selection([
        ('yes', 'YES'),
        ('no', 'NO'),
        ('na', 'NA')
    ], string="Yes or No pr NA")
    chemical_and_flammable_materials = fields.Selection([
        ('ch_chemical_compatibility', 'Are all chemical stored according to SDS and compatibility table?'),
        ('ch_ventilation_lighting', 'Are stores equipped with proper ventilation and lighting?'),
        ('ch_entrance_indication', 'Is clear indication provided outside entrance door of the chemical store?'),
        ('ch_metal_cabinet', 'Are all chemical & flammable liquids stored in a metal cupboard?'),
        ('ch_doors_ventilation', 'Are the store is equipped with doors and guarded ventilation holes?'),
        ('ch_items_labeled', 'Are all chemical items clearly labeled?'),
        ('ch_flammable_separate',
         'Are all flammable liquid stored separately without combustible packing materials like wood, rags, carton boxes, etc.?'),
        ('ch_warning_signs',
         'Are appropriate signages posted like "No open flames" and "No smoking" at the chemical store?'),
        ('ch_firefighting_equipment',
         'Are sufficient numbers of the correct fire-fighting equipment (fire extinguisher, smoke detector, etc.) available in the chemical store?'),
        ('ch_msds_available', 'Are all MSDS, emergency and first aid instructions available in store?'),
    ], string="Chemical & Flammable Materials Store")
class CompressedGasCylinderStore(models.Model):
    _name = 'compressed.gas.cylinder.store'
    _description = 'Compressed Gas Cylinder Store'
    compressed_gas_cylinder_id = fields.Many2one('monthly.stacking.inspection', string='Stacking Inspection', required=True,
                                  ondelete='cascade')
    observations = fields.Text(string='Observations & Recommendations')
    remarks = fields.Text(string='Remarks')
    true_false = fields.Selection([
        ('yes', 'YES'),
        ('no', 'NO'),
        ('na', 'NA')
    ], string="Yes or No pr NA")
    compressed_gas_cylinder = fields.Selection([
        ('cg_entrance_indication', 'Is clear indication provided outside entrance door of the store?'),
        ('cg_doors_and_gauze', 'Are the store is equipped with doors and gauzed ventilation holes?'),
        ('cg_proper_ventilation_equipment', 'Are stores equipped with proper ventilation equipment’s and lighting?'),
        ('cg_clamps_and_chains',
         'Are all cylinders, stored, securely in an upright (vertical) position and fixed with clamps and chains?'),
        ('cg_gas_cylinder', 'Are all gas cylinder clearly labelled?'),
        ('cg_appropriate_signages',
         'Are appropriate signages posted like "No open flames" and "No smoking" in the store?'),
        ('cg_Oxygen_and_acetylene_gas',
         'Are Oxygen and acetylene gas cylinders separately stored for minimum 20 feet (6.5 m)?'),
        ('cg_empty_compressed', 'Are empty compressed gas cylinders stored separately from filled one?'),
        ('cg_msds', 'Are all MSDS, emergency and first aid instructions available at store?'),
    ], string="Compressed Gas Cylinder Store")
class OutdoorStorage(models.Model):
    _name = 'outdoor.storage'
    _description = 'Outdoor Storage'
    outdoor_storage_id = fields.Many2one('monthly.stacking.inspection', string='Stacking Inspection', required=True,
                                  ondelete='cascade')
    observations = fields.Text(string='Observations & Recommendations')
    remarks = fields.Text(string='Remarks')
    true_false = fields.Selection([
        ('yes', 'YES'),
        ('no', 'NO'),
        ('na', 'NA')
    ], string="Yes or No pr NA")
    outdoor_storage = fields.Selection([
        ('out_storage_demarcated', 'Are the storage area demarcated as per standard?'),
        ('out_items_stacked',
         'Are all items properly stacked, organized, and maintained the 1:3 ratio base dimension?'),
        ('out_stack_yard', 'Is stack yard located in high level area, free from rain-water accumulation?'),
        ('out_adequate_lighting', 'Is stack yard provided with adequate lighting?'),
        ('out_weather_protection',
         'Are stacked materials protected with adequate protection from atmospheric conditions & adverse weather?'),
        ('out_safe_access', 'Is appropriate access and egress provided for pedestrian and equipment?'),
        ('out_firefighting',
         'Are sufficient numbers of the correct fire-fighting equipment (fire extinguisher, smoke detector, etc.) available in the stack yard?'),
    ], string="Outdoor Storage")
