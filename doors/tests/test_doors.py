from odoo.exceptions import ValidationError
from odoo.tests.common import TransactionCase, tagged


@tagged("-at_install", "post_install")
class TestDoors(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.door_model = cls.env["door.door"]
        cls.group_user = cls.env.ref("base.group_user")

    def _create_door(self, name="Door", url="https://example.com"):
        return self.door_model.create({"name": name, "url": url})

    def test_url_must_be_http_or_https(self):
        with self.assertRaises(ValidationError):
            self._create_door(url="ftp://example.com")
        with self.assertRaises(ValidationError):
            self._create_door(url="example.com/no-scheme")
        door = self._create_door(url="https://example.com/path")
        self.assertEqual(door.url, "https://example.com/path")

    def test_home_menu_created_and_cleaned_up_on_unlink(self):
        door = self._create_door(name="Docs", url="https://example.com")

        self.assertTrue(door.menu_id, "Door should create a home-screen tile")
        self.assertFalse(door.menu_id.parent_id, "Door tile must be a root home-screen menu")
        self.assertTrue(door.action_id, "Door should create a URL action")
        self.assertEqual(door.action_id.target, "new")
        self.assertEqual(door.action_id.url, "https://example.com")
        self.assertIn(self.group_user, door.menu_id.group_ids)

        menu_id = door.menu_id.id
        action_id = door.action_id.id
        door.unlink()
        self.assertFalse(self.env["ir.ui.menu"].browse(menu_id).exists())
        self.assertFalse(self.env["ir.actions.act_url"].browse(action_id).exists())

    def test_management_menu_is_under_settings(self):
        menu = self.env.ref("doors.door_menu")
        settings = self.env.ref("base.menu_administration")
        self.assertEqual(menu.parent_id, settings)
        self.assertFalse(menu.web_icon)
