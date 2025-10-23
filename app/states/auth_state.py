import reflex as rx
import os
import logging
from supabase import create_client, Client
from typing import Any, Optional


class AuthState(rx.State):
    is_authenticated: bool = False
    user_email: str = ""
    user_name: str = ""
    token: str = rx.Cookie(name="token", max_age=3600 * 24 * 7)
    error_message: str = ""
    is_loading: bool = False
    _supabase_client: Client | None = None

    @rx.var
    def supabase_client(self) -> Client:
        if self._supabase_client is None:
            url: str | None = os.environ.get("SUPABASE_URL")
            key: str | None = os.environ.get("SUPABASE_KEY")
            if url and key:
                self._supabase_client = create_client(url, key)
        return self._supabase_client

    @rx.event
    async def on_load(self):
        """Check for token on page load to maintain session."""
        if self.token:
            try:
                user_response = self.supabase_client.auth.get_user(self.token)
                user = user_response.user
                if user:
                    self.is_authenticated = True
                    self.user_email = user.email
                user_profile_res = (
                    self.supabase_client.table("users")
                    .select("display_name")
                    .eq("id", user.id)
                    .maybe_single()
                    .execute()
                )
                if user_profile_res.data:
                    self.user_name = user_profile_res.data.get("display_name", "")
                    if self.router.page.path in ["/login", "/signup", "/"]:
                        return rx.redirect("/chat")
                    return
            except Exception as e:
                logging.exception(f"Error getting user from token: {e}")
                return rx.remove_cookie("token")
        page_path = self.router.page.path
        is_auth_page = page_path in ["/login", "/signup"]
        if not self.is_authenticated and (not is_auth_page):
            return rx.redirect("/login")
        if self.is_authenticated and is_auth_page:
            return rx.redirect("/chat")

    @rx.event
    async def handle_signup(self, form_data: dict[str, str]):
        self.is_loading = True
        self.error_message = ""
        name = form_data.get("name")
        email = form_data.get("email")
        password = form_data.get("password")
        if not name or not email or (not password):
            self.error_message = "All fields are required."
            self.is_loading = False
            return
        try:
            response = self.supabase_client.auth.sign_up(
                {"email": email, "password": password}
            )
            user = response.user
            if user and user.id:
                self.supabase_client.table("users").insert(
                    {"id": str(user.id), "display_name": name, "email": email}
                ).execute()
                session_response = self.supabase_client.auth.sign_in_with_password(
                    {"email": email, "password": password}
                )
                if session_response.session:
                    self.is_authenticated = True
                    self.user_email = session_response.user.email
                    self.user_name = name
                    self.token = session_response.session.access_token
                    self.is_loading = False
                    return rx.redirect("/chat")
                else:
                    self.error_message = (
                        "Signup successful, but login failed. Please try logging in."
                    )
            else:
                self.error_message = "Signup failed. The user may already exist."
        except Exception as e:
            logging.exception(f"Error during signup: {e}")
            self.error_message = f"Signup error: {str(e)}"
        self.is_loading = False

    @rx.event
    async def handle_login(self, form_data: dict[str, str]):
        self.is_loading = True
        self.error_message = ""
        email = form_data.get("email")
        password = form_data.get("password")
        if not email or not password:
            self.error_message = "Email and password are required."
            self.is_loading = False
            return
        try:
            response = self.supabase_client.auth.sign_in_with_password(
                {"email": email, "password": password}
            )
            if response.session and response.user:
                self.is_authenticated = True
                self.user_email = response.user.email
                self.token = response.session.access_token
                user_profile_res = (
                    self.supabase_client.table("users")
                    .select("display_name")
                    .eq("id", response.user.id)
                    .maybe_single()
                    .execute()
                )
                if user_profile_res.data:
                    self.user_name = user_profile_res.data.get("display_name", "")
                self.is_loading = False
                return rx.redirect("/chat")
            else:
                self.error_message = "Invalid email or password."
        except Exception as e:
            logging.exception(f"Error during login: {e}")
            self.error_message = f"Login error: {str(e)}"
        self.is_loading = False

    @rx.event
    async def handle_logout(self):
        self.is_authenticated = False
        self.user_email = ""
        self.user_name = ""
        try:
            self.supabase_client.auth.sign_out()
        except Exception as e:
            logging.exception(f"Error during sign out: {e}")
        return [rx.remove_cookie("token"), rx.redirect("/login")]


def protected_page(page_content: rx.Component) -> rx.Component:
    """A wrapper for pages that require authentication."""
    return rx.el.div(
        rx.cond(
            AuthState.is_authenticated,
            page_content,
            rx.el.div(
                rx.spinner(class_name="text-blue-500 w-12 h-12"),
                class_name="flex items-center justify-center min-h-screen bg-gray-50",
            ),
        )
    )