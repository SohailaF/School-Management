from docutils.utils.smartquotes import stupefyEntities

from odoo import fields,models,api
from odoo.exceptions import UserError


class Classes(models.Model):
    _name='classes'
    _description='classes model'

    _order="capacity desc"


    name=fields.Char()
    capacity=fields.Float()

    teacher_id=fields.Many2one('teachers',string='Class Supervisor')
    student_ids=fields.One2many('students','class_id',string='Students')
    subject_ids=fields.Many2many('subjects',string='subjects',store=True)
    num_of_students=fields.Integer(compute='_compute_total',string="Total Students",store=True)
    avg_age=fields.Float(compute='_compute_avg_age',string='Average Age of Students')
    num_of_subjects=fields.Integer(compute='_compute_num_of_subjects',string='Total Subjects',store=True)
    available_seats=fields.Integer(compute='_compute_available_seats',string='Available seats',store=True)
    is_full=fields.Boolean(compute='_compute_is_full',store=True)


    @api.depends("student_ids","student_ids.class_id")
    def _compute_total(self):
        for record in self:
            record.num_of_students=len(record.student_ids)
    @api.depends("student_ids","student_ids.age")
    def _compute_avg_age(self):
        for record in self:
            total_age=sum(student.age for student in record.student_ids )
            if record.student_ids:
                record.avg_age=total_age/len(record.student_ids)
            else:
                record.avg_age=0

    @api.depends("subject_ids")
    def _compute_num_of_subjects(self):
        for record in self:
            record.num_of_subjects=len(record.subject_ids)

    @api.depends("num_of_students","capacity")
    def _compute_available_seats(self):
        for record in self:
            record.available_seats=record.capacity-record.num_of_students

    @api.depends('capacity','student_ids')
    def _compute_is_full(self):
        for rec in self:
            if len(rec.student_ids)==rec.capacity:
                rec.is_full=True
            else:
                rec.is_full=False



    def unlink(self):
        for rec in self:
            if len(rec.student_ids)!=0:
                raise UserError("You cannot remove this class it's already have a students.")
















