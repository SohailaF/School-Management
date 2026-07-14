from odoo import fields,models
from odoo.exceptions import UserError


class StudentTransfer(models.TransientModel):
    _name='student.transfer'
    _description='Student Transfer model'



    new_class_id=fields.Many2one('classes',store=True,string='New Class')

    def confirm_new_class(self):
        active_id = self.env.context.get('active_id')
        student = self.env['students'].browse(active_id)

        if self.new_class_id.id == student.class_id.id:
            raise UserError("The student is already at that class!")

        student.class_id = self.new_class_id



