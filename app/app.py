import reflex as rx
from app.pages.login import login_page
from app.pages.signup import signup_page
from app.pages.chat import chat_page
from app.states.auth_state import AuthState


def index() -> rx.Component:
    return rx.el.div(
        rx.cond(
            AuthState.is_authenticated,
            rx.el.div(
                rx.spinner(class_name="text-blue-500 w-12 h-12"),
                class_name="flex items-center justify-center min-h-screen bg-gray-50",
            ),
            login_page(),
        )
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap",
            rel="stylesheet",
        ),
    ],
)
from app.states.chat_state import ChatState

app.add_page(index, on_load=AuthState.on_load)
app.add_page(login_page, route="/login", on_load=AuthState.on_load)
app.add_page(signup_page, route="/signup", on_load=AuthState.on_load)
app.add_page(
    chat_page, route="/chat", on_load=[AuthState.on_load, ChatState.on_chat_load]
)