{
    "name": "Service Management",
    "version": "20.0.1.0.0",
    "category": "Services",
    "summary": "Gestión de solicitudes de servicio",
    "description": """
        Módulo para registrar y administrar solicitudes de servicio.
    """,
    "depends": ["base"],
    "data": [
        "security/ir.access.csv",
        "views/service_request_views.xml",
    ],
    "installable": True,
    "application": True,
}