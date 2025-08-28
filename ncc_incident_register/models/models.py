# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class ncc_incident_register(models.Model):
#     _name = 'ncc_incident_register.ncc_incident_register'
#     _description = 'ncc_incident_register.ncc_incident_register'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

