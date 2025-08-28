# -*- coding: utf-8 -*-
from odoo import api, fields, models, _


class NCCProjectDashboard(models.Model):
    _name = 'ncc.project.dashboard'

    ncc_project_id = fields.Many2one('ncc.project.data', string="project")
    dash_main_title = fields.Char(string="")
    dashboard_title = fields.Char(string="")
    dash_sub_title = fields.Char(string="")
    manhours_ncc = fields.Float(string="Manhours - NCC")
    manpower_ncc = fields.Float(string="Manpower - NCC")
    manhours_subcon = fields.Float(string="Manhours - Subcon")
    manpower_subcon = fields.Float(string="Manpower - Subcon")
    total_managers_site = fields.Float(string="Total number of Managers on site")
    total_engineers_site = fields.Float(string="Total number of Engineers on site")
    total_supervisors_site = fields.Float(string="Total number of Supervisors on site")
    total_manpower = fields.Float(string="Manpower - Total", compute="compute_total_manpower", store=True)
    total_manhours = fields.Float(string="Manhours - Total", compute="compute_total_manhours", store=True)
    total_hse_staff_site = fields.Float(string="Total number of HSE Staff on site",
                                        compute="compute_total_hse_staff_site", store=True)
    ncc_hse_staff = fields.Float(string="NCC HSE Staff")
    ncc_hired_hse_staff = fields.Float(string="NCC Hired HSE Staff")
    subcon_hse_staff = fields.Float(string="Subcon HSE Staff")
    january_month = fields.Float(string="Jan")
    february_month = fields.Float(string="Feb")
    march_month = fields.Float(string="March")
    april_month = fields.Float(string="April")
    may_month = fields.Float(string="May")
    june_month = fields.Float(string="June")
    july_month = fields.Float(string="July")
    august_month = fields.Float(string="August")
    september_month = fields.Float(string="September")
    october_month = fields.Float(string="October")
    november_month = fields.Float(string="November")
    december_month = fields.Float(string="December")
    pjt_year = fields.Char(string="Year", related='ncc_project_id.pjt_year', store=True)
    is_first_record = fields.Boolean(string="Is First Record", compute="check_first_record")
    need_bf_decoration = fields.Boolean(string="", compute="get_bf_records")

    def get_bf_records(self):
        for rec in self:
            if rec.dashboard_title in ['Manhours - Total', 'Manpower - Total', 'Total number of HSE Staff on site', 'Safety Inductions - Total',
            'Task Specific Trainings - Total', 'Pre-Task Meeting - Total', 'OHS Meetings Total', 'OHS Inspections - Total',
            'Leadership Site Visits (PM/CM)', 'OHS Audits - Total', 'Observations - Total', 'Observations - Status', 'Stop Work - Total',
            'Change Work - Total', 'Stop Work Compliance Action Status - Total', 'Change Work Compliance Action Status - Total',
            'RA/MS Review and Update', 'Subcon/Vendor Prequalifications', 'Subcon OHS Performance', 'Vehicles and Equipment', 'Incidents Investigated',
                                       'Completed Actions', 'HSE Alerts', 'Suggestions/Feedback','Approx Cost of Every Incident']:
                rec.need_bf_decoration = True
            else:
                rec.need_bf_decoration = False

    def check_first_record(self):
        for rec in self:
            if rec.dash_main_title == 'Manning Level':
                manning_first_rcd = self.env['ncc.project.dashboard'].search([('dash_main_title', '=', 'Manning Level'),
                                                                              ('ncc_project_id', '=', rec.ncc_project_id.id)], limit=1)
                if rec!= manning_first_rcd:
                    rec.is_first_record = False
                else:
                    manning_first_rcd.is_first_record = True
            elif rec.dash_main_title == 'Proactive Indicators':
                pro_first_rcd = self.env['ncc.project.dashboard'].search([('dash_main_title', '=', 'Proactive Indicators'),
                                                                          ('ncc_project_id', '=', rec.ncc_project_id.id)], limit=1)
                if rec != pro_first_rcd:
                    rec.is_first_record = False
                else:
                    pro_first_rcd.is_first_record = True
            elif rec.dash_main_title == 'Reactive Indicators':
                reactive_first_rcd = self.env['ncc.project.dashboard'].search([('dash_main_title', '=', 'Reactive Indicators'),
                                                                          ('ncc_project_id', '=', rec.ncc_project_id.id)], limit=1)
                if rec != reactive_first_rcd:
                    rec.is_first_record = False
                else:
                    reactive_first_rcd.is_first_record = True
            elif rec.dash_main_title == 'General Status':
                general_first_rcd = self.env['ncc.project.dashboard'].search([('dash_main_title', '=', 'General Status'),
                                                                          ('ncc_project_id', '=', rec.ncc_project_id.id)], limit=1)
                if rec != general_first_rcd:
                    rec.is_first_record = False
                else:
                    general_first_rcd.is_first_record = True
            elif rec.dash_main_title == 'Training & Certifcation':
                training_first_rcd = self.env['ncc.project.dashboard'].search([('dash_main_title', '=', 'Training & Certifcation'),
                                                                          ('ncc_project_id', '=', rec.ncc_project_id.id)], limit=1)
                if rec != training_first_rcd:
                    rec.is_first_record = False
                else:
                    training_first_rcd.is_first_record = True


    def open_project_remarks(self):
        for rec in self:
            pjt_remarks = self.env['project.remarks'].search([('ncc_project_id', '=', rec.ncc_project_id.id),
                                                              ('pjt_year', '=', rec.pjt_year)])
            if pjt_remarks:
                return {
                    'type': 'ir.actions.act_window',
                    'name': _('Remarks'),
                    'res_model': 'project.remarks',
                    'views': [[False, 'tree']],
                    'domain': [('id', 'in', pjt_remarks.ids)],
                }

