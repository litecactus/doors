from urllib.parse import urlparse

from odoo import api, fields, models
from odoo.exceptions import ValidationError


class DoorDoor(models.Model):
    _name = "door.door"
    _description = "Door"
    _order = "position, name"

    name = fields.Char(required=True)
    url = fields.Char(required=True)
    position = fields.Integer(default=10)
    favicon_image = fields.Binary(string="Icon", attachment=True)
    description = fields.Text(string="Note")
    menu_id = fields.Many2one("ir.ui.menu", string="Menu Entry", ondelete="set null")
    action_id = fields.Many2one(
        "ir.actions.act_url", string="URL Action", ondelete="set null"
    )

    @api.constrains("url")
    def _check_url(self):
        for door in self:
            url = (door.url or "").strip()
            parsed = urlparse(url)
            if parsed.scheme.lower() not in {"http", "https"} or not parsed.netloc:
                raise ValidationError(
                    "Door URL must be a valid http:// or https:// URL."
                )

    @staticmethod
    def _sanitize_url(value):
        if isinstance(value, str):
            return value.strip()
        return value

    def _sync_menu(self):
        """Create or update the home-screen tile for this door."""
        user_group = self.env.ref("base.group_user")
        for door in self:
            action_vals = {
                "name": door.name,
                "url": door.url,
                "target": "new",
            }
            if door.action_id:
                door.action_id.sudo().write(action_vals)
            else:
                door.action_id = (
                    self.env["ir.actions.act_url"].sudo().create(action_vals)
                )

            icon_data = door.favicon_image
            if isinstance(icon_data, bytes):
                icon_data = icon_data.decode()
            menu_vals = {
                "name": door.name,
                "sequence": 100 + door.position,
                "parent_id": False,
                "action": f"ir.actions.act_url,{door.action_id.id}",
                "web_icon_data": icon_data or False,
                "group_ids": [(6, 0, [user_group.id])],
            }

            if door.menu_id:
                door.menu_id.sudo().write(menu_vals)
            else:
                door.menu_id = self.env["ir.ui.menu"].sudo().create(menu_vals)

    @api.model_create_multi
    def create(self, vals_list):
        vals_list = [
            {**vals, "url": self._sanitize_url(vals.get("url"))}
            if "url" in vals
            else vals
            for vals in vals_list
        ]
        records = super().create(vals_list)
        records._sync_menu()
        return records

    def write(self, vals):
        if "url" in vals:
            vals["url"] = self._sanitize_url(vals["url"])
        res = super().write(vals)
        if any(
            field in vals
            for field in ("name", "url", "position", "favicon_image")
        ):
            self._sync_menu()
        return res

    def unlink(self):
        menus = self.mapped("menu_id")
        actions = self.mapped("action_id")
        res = super().unlink()
        menus.sudo().unlink()
        actions.sudo().unlink()
        return res
