from email.policy import default
from odoo import models,fields,api
from datetime import date
from odoo.exceptions import UserError,ValidationError
import requests

class Students(models.Model):

    _name='students'
    _description='Students model'

    _order = 'class_id'
    name=fields.Char()
    age=fields.Integer(compute='_compute_age',inverse='_inverse_birth_date',store=False)
    gender=fields.Selection([
        ('male','Male'),
        ('female','Female')
    ])
    birth_date=fields.Date()
    address=fields.Char()
    phone_number=fields.Char()
    email=fields.Char()

    class_id=fields.Many2one('classes',string='Current Class',store=True)
    active=fields.Boolean(default=True)




    _sql_constraints = [
        ('unique_email','UNIQUE(email)','Each student should have a unique email')
    ]



    @api.depends('birth_date')
    def _compute_age(self):
        today = fields.Date.today()
        for rec in self:
            if rec.birth_date:
             rec.age=today.year-rec.birth_date.year
            else:
                rec.age=0

    def _inverse_birth_date(self):
        today = fields.Date.today()
        for rec in self:
            if rec.age:
             rec.birth_date=date(today.year-rec.age,today.month,today.day)

    @api.onchange('class_id')
    def _onchange_capacity_warning(self):

         if not self.class_id:
             return
         current_students = len(self.class_id.student_ids)

         if current_students>=self.class_id.capacity:

          return {
                'warning': {
                    'title': 'warning',
                    'message': 'This class is full! '
                }
            }


    def do_activate_action(self):
        for rec in self:
            if rec.active:
                raise UserError('This student is already active')
            else:
                rec.active=True

    def do_inactivate_action(self):
        for rec in self:
            if rec.active:
                rec.active=False
            else:
               raise UserError('This student is already Inactive')

    @api.constrains('age')
    def _check_age(self):
        for record in self:
            if record.age<11 or record.age>15:
                raise UserError("School does not accept students who's ages less than 11 or greater than 15")



    def test_crud(self):

        student=self.env['students'].create({
            'name':'Salah Ali',
            'age':13,
            'email':'salah@gmail.com',
        })

        students=self.env['students'].search([
            ('gender','=','female'),
            ('age','>',13)
        ])

        student.write({
            'age':15
        })

        print("Success")



    @api.model
    def create(self,vals):
        if 'active' not in vals:
            vals['active']=True
        if not vals.get('phone_number'):
            vals['phone_number']='unknown'
        return super().create(vals)

    def write(self,vals):
        if 'name' in vals and not vals['name']:
            raise ValidationError("Student name cannot be empty")
        return super().write(vals)

    def unlink(self):

         for rec in self:
             if rec.active:
               raise ValidationError("The student is active you cannot remove him")
         return super().unlink()


    def open_transfer_student_wizard(self):
        action = self.env['ir.actions.actions']._for_xml_id(
            'school_management_pro.student_transfer_wizard_action'
        )

        action['context'] = {
            'active_id': self.id,
        }

        return action


    def action_open_related_class(self):
        action=self.env['ir.actions.act_window']._for_xml_id('school_management_pro.classes_action_view')
        view_id=self.env.ref('school_management_pro.classes_form_view').id
        action['res_id']=self.class_id.id
        action['views']=[[view_id,'form']]

        return action


    def get_students(self):
        payload=dict()
        try:
         response=requests.get("http://localhost:8069/v1/students",data=payload)
         if response.status_code==200:
             print("Success")
         else:
             print("Fail")
        except Exception as error:
            raise ValidationError(error)







































