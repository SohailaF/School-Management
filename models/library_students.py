from odoo import models,fields


class LibraryStudents(models.Model):
    _name='library.students'
    _inherit = 'students'
    _description = 'Library students_model'

    library_card=fields.Char()
    borrow_limit=fields.Integer()
    book_ids=fields.One2many('library.books','student_id',string='Borrowed Books')
    name=fields.Many2one('students',store=True)



