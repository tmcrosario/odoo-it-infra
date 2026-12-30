from odoo.exceptions import ValidationError
from odoo.tests import common


class TestEquipment(common.TransactionCase):
    def test_stock_number_length(self):
        category = self.env["it_infra.device_category"].create({"name": "Cat"})
        record = self.env["it_infra.device"].create(
            {"name": "d", "device_category_id": category.id}
        )
        record.stock_number = "730"
        record.stock_number = "1234"
        for value in ("73", "12345"):
            with self.assertRaises(ValidationError), self.cr.savepoint():
                record.stock_number = value
