from odoo import fields,models,api


class Teachers(models.Model):
    _name='teachers'
    _description = 'Teachers model'

    ref = fields.Char(default='New', readonly=1)
    name = fields.Char(required=True)

    age = fields.Integer()
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female')
    ])

    address = fields.Char()
    phone_number = fields.Char()
    email = fields.Char()
    hire_date=fields.Date()
    class_ids=fields.One2many('classes','teacher_id',string='Supervised Class')
    subject_ids=fields.Many2many('subjects',string='subjects')
    num_of_subjects=fields.Integer(compute='_compute_num_of_classes',string='Number Of Subjects',store=True)
    subjects_count=fields.Integer(compute='_compute_subjects_count',string='Number pof subjects')





    @api.depends('subject_ids')
    def _compute_num_of_classes(self):
        for record in self:
            record.num_of_subjects=len(record.subject_ids)

    @api.model
    def create(self, vals):
        res=super(Teachers,self).create(vals)
        if res.ref=='New':
           res.ref= self.env['ir.sequence'].next_by_code('teachers_seq')
        return res

