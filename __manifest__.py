{
    "name": "FSM Route Planner",
    "version": "18.0.1.0.0",
    "summary": "AI & Road-based route optimization for Field Service",
    "author": "Your Company",
    "category": "Services/Field Service",
    "depends": [
        "fieldservice",       # The base FSM module
        "fieldservice_route"  # The OCA module we are extending
    ],
    "data": [
        "views/fsm_route_views.xml",
    ],
    "installable": True,
    "application": False,
    "license": "LGPL-3",  # Good practice to include for Odoo 18
}
