from odoo import models, fields, api, _
import math

class FSMDayRoute(models.Model):
    _inherit = "fsm.route.dayroute"

    user_id = fields.Many2one('res.users', string="Responsible", default=lambda self: self.env.user)

    def action_google_maps_route(self):
        self.ensure_one()
        coords = []
        addresses = []

        for o in self.order_ids.sorted('route_sequence'):
            loc = o.location_id
            if not loc:
                continue
            lat = loc.partner_latitude or getattr(loc, 'latitude', False)
            lng = loc.partner_longitude or getattr(loc, 'longitude', False)

            if lat and lng:
                coords.append(f"{lat},{lng}")
            elif loc.street or loc.city:
                # Fallback: use address string
                parts = filter(None, [loc.street, loc.city, loc.state_id.name, loc.country_id.name])
                addresses.append('+'.join(str(p).replace(' ', '+') for p in parts))

        # Prefer GPS coords, fall back to addresses
        waypoints = coords if coords else addresses

        if not waypoints:
            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {
                    'message': 'No GPS coordinates or addresses found on the orders. Please set location details first.',
                    'type': 'warning',
                    'sticky': True,
                }
            }

        url = f"https://www.google.com/maps/dir/{'/'.join(waypoints)}"
        return {"type": "ir.actions.act_url", "url": url, "target": "new"}


class FSMOrder(models.Model):
    _inherit = "fsm.order"

    route_sequence = fields.Integer(string="Sequence", default=0)
   




