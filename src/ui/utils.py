from nicegui import app, ui


def check_auth():
    """Check if user is logged in, redirect to login page if not."""
    user = app.storage.user.get("user")
    if not user:
        ui.navigate.to("/login")
        return False
    return True
