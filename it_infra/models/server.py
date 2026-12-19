from odoo import api, exceptions, fields, models


class Server(models.Model):
    _name = "it_infra.server"
    _description = "Server"
    _inherit = "it_infra.computer"

    _server_type_ = [
        ("bare_metal", "Bare Metal"),
        ("bare_metal_sa", "Bare Metal (Standalone)"),
        ("cloud", "Cloud"),
        ("hypervisor", "Hypervisor"),
        ("vm", "Virtual Machine"),
        ("docker", "Docker Stack"),
    ]

    open_ports = fields.Char(groups="it_infra.group_manager")

    server_type = fields.Selection(selection=_server_type_)

    category_ids = fields.Many2many(
        comodel_name="it_infra.server_category",
        relation="server_category_rel",
        string="Categories",
    )

    location_id = fields.Many2one(comodel_name="it_infra.location", required=True)

    internal_location = fields.Boolean(related="location_id.internal")

    webadmin = fields.Char(string="Web Admin", groups="it_infra.group_manager")

    hosted_in_id = fields.Many2one(comodel_name="it_infra.server")

    hosted_server_ids = fields.One2many(
        comodel_name="it_infra.server",
        inverse_name="hosted_in_id",
        readonly=True,
    )

    @api.ondelete(at_uninstall=False)
    def _unlink_except_not_draft(self):
        # Validate every record before deleting any
        for server in self:
            if server.state != "draft":
                raise exceptions.UserError(
                    self.env._(
                        "You cannot delete a server which is not in draft state."
                    )
                )
