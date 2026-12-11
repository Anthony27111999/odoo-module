from urllib.parse import quote

from odoo import fields, models
from odoo.exceptions import UserError

class ServiceRequest(models.Model):
    _name = "service.request"
    _description = "Solicitud de servicio"

    name = fields.Char(string="Asunto", required=True)
    description = fields.Text(string="Descripción")

    priority = fields.Selection(
        [
            ("0", "Baja"),
            ("1", "Normal"),
            ("2", "Alta"),
        ],
        string="Prioridad",
        default="1",
    )

    state = fields.Selection(
        [
            ("new", "Nueva"),
            ("in_progress", "En curso"),
            ("done", "Finalizada"),
        ],
        string="Estado",
        default="new",
        required=True,
    )

    service_type = fields.Selection(
        [
            ("technical_support", "Soporte técnico"),
            ("maintenance", "Mantenimiento"),
            ("consulting", "Consultoría"),
            ("other", "Otro"),
        ],
        string="Tipo de servicio",
        default="other",
        required=True,
    )

    deadline = fields.Date(string="Fecha límite")
    assigned_user_id = fields.Many2one("res.users", string="Responsable")
    partner_id = fields.Many2one("res.partner", string="Cliente", required=True)

    def action_send_whatsapp(self):
        self.ensure_one()

        phone = self.partner_id.phone

        if not phone:
            raise UserError("El cliente no tiene un teléfono registrado.")

        phone = "".join(char for char in phone if char.isdigit())

        message = f"Hola, te contactamos por tu solicitud: {self.name}"
        encoded_message = quote(message)

        return {
            "type": "ir.actions.act_url",
            "url": f"https://wa.me/{phone}?text={encoded_message}",
            "target": "new",
        }