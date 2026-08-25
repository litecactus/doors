def post_init_hook(env):
    env["door.door"].search([])._sync_menu()
