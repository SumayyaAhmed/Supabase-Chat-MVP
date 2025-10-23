import reflex as rx
from app.states.auth_state import AuthState
from app.components.auth_components import (
    base_auth_container,
    auth_form_field,
    submit_button,
    error_display,
)


def login_page() -> rx.Component:
    """The login page for the MotoMate app."""
    login_form = rx.el.form(
        auth_form_field("mail", "Email", "email", "email"),
        auth_form_field("lock", "Password", "password", "password"),
        rx.el.div(class_name="h-4"),
        submit_button("Log In"),
        on_submit=AuthState.handle_login,
        reset_on_submit=True,
        class_name="flex flex-col",
    )
    return base_auth_container(
        rx.el.div(
            error_display(),
            login_form,
            rx.el.p(
                "Don't have an account? ",
                rx.el.a(
                    "Sign up",
                    href="/signup",
                    class_name="font-semibold text-blue-600 hover:underline",
                ),
                class_name="text-center text-sm text-gray-500 mt-6",
            ),
        ),
        "Log in to your account",
    )