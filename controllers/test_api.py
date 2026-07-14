from odoo import http
from odoo.osv.expression import FALSE_LEAF


class TestApi(http.Controller):

    @http.route("/api/test",methods=["GET"],type="http",auth="none",csrf=False)
    def test_endpoint(self):
        print("Inside test_endpoint method")