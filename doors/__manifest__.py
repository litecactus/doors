{
    "name": "Doors",
    "version": "19.0.1.0.0",
    "category": "Productivity",
    "summary": "Home-screen shortcuts to external URLs",
    "description": """
        Doors
        =====
        A short list of named URLs. Each door is a home-screen tile
        that opens in a new tab. Manage the list under Settings.
    """,
    "author": "FIZZY PROJECTS LTD",
    "website": "https://www.fizzyprojects.com",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "views/door_door_views.xml",
        "views/menu.xml",
    ],
    "installable": True,
    "application": False,
    "post_init_hook": "post_init_hook",
    "license": "LGPL-3",
}
