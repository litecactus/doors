{
    "name": "Doors",
    "version": "19.0.1.1.0",
    "category": "Productivity",
    "author": "FIZZY PROJECTS LTD",
    "maintainer": "https://github.com/litecactus/",
    "website": "https://www.fizzyprojects.com",
    "support": "alex@fizzyprojects.com",
    "summary": "Home-screen shortcuts to external URLs",
    "description": """
        Doors
        =====
        A short list of named URLs. Each door is a home-screen tile
        that opens in a new tab. Manage the list under Settings.
    """,
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "views/door_door_views.xml",
        "views/menu.xml",
    ],
    "images": ["static/description/banner.png"],
    "installable": True,
    "application": False,
    "auto_install": False,
    "post_init_hook": "post_init_hook",
    "license": "LGPL-3",
}
