from email.policy import default

from dateutil.utils import today

from odoo import models,fields,api
from odoo.exceptions import UserError
from datetime import date,timedelta



class LibraryBooks(models.Model):
    _name='library.books'
    _description = 'Library book model'
    _inherit = ['mail.thread','mail.activity.mixin']

    name=fields.Char(string='Book\'s Name',required=True,tracking=True)
    isbn=fields.Char()
    author=fields.Char()
    is_borrow=fields.Boolean(default=False,tracking=True)
    student_id=fields.Many2one('library.students',string='Borrowing student',store=True,tracking=True)
    notes=fields.Text()
    return_date=fields.Date(compute='_compute_return_date',store=True,string='Expected Return Date')
    is_late=fields.Boolean(string='Return delay')

    def set_is_borrow_false(self):
        for rec in self:
            if rec.is_borrow:
                rec.is_borrow=False
                rec.student_id = False
                rec.message_post(
                    body='The book has been returned successfully.'
                )
            else:
                raise UserError("The book is already not borrowing")

    @api.depends('is_borrow')
    def _compute_return_date(self):
        for rec in self:
            if rec.is_borrow:
                rec.return_date=date.today()+timedelta(7)

    def check_expected_return_date(self):
        library_book_ids=self.search([])
        for rec in library_book_ids:
            if rec.return_date and rec.return_date <fields.date.today():
                rec.is_late=True


    def open_borrowing_student(self):
        action=self.env['ir.actions.act_window']._for_xml_id('school_management_pro.students_action_view')
        view_id=self.env.ref('school_management_pro.students_form_view').id
        action['res_id']=self.student_id.id
        action['views']=[[view_id,'form']]
        return action











