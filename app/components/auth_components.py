import reflex as rx
from app.states.auth_state import AuthState


def base_auth_container(child: rx.Component, heading: str) -> rx.Component:
    """A base container for login and signup pages."""
    return rx.el.main(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        tag="message-circle-more", class_name="h-8 w-8 text-blue-600"
                    ),
                    rx.el.h1("MotoMate", class_name="text-2xl font-bold text-gray-800"),
                    class_name="flex items-center gap-2 mb-6",
                ),
                rx.el.h2(heading, class_name="text-3xl font-bold text-gray-900 mb-2"),
                rx.el.p(
                    "Welcome! Please enter your details.",
                    class_name="text-gray-500 mb-8",
                ),
                child,
                class_name="w-full max-w-md p-8 bg-white rounded-2xl shadow-lg border border-gray-100",
            ),
            class_name="min-h-screen w-full flex items-center justify-center bg-gray-50 p-4",
        ),
        class_name="font-['Inter']",
    )


def auth_form_field(
    icon_tag: str, placeholder: str, field_type: str, name: str
) -> rx.Component:
    """A component for a single form field with an icon."""
    return rx.el.div(
        rx.el.div(
            rx.icon(tag=icon_tag, class_name="h-5 w-5 text-gray-400"),
            class_name="absolute inset-y-0 left-0 flex items-center pl-3 pointer-events-none",
        ),
        rx.el.input(
            placeholder=placeholder,
            type=field_type,
            name=name,
            class_name="w-full pl-10 pr-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-colors hover:border-gray-300",
        ),
        class_name="relative mb-4",
    )


def submit_button(text: str) -> rx.Component:
    """A submit button with loading state."""
    return rx.el.button(
        rx.cond(
            AuthState.is_loading, rx.spinner(class_name="text-white"), rx.el.span(text)
        ),
        type="submit",
        disabled=AuthState.is_loading,
        class_name="w-full bg-blue-600 text-white font-semibold py-3 px-4 rounded-xl hover:bg-blue-700 transition-colors focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:bg-blue-300 flex justify-center items-center",
    )


def error_display() -> rx.Component:
    """Displays an error message if one exists."""
    return rx.cond(
        AuthState.error_message != "",
        rx.el.div(
            rx.icon("badge_alert", class_name="h-5 w-5 text-red-500 mr-2"),
            rx.el.p(AuthState.error_message, class_name="text-red-600 text-sm"),
            class_name="flex items-center p-3 mb-4 bg-red-50 border border-red-200 rounded-lg",
        ),
        None,
    )