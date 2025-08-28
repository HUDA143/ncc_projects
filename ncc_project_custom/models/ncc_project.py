# -*- coding: utf-8 -*-
from odoo import api, fields, models, _


class NCCProjectData(models.Model):
    _name = 'ncc.project.data'
    _rec_name = 'name'

    name = fields.Char(string="Name")
    project_id = fields.Many2one('project.project', string="Project")
    contract_no = fields.Char(string="Contract No.")
    project_scope_id = fields.Many2one('ncc.project.scope', string="Project Scope")
    project_region_id = fields.Many2one('ncc.project.region', string="Region")
    pjt_year = fields.Char(string="Year")
    manning_level_ids = fields.One2many('manning.level.line', 'ncc_project_id', string="Manning Levels")
    proactive_indicators_ids = fields.One2many('proactive.indicators', 'ncc_project_id', string="Proactive Indicators")
    reactive_indicators_ids = fields.One2many('reactive.indicators', 'ncc_project_id', string="Reactive Indicators")
    general_status_ids = fields.One2many('general.status', 'ncc_project_id', string="General Status")
    training_certification_ids = fields.One2many('training.certificate', 'ncc_project_id', string="Training & Certifcation")
    pjt_remark_ids = fields.One2many('project.remarks', 'ncc_project_id', string="Remarks")

    def action_report_xlsx(self):
        """Generate XLSX report for the project"""
        return {
            'type': 'ir.actions.report',
            'report_name': 'ncc_project.ncc_project_xlsx',
            'report_type': 'xlsx',
            'data': {'project_ids': self.ids},
            'context': self.env.context,
        }


    @api.model
    def create(self, vals):
        res = super().create(vals)
        res.name = res.project_id.name + '/' + res.pjt_year
        if res.manning_level_ids:
            manning = res.manning_level_ids.create_update_dashboard()
        if res.proactive_indicators_ids:
            proactive = res.proactive_indicators_ids.create_update_proactive_dashboard()
        if res.reactive_indicators_ids:
            reactive = res.reactive_indicators_ids.create_update_reactive_dashboard()
        if res.general_status_ids:
            general_status = res.general_status_ids.create_update_general_status()
        if res.training_certification_ids:
            training_certificate = res.training_certification_ids.create_update_training_certificate()
        return res

    def write(self, vals):
        res = super().write(vals)
        if vals.get('manning_level_ids'):
            manning_lvl = self.env['manning.level.line'].search([('ncc_project_id','=',self.id)]).create_update_dashboard()
        if vals.get('proactive_indicators_ids'):
            proactive = self.env['proactive.indicators'].search([('ncc_project_id','=',self.id)]).create_update_proactive_dashboard()
        if vals.get('reactive_indicators_ids'):
            reactive = self.env['reactive.indicators'].search([('ncc_project_id','=',self.id)]).create_update_reactive_dashboard()
        if vals.get('general_status_ids'):
            general_status = self.env['general.status'].search([('ncc_project_id','=',self.id)]).create_update_general_status()
        if vals.get('training_certification_ids'):
            training_certificate = self.env['training.certificate'].search([('ncc_project_id','=',self.id)]).create_update_training_certificate()
        return res

