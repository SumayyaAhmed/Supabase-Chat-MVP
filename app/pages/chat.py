import reflex as rx
from app.states.auth_state import AuthState, protected_page
from app.states.chat_state import ChatState, Message


def feedback_buttons(message: Message) -> rx.Component:
    return rx.el.div(
        rx.el.button(
            rx.icon(
                tag="thumbs-up",
                class_name=rx.cond(
                    message["feedback"] == 1, "text-blue-600", "text-gray-400"
                ),
            ),
            on_click=lambda: ChatState.handle_feedback(message["id"], 1),
            class_name="p-1 hover:bg-gray-200 rounded-md",
        ),
        rx.el.button(
            rx.icon(
                tag="thumbs-down",
                class_name=rx.cond(
                    message["feedback"] == -1, "text-red-600", "text-gray-400"
                ),
            ),
            on_click=lambda: ChatState.handle_feedback(message["id"], -1),
            class_name="p-1 hover:bg-gray-200 rounded-md",
        ),
        class_name="flex items-center gap-2 mt-1",
    )


def message_bubble(message: Message) -> rx.Component:
    is_user = message["sender"] == "user"
    return rx.el.div(
        rx.el.div(
            rx.el.p(message["content"], class_name="text-sm"),
            rx.cond(is_user, None, feedback_buttons(message)),
            class_name=rx.cond(
                is_user,
                "bg-blue-600 text-white rounded-t-2xl rounded-bl-2xl",
                "bg-white text-gray-800 rounded-t-2xl rounded-br-2xl border border-gray-100 shadow-sm",
            ),
            max_width="80%",
            padding="0.75rem 1rem",
        ),
        class_name=rx.cond(is_user, "flex justify-end", "flex justify-start"),
    )


def chat_area() -> rx.Component:
    return rx.el.div(
        rx.foreach(ChatState.messages, message_bubble),
        rx.cond(
            ChatState.is_loading,
            rx.el.div(
                rx.spinner(class_name="text-blue-500"),
                class_name="flex justify-center p-4",
            ),
            None,
        ),
        class_name="flex-1 overflow-y-auto p-6 space-y-4",
        id="chat-box",
    )


def chat_input() -> rx.Component:
    return rx.el.form(
        rx.el.div(
            rx.el.input(
                placeholder="Type your message...",
                name="message",
                class_name="flex-1 bg-transparent focus:outline-none placeholder-gray-400",
                key=ChatState.current_message,
                default_value="",
            ),
            rx.el.button(
                rx.icon(tag="send-horizontal", class_name="h-5 w-5"),
                type="submit",
                class_name="p-2 bg-blue-600 text-white rounded-full hover:bg-blue-700 transition-colors disabled:bg-blue-300",
                disabled=ChatState.is_loading,
            ),
            class_name="flex items-center w-full p-2 bg-white rounded-full border border-gray-200 shadow-sm",
        ),
        on_submit=ChatState.send_message,
        reset_on_submit=True,
        width="100%",
    )


def chat_page() -> rx.Component:
    return protected_page(
        rx.el.div(
            rx.el.header(
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            tag="message-circle-more",
                            class_name="h-6 w-6 text-blue-600",
                        ),
                        rx.el.h1(
                            "MotoMate Chatbot",
                            class_name="text-xl font-bold text-gray-800",
                        ),
                        class_name="flex items-center gap-2",
                    ),
                    rx.el.div(
                        rx.el.p(
                            AuthState.user_email, class_name="text-sm text-gray-600"
                        ),
                        rx.el.button(
                            rx.icon(tag="log-out", class_name="h-4 w-4 mr-2"),
                            "Logout",
                            on_click=AuthState.handle_logout,
                            class_name="flex items-center text-sm font-medium text-gray-600 hover:text-blue-600 bg-gray-100 px-3 py-1.5 rounded-md transition-colors",
                        ),
                        class_name="flex items-center gap-4",
                    ),
                    class_name="flex items-center justify-between w-full max-w-6xl mx-auto px-4",
                ),
                class_name="w-full p-4 bg-white border-b border-gray-200 sticky top-0 z-10",
            ),
            rx.el.main(
                chat_area(),
                rx.el.div(
                    chat_input(),
                    class_name="w-full p-4 bg-white/80 backdrop-blur-sm border-t border-gray-200",
                ),
                class_name="flex flex-col flex-1 w-full max-w-4xl mx-auto bg-gray-50 rounded-t-2xl shadow-inner-lg",
            ),
            class_name="flex flex-col h-screen bg-gray-100 font-['Inter']",
        )
    )