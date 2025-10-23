import reflex as rx
from app.states.auth_state import AuthState
from app.components.auth_components import (
    base_auth_container,
    auth_form_field,
    submit_button,
    error_display,
)


def signup_page() -> rx.Component:
    """The signup page for the MotoMate app."""
    signup_form = rx.el.form(
        auth_form_field("user", "Full Name", "text", "name"),
        auth_form_field("mail", "Email", "email", "email"),
        auth_form_field("lock", "Password", "password", "password"),
        rx.el.div(class_name="h-4"),
        submit_button("Create Account"),
        on_submit=AuthState.handle_signup,
        reset_on_submit=True,
        class_name="flex flex-col",
    )
    return base_auth_container(
        rx.el.div(
            error_display(),
            signup_form,
            rx.el.p(
                "Already have an account? ",
                rx.el.a(
                    "Log In",
                    href="/login",
                    class_name="font-semibold text-blue-600 hover:underline",
                ),
                class_name="text-center text-sm text-gray-500 mt-6",
            ),
        ),
        "Create an account",
    )