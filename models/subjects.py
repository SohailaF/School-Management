from email.policy import default

from odoo import models,fields,api


class Subjects(models.Model):
    _name="subjects"
    _description="subjects model"
    _rec_name='code'

    ref=fields.Char(default='New',readonly=1)
    name=fields.Char()
    code=fields.Char()
    credit_hours=fields.Integer()


    class_ids=fields.Many2many('classes',string='Classes')
    teachers_ids=fields.Many2many('teachers',string='Teachers')





    @api.model
    def create(self,vals):
        res=super(Subjects,self).create(vals)
        if res.ref=='New':
            res.ref=self.env['ir.sequence'].next_by_code('subjects_seq')

        return res

