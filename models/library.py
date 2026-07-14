from odoo import models,fields


class Library(models.Model):
    _name='library'
    _description = 'Library model'


    librarian=fields.Char(required=True)
    capacity=fields.Integer()
    open=fields.Datetime()
    close=fields.Datetime()