class manningLevelLine(models.Model):
    _name = 'manning.level.line'

    ncc_project_id = fields.Many2one('ncc.project.data', string="project")
    month_sel = fields.Selection([('January', 'January'), ('February', 'February'), ('March', 'March'), ('April', 'April'),
                                  ('May', 'May'),  ('June', 'June'),  ('July', 'July'), ('August', 'August'),
                                  ('September', 'September'), ('October', 'October'), ('November', 'November'),
                                  ('December', 'December')
                                  ])
    manhours_ncc = fields.Float(string="Manhours - NCC")
    manpower_ncc = fields.Float(string="Manpower - NCC")
    manhours_subcon = fields.Float(string="Manhours - Subcon")
    manpower_subcon = fields.Float(string="Manpower - Subcon")
    total_managers_site = fields.Float(string="Total number of Managers on site")
    total_engineers_site = fields.Float(string="Total number of Engineers on site")
    total_supervisors_site = fields.Float(string="Total number of Supervisors on site")
    total_manpower = fields.Float(string="Manpower - Total", compute="compute_total_manpower", store=True)
    total_manhours = fields.Float(string="Manhours - Total", compute="compute_total_manhours", store=True)
    total_hse_staff_site = fields.Float(string="Total number of HSE Staff on site", compute="compute_total_hse_staff_site", store=True)
    ncc_hse_staff = fields.Float(string="NCC HSE Staff")
    ncc_hired_hse_staff = fields.Float(string="NCC Hired HSE Staff")
    subcon_hse_staff = fields.Float(string="Subcon HSE Staff")
    pjt_year = fields.Char(string="Year", related='ncc_project_id.pjt_year')

    @api.depends('manpower_ncc', 'manpower_subcon')
    def compute_total_manpower(self):
        for rec in self:
            rec.total_manpower = rec.manpower_ncc + rec.manpower_subcon

    @api.depends('manhours_ncc', 'manhours_subcon')
    def compute_total_manhours(self):
        for rec in self:
            rec.total_manhours = rec.manhours_ncc + rec.manhours_subcon

    @api.depends('ncc_hse_staff', 'ncc_hired_hse_staff', 'subcon_hse_staff')
    def compute_total_hse_staff_site(self):
        for rec in self:
            rec.total_hse_staff_site = rec.ncc_hse_staff + rec.ncc_hired_hse_staff + rec.subcon_hse_staff

    def create_total_manhours(self, month_month, project_id, total_manhours):
        dash = self.env['ncc.project.dashboard'].search([('ncc_project_id', '=', project_id.id),('dash_main_title', '=', 'Manning Level'),
                                                  ('dashboard_title', '=', 'Manhours - Total'), ('pjt_year', '=', self.pjt_year)])
        if dash:
            dash.write({month_month:total_manhours})
        else:
            vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'Manning Level',
                     'dashboard_title': "Manhours - Total",
                     month_month: total_manhours}
            self.env['ncc.project.dashboard'].create(vals)

    def create_total_manpower(self, month_month, project_id, total_manpower):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Manning Level'),
             ('dashboard_title', '=', 'Manpower - Total'), ('pjt_year', '=', self.pjt_year)])
        if dash:
            dash.write({month_month: total_manpower})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Manning Level',
                    'dashboard_title': "Manpower - Total",
                    month_month: total_manpower}
            self.env['ncc.project.dashboard'].create(vals)

    def create_manhours_ncc(self, month_month, project_id, manhours_ncc):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Manning Level'),
             ('dashboard_title', '=', 'Manhours - NCC'), ('pjt_year', '=', self.pjt_year)])
        if dash:
            dash.write({month_month: manhours_ncc})
        else:
             vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'Manning Level',
                     'dashboard_title': "Manhours - NCC",
                     month_month: manhours_ncc}
             self.env['ncc.project.dashboard'].create(vals)

    def create_manpower_ncc(self, month_month, project_id, manpower_ncc):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Manning Level'),
             ('dashboard_title', '=', 'Manpower - NCC'), ('pjt_year', '=', self.pjt_year)])
        if dash:
            dash.write({month_month: manpower_ncc})
        else:
             vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'Manning Level',
                     'dashboard_title': "Manpower - NCC",
                     month_month: manpower_ncc}
             self.env['ncc.project.dashboard'].create(vals)

    def create_manhours_subcon(self,month_month, project_id, manhours_subcon):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Manning Level'),
             ('dashboard_title', '=', 'Manhours - Subcon'), ('pjt_year', '=', self.pjt_year)])
        if dash:
            dash.write({month_month: manhours_subcon})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Manning Level',
                    'dashboard_title': "Manhours - Subcon",
                    month_month: manhours_subcon}
            self.env['ncc.project.dashboard'].create(vals)

    def create_manpower_subcon(self,month_month, project_id, manpower_subcon):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Manning Level'),
             ('dashboard_title', '=', 'Manpower - Subcon'), ('pjt_year', '=', self.pjt_year)])
        if dash:
            dash.write({month_month: manpower_subcon})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Manning Level',
                    'dashboard_title': "Manpower - Subcon",
                    month_month: manpower_subcon}
            self.env['ncc.project.dashboard'].create(vals)

    def create_total_managers_site(self, month_month, project_id, total_managers_site):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Manning Level'),
             ('dashboard_title', '=', 'Total number of Managers on site'), ('pjt_year', '=', self.pjt_year)])
        if dash:
            dash.write({month_month: total_managers_site})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Manning Level',
                    'dashboard_title': "Total number of Managers on site",
                    month_month: total_managers_site}
            self.env['ncc.project.dashboard'].create(vals)

    def create_total_engineers_site(self, month_month, project_id, total_engineers_site):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Manning Level'),
             ('dashboard_title', '=', 'Total number of Engineers on site'), ('pjt_year', '=', self.pjt_year)])
        if dash:
            dash.write({month_month: total_engineers_site})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Manning Level',
                    'dashboard_title': "Total number of Engineers on site",
                    month_month: total_engineers_site}
            self.env['ncc.project.dashboard'].create(vals)

    def create_total_supervi_site(self,month_month, project_id, total_supervisors_site):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Manning Level'),
             ('dashboard_title', '=', 'Total number of Supervisors on site'), ('pjt_year', '=', self.pjt_year)])
        if dash:
            dash.write({month_month: total_supervisors_site})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Manning Level',
                    'dashboard_title': "Total number of Supervisors on site",
                    month_month: total_supervisors_site}
            self.env['ncc.project.dashboard'].create(vals)

    def create_total_hse_staff_site(self,month_month, project_id, total_hse_staff_site):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Manning Level'),
             ('dashboard_title', '=', 'Total number of HSE Staff on site'), ('pjt_year', '=', self.pjt_year)])
        if dash:
            dash.write({month_month: total_hse_staff_site})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Manning Level',
                    'dashboard_title': "Total number of HSE Staff on site",
                    month_month: total_hse_staff_site}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ncc_hse_staff(self, month_month, project_id, ncc_hse_staff):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Manning Level'),
             ('dashboard_title', '=', 'NCC HSE Staff'), ('pjt_year', '=', self.pjt_year)])
        if dash:
            dash.write({month_month: ncc_hse_staff})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Manning Level',
                    'dashboard_title': "NCC HSE Staff",
                    month_month: ncc_hse_staff}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ncc_hired_hse_staff(self, month_month, project_id, ncc_hired_hse_staff):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Manning Level'),
             ('dashboard_title', '=', 'NCC Hired HSE Staff'), ('pjt_year', '=', self.pjt_year)])
        if dash:
            dash.write({month_month: ncc_hired_hse_staff})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Manning Level',
                    'dashboard_title': "NCC Hired HSE Staff",
                    month_month: ncc_hired_hse_staff}
            self.env['ncc.project.dashboard'].create(vals)

    def create_subcon_hse_staff(self, month_month, project_id, rsubcon_hse_staff):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Manning Level'),
             ('dashboard_title', '=', 'Subcon HSE Staff'), ('pjt_year', '=', self.pjt_year)])
        if dash:
            dash.write({month_month: rsubcon_hse_staff})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Manning Level',
                    'dashboard_title': "Subcon HSE Staff",
                    month_month: rsubcon_hse_staff}
            self.env['ncc.project.dashboard'].create(vals)

    def create_update_dashboard(self):
        for res in self:
            if res.month_sel == 'January':
                month_month = 'january_month'
                res.create_total_manhours(month_month,res.ncc_project_id,res.total_manhours)
                res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
                res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
                res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
                res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
                res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
                res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
                res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
                res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
                res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
                res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
                res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
                res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            elif res.month_sel == 'February':
                month_month = 'february_month'
                res.create_total_manhours(month_month, res.ncc_project_id, res.total_manhours)
                res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
                res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
                res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
                res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
                res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
                res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
                res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
                res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
                res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
                res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
                res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
                res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            elif res.month_sel == 'March':
                month_month = 'march_month'
                res.create_total_manhours(month_month, res.ncc_project_id, res.total_manhours)
                res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
                res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
                res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
                res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
                res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
                res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
                res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
                res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
                res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
                res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
                res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
                res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            elif res.month_sel == 'April':
                month_month = 'april_month'
                res.create_total_manhours(month_month, res.ncc_project_id, res.total_manhours)
                res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
                res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
                res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
                res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
                res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
                res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
                res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
                res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
                res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
                res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
                res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
                res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            elif res.month_sel == 'May':
                month_month = 'may_month'
                res.create_total_manhours(month_month, res.ncc_project_id, res.total_manhours)
                res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
                res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
                res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
                res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
                res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
                res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
                res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
                res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
                res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
                res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
                res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
                res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            elif res.month_sel == 'June':
                month_month = 'june_month'
                res.create_total_manhours(month_month, res.ncc_project_id, res.total_manhours)
                res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
                res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
                res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
                res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
                res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
                res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
                res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
                res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
                res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
                res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
                res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
                res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            elif res.month_sel == 'July':
                month_month = 'july_month'
                res.create_total_manhours(month_month, res.ncc_project_id, res.total_manhours)
                res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
                res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
                res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
                res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
                res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
                res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
                res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
                res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
                res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
                res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
                res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
                res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            elif res.month_sel == 'August':
                month_month = 'august_month'
                res.create_total_manhours(month_month, res.ncc_project_id, res.total_manhours)
                res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
                res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
                res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
                res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
                res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
                res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
                res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
                res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
                res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
                res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
                res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
                res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            elif res.month_sel == 'September':
                month_month = 'september_month'
                res.create_total_manhours(month_month, res.ncc_project_id, res.total_manhours)
                res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
                res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
                res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
                res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
                res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
                res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
                res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
                res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
                res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
                res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
                res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
                res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            elif res.month_sel == 'October':
                month_month = 'october_month'
                res.create_total_manhours(month_month, res.ncc_project_id, res.total_manhours)
                res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
                res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
                res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
                res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
                res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
                res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
                res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
                res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
                res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
                res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
                res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
                res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            elif res.month_sel == 'November':
                month_month = 'november_month'
                res.create_total_manhours(month_month, res.ncc_project_id, res.total_manhours)
                res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
                res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
                res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
                res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
                res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
                res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
                res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
                res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
                res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
                res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
                res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
                res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            elif res.month_sel == 'December':
                month_month = 'december_month'
                res.create_total_manhours(month_month, res.ncc_project_id, res.total_manhours)
                res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
                res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
                res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
                res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
                res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
                res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
                res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
                res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
                res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
                res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
                res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
                res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            # Total Manpower
            # if res.month_sel == 'January':
            #     month_month = 'january_month'
            #     res.create_total_manpower(month_month,res.ncc_project_id,res.total_manpower)
            # elif res.month_sel == 'February':
            #     month_month = 'february_month'
            #     res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
            # elif res.month_sel == 'March':
            #     month_month = 'march_month'
            #     res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
            # elif res.month_sel == 'April':
            #     month_month = 'april_month'
            #     res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
            # elif res.month_sel == 'May':
            #     month_month = 'may_month'
            #     res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
            # elif res.month_sel == 'June':
            #     month_month = 'june_month'
            #     res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
            # elif res.month_sel == 'July':
            #     month_month = 'july_month'
            #     res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
            # elif res.month_sel == 'August':
            #     month_month = 'august_month'
            #     res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
            # elif res.month_sel == 'September':
            #     month_month = 'september_month'
            #     res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
            # elif res.month_sel == 'October':
            #     month_month = 'october_month'
            #     res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
            # elif res.month_sel == 'November':
            #     month_month = 'november_month'
            #     res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
            # elif res.month_sel == 'December':
            #     month_month = 'december_month'
            #     res.create_total_manpower(month_month, res.ncc_project_id, res.total_manpower)
            # Manhours NCC
            # if res.month_sel == 'January':
            #     month_month = 'january_month'
            #     res.create_manhours_ncc(month_month,res.ncc_project_id,res.manhours_ncc)
            # elif res.month_sel == 'February':
            #     month_month = 'february_month'
            #     res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
            # elif res.month_sel == 'March':
            #     month_month = 'march_month'
            #     res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
            # elif res.month_sel == 'April':
            #     month_month = 'april_month'
            #     res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
            # elif res.month_sel == 'May':
            #     month_month = 'may_month'
            #     res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
            # elif res.month_sel == 'June':
            #     month_month = 'june_month'
            #     res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
            # elif res.month_sel == 'July':
            #     month_month = 'july_month'
            #     res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
            # elif res.month_sel == 'August':
            #     month_month = 'august_month'
            #     res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
            # elif res.month_sel == 'September':
            #     month_month = 'september_month'
            #     res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
            # elif res.month_sel == 'October':
            #     month_month = 'october_month'
            #     res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
            # elif res.month_sel == 'November':
            #     month_month = 'november_month'
            #     res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
            # elif res.month_sel == 'December':
            #     month_month = 'december_month'
            #     res.create_manhours_ncc(month_month, res.ncc_project_id, res.manhours_ncc)
            # manpower_ncc
            # if res.month_sel == 'January':
            #     month_month = 'january_month'
            #     res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
            # elif res.month_sel == 'February':
            #     month_month = 'february_month'
            #     res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
            # elif res.month_sel == 'March':
            #     month_month = 'march_month'
            #     res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
            # elif res.month_sel == 'April':
            #     month_month = 'april_month'
            #     res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
            # elif res.month_sel == 'May':
            #     month_month = 'may_month'
            #     res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
            # elif res.month_sel == 'June':
            #     month_month = 'june_month'
            #     res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
            # elif res.month_sel == 'July':
            #     month_month = 'july_month'
            #     res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
            # elif res.month_sel == 'August':
            #     month_month = 'august_month'
            #     res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
            # elif res.month_sel == 'September':
            #     month_month = 'september_month'
            #     res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
            # elif res.month_sel == 'October':
            #     month_month = 'october_month'
            #     res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
            # elif res.month_sel == 'November':
            #     month_month = 'november_month'
            #     res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)
            # elif res.month_sel == 'December':
            #     month_month = 'december_month'
            #     res.create_manpower_ncc(month_month, res.ncc_project_id, res.manpower_ncc)

            # Manhours - Subcon
            # if res.month_sel == 'January':
            #     month_month = 'january_month'
            #     res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
            # elif res.month_sel == 'February':
            #     month_month = 'february_month'
            #     res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
            # elif res.month_sel == 'March':
            #     month_month = 'march_month'
            #     res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
            # elif res.month_sel == 'April':
            #     month_month = 'april_month'
            #     res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
            # elif res.month_sel == 'May':
            #     month_month = 'may_month'
            #     res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
            # elif res.month_sel == 'June':
            #     month_month = 'june_month'
            #     res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
            # elif res.month_sel == 'July':
            #     month_month = 'july_month'
            #     res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
            # elif res.month_sel == 'August':
            #     month_month = 'august_month'
            #     res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
            # elif res.month_sel == 'September':
            #     month_month = 'september_month'
            #     res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
            # elif res.month_sel == 'October':
            #     month_month = 'october_month'
            #     res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
            # elif res.month_sel == 'November':
            #     month_month = 'november_month'
            #     res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)
            # elif res.month_sel == 'December':
            #     month_month = 'december_month'
            #     res.create_manhours_subcon(month_month, res.ncc_project_id, res.manhours_subcon)

            # Manpower - Subcon
            # if res.month_sel == 'January':
            #     month_month = 'january_month'
            #     res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
            # elif res.month_sel == 'February':
            #     month_month = 'february_month'
            #     res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
            # elif res.month_sel == 'March':
            #     month_month = 'march_month'
            #     res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
            # elif res.month_sel == 'April':
            #     month_month = 'april_month'
            #     res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
            # elif res.month_sel == 'May':
            #     month_month = 'may_month'
            #     res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
            # elif res.month_sel == 'June':
            #     month_month = 'june_month'
            #     res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
            # elif res.month_sel == 'July':
            #     month_month = 'july_month'
            #     res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
            # elif res.month_sel == 'August':
            #     month_month = 'august_month'
            #     res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
            # elif res.month_sel == 'September':
            #     month_month = 'september_month'
            #     res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
            # elif res.month_sel == 'October':
            #     month_month = 'october_month'
            #     res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
            # elif res.month_sel == 'November':
            #     month_month = 'november_month'
            #     res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)
            # elif res.month_sel == 'December':
            #     month_month = 'december_month'
            #     res.create_manpower_subcon(month_month, res.ncc_project_id, res.manpower_subcon)

            # Total number of Managers on site
            # if res.month_sel == 'January':
            #     month_month = 'january_month'
            #     res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
            # elif res.month_sel == 'February':
            #     month_month = 'february_month'
            #     res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
            # elif res.month_sel == 'March':
            #     month_month = 'march_month'
            #     res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
            # elif res.month_sel == 'April':
            #     month_month = 'april_month'
            #     res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
            # elif res.month_sel == 'May':
            #     month_month = 'may_month'
            #     res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
            # elif res.month_sel == 'June':
            #     month_month = 'june_month'
            #     res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
            # elif res.month_sel == 'July':
            #     month_month = 'july_month'
            #     res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
            # elif res.month_sel == 'August':
            #     month_month = 'august_month'
            #     res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
            # elif res.month_sel == 'September':
            #     month_month = 'september_month'
            #     res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
            # elif res.month_sel == 'October':
            #     month_month = 'october_month'
            #     res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
            # elif res.month_sel == 'November':
            #     month_month = 'november_month'
            #     res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)
            # elif res.month_sel == 'December':
            #     month_month = 'december_month'
            #     res.create_total_managers_site(month_month, res.ncc_project_id, res.total_managers_site)

            # Total number of Engineers on site
            # if res.month_sel == 'January':
            #     month_month = 'january_month'
            #     res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
            # elif res.month_sel == 'February':
            #     month_month = 'february_month'
            #     res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
            # elif res.month_sel == 'March':
            #     month_month = 'march_month'
            #     res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
            # elif res.month_sel == 'April':
            #     month_month = 'april_month'
            #     res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
            # elif res.month_sel == 'May':
            #     month_month = 'may_month'
            #     res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
            # elif res.month_sel == 'June':
            #     month_month = 'june_month'
            #     res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
            # elif res.month_sel == 'July':
            #     month_month = 'july_month'
            #     res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
            # elif res.month_sel == 'August':
            #     month_month = 'august_month'
            #     res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
            # elif res.month_sel == 'September':
            #     month_month = 'september_month'
            #     res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
            # elif res.month_sel == 'October':
            #     month_month = 'october_month'
            #     res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
            # elif res.month_sel == 'November':
            #     month_month = 'november_month'
            #     res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)
            # elif res.month_sel == 'December':
            #     month_month = 'december_month'
            #     res.create_total_engineers_site(month_month, res.ncc_project_id, res.total_engineers_site)

            # Total number of Supervisors on site
            # if res.month_sel == 'January':
            #     month_month = 'january_month'
            #     res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
            # elif res.month_sel == 'February':
            #     month_month = 'february_month'
            #     res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
            # elif res.month_sel == 'March':
            #     month_month = 'march_month'
            #     res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
            # elif res.month_sel == 'April':
            #     month_month = 'april_month'
            #     res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
            # elif res.month_sel == 'May':
            #     month_month = 'may_month'
            #     res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
            # elif res.month_sel == 'June':
            #     month_month = 'june_month'
            #     res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
            # elif res.month_sel == 'July':
            #     month_month = 'july_month'
            #     res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
            # elif res.month_sel == 'August':
            #     month_month = 'august_month'
            #     res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
            # elif res.month_sel == 'September':
            #     month_month = 'september_month'
            #     res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
            # elif res.month_sel == 'October':
            #     month_month = 'october_month'
            #     res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
            # elif res.month_sel == 'November':
            #     month_month = 'november_month'
            #     res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)
            # elif res.month_sel == 'December':
            #     month_month = 'december_month'
            #     res.create_total_supervi_site(month_month, res.ncc_project_id, res.total_supervisors_site)

            # Total number of HSE Staff on site
            # if res.month_sel == 'January':
            #     month_month = 'january_month'
            #     res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
            # elif res.month_sel == 'February':
            #     month_month = 'february_month'
            #     res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
            # elif res.month_sel == 'March':
            #     month_month = 'march_month'
            #     res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
            # elif res.month_sel == 'April':
            #     month_month = 'april_month'
            #     res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
            # elif res.month_sel == 'May':
            #     month_month = 'may_month'
            #     res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
            # elif res.month_sel == 'June':
            #     month_month = 'june_month'
            #     res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
            # elif res.month_sel == 'July':
            #     month_month = 'july_month'
            #     res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
            # elif res.month_sel == 'August':
            #     month_month = 'august_month'
            #     res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
            # elif res.month_sel == 'September':
            #     month_month = 'september_month'
            #     res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
            # elif res.month_sel == 'October':
            #     month_month = 'october_month'
            #     res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
            # elif res.month_sel == 'November':
            #     month_month = 'november_month'
            #     res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)
            # elif res.month_sel == 'December':
            #     month_month = 'december_month'
            #     res.create_total_hse_staff_site(month_month, res.ncc_project_id, res.total_hse_staff_site)

            # NCC HSE Staff
            # if res.month_sel == 'January':
            #     month_month = 'january_month'
            #     res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
            # elif res.month_sel == 'February':
            #     month_month = 'february_month'
            #     res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
            # elif res.month_sel == 'March':
            #     month_month = 'march_month'
            #     res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
            # elif res.month_sel == 'April':
            #     month_month = 'april_month'
            #     res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
            # elif res.month_sel == 'May':
            #     month_month = 'may_month'
            #     res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
            # elif res.month_sel == 'June':
            #     month_month = 'june_month'
            #     res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
            # elif res.month_sel == 'July':
            #     month_month = 'july_month'
            #     res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
            # elif res.month_sel == 'August':
            #     month_month = 'august_month'
            #     res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
            # elif res.month_sel == 'September':
            #     month_month = 'september_month'
            #     res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
            # elif res.month_sel == 'October':
            #     month_month = 'october_month'
            #     res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
            # elif res.month_sel == 'November':
            #     month_month = 'november_month'
            #     res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)
            # elif res.month_sel == 'December':
            #     month_month = 'december_month'
            #     res.create_ncc_hse_staff(month_month, res.ncc_project_id, res.ncc_hse_staff)

            # NCC Hired HSE Staff
            # if res.month_sel == 'January':
            #     month_month = 'january_month'
            #     res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
            # elif res.month_sel == 'February':
            #     month_month = 'february_month'
            #     res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
            # elif res.month_sel == 'March':
            #     month_month = 'march_month'
            #     res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
            # elif res.month_sel == 'April':
            #     month_month = 'april_month'
            #     res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
            # elif res.month_sel == 'May':
            #     month_month = 'may_month'
            #     res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
            # elif res.month_sel == 'June':
            #     month_month = 'june_month'
            #     res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
            # elif res.month_sel == 'July':
            #     month_month = 'july_month'
            #     res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
            # elif res.month_sel == 'August':
            #     month_month = 'august_month'
            #     res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
            # elif res.month_sel == 'September':
            #     month_month = 'september_month'
            #     res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
            # elif res.month_sel == 'October':
            #     month_month = 'october_month'
            #     res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
            # elif res.month_sel == 'November':
            #     month_month = 'november_month'
            #     res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)
            # elif res.month_sel == 'December':
            #     month_month = 'december_month'
            #     res.create_ncc_hired_hse_staff(month_month, res.ncc_project_id, res.ncc_hired_hse_staff)

            # Subcon HSE Staff
            # if res.month_sel == 'January':
            #     month_month = 'january_month'
            #     res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            # elif res.month_sel == 'February':
            #     month_month = 'february_month'
            #     res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            # elif res.month_sel == 'March':
            #     month_month = 'march_month'
            #     res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            # elif res.month_sel == 'April':
            #     month_month = 'april_month'
            #     res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            # elif res.month_sel == 'May':
            #     month_month = 'may_month'
            #     res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            # elif res.month_sel == 'June':
            #     month_month = 'june_month'
            #     res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            # elif res.month_sel == 'July':
            #     month_month = 'july_month'
            #     res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            # elif res.month_sel == 'August':
            #     month_month = 'august_month'
            #     res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            # elif res.month_sel == 'September':
            #     month_month = 'september_month'
            #     res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            # elif res.month_sel == 'October':
            #     month_month = 'october_month'
            #     res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            # elif res.month_sel == 'November':
            #     month_month = 'november_month'
            #     res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)
            # elif res.month_sel == 'December':
            #     month_month = 'december_month'
            #     res.create_subcon_hse_staff(month_month, res.ncc_project_id, res.subcon_hse_staff)


    # @api.model
    # def create(self, vals):
    #     res = super().create(vals)
    #     update_dashboard = res.create_update_dashboard()
    #     return res
    #
    # def write(self, vals):
    #     res = super().write(vals)
    #     update_dashboard = res.create_update_dashboard()
    #     return res


