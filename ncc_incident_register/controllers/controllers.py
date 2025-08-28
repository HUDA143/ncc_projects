# -*- coding: utf-8 -*-
# from odoo import http


# class NccIncidentRegister(http.Controller):
#     @http.route('/ncc_incident_register/ncc_incident_register', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/ncc_incident_register/ncc_incident_register/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('ncc_incident_register.listing', {
#             'root': '/ncc_incident_register/ncc_incident_register',
#             'objects': http.request.env['ncc_incident_register.ncc_incident_register'].search([]),
#         })

#     @http.route('/ncc_incident_register/ncc_incident_register/objects/<model("ncc_incident_register.ncc_incident_register"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('ncc_incident_register.object', {
#             'object': obj
#         })

