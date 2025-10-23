import reflex as rx
import os
import logging
from typing import TypedDict
from supabase import create_client, Client
import datetime
import uuid


class Message(TypedDict):
    id: str
    content: str
    sender: str
    created_at: str
    feedback: int | None


class ChatState(rx.State):
    messages: list[Message] = []
    current_message: str = ""
    is_loading: bool = False
    chat_id: str = ""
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
    async def load_history(self):
        from app.states.auth_state import AuthState

        auth_state = await self.get_state(AuthState)
        if auth_state.is_authenticated and self.chat_id:
            try:
                messages_res = (
                    self.supabase_client.table("messages")
                    .select("id, content, sender, created_at")
                    .eq("chat_id", self.chat_id)
                    .order("created_at")
                    .execute()
                )
                self.messages = []
                if not messages_res.data:
                    return
                message_ids = [msg["id"] for msg in messages_res.data]
                feedback_res = (
                    self.supabase_client.table("feedback")
                    .select("message_id, rating")
                    .in_("message_id", message_ids)
                    .execute()
                )
                feedback_map = {
                    item["message_id"]: item["rating"] for item in feedback_res.data
                }
                for msg in messages_res.data:
                    self.messages.append(
                        {
                            "id": msg["id"],
                            "content": msg["content"],
                            "sender": msg["sender"],
                            "created_at": msg["created_at"],
                            "feedback": feedback_map.get(msg["id"]),
                        }
                    )
            except Exception as e:
                logging.exception(f"Error loading chat history: {e}")
                self.messages.append(
                    {
                        "id": "error-history",
                        "content": "Could not load chat history.",
                        "sender": "bot",
                        "created_at": str(datetime.datetime.now()),
                        "feedback": None,
                    }
                )

    @rx.event
    async def on_chat_load(self):
        from app.states.auth_state import AuthState

        auth_state = await self.get_state(AuthState)
        if not auth_state.is_authenticated:
            return rx.redirect("/login")
        if not self.chat_id:
            self.chat_id = str(uuid.uuid4())
            try:
                user = auth_state.supabase_client.auth.get_user(auth_state.token).user
                self.supabase_client.table("chats").insert(
                    {"id": self.chat_id, "user_id": user.id, "title": "New Chat"}
                ).execute()
            except Exception as e:
                logging.exception(f"Error creating chat session: {e}")
        return ChatState.load_history

    def _detect_intent(self, text: str) -> str:
        text_lower = text.lower()
        if any((keyword in text_lower for keyword in ["price", "cost", "how much"])):
            return "pricing"
        if any(
            (
                keyword in text_lower
                for keyword in ["specs", "specification", "engine", "mileage"]
            )
        ):
            return "specifications"
        if any((keyword in text_lower for keyword in ["test ride", "test drive"])):
            return "test_ride"
        if any((keyword in text_lower for keyword in ["complain", "issue", "problem"])):
            return "complaint"
        return "general"

    @rx.event
    async def send_message(self, form_data: dict):
        user_message_text = form_data.get("message")
        if not user_message_text or not user_message_text.strip():
            return
        from app.states.auth_state import AuthState

        auth_state = await self.get_state(AuthState)
        user = auth_state.supabase_client.auth.get_user(auth_state.token).user
        self.is_loading = True
        yield
        try:
            user_message_res = (
                self.supabase_client.table("messages")
                .insert(
                    {
                        "content": user_message_text,
                        "sender": "user",
                        "chat_id": self.chat_id,
                    }
                )
                .execute()
            )
            user_message = user_message_res.data[0]
            self.messages.append(
                {
                    "id": user_message["id"],
                    "content": user_message["content"],
                    "sender": "user",
                    "created_at": user_message["created_at"],
                    "feedback": None,
                }
            )
            yield
            intent = self._detect_intent(user_message_text)
            self.supabase_client.table("intents").insert(
                {"message_id": user_message["id"], "intent": intent, "confidence": 0.6}
            ).execute()
            bot_response_text = "I am sorry, I am unable to answer that at the moment. Please try asking about our rental plans for specific models."
            if intent in ["specifications", "pricing"]:
                search_term = ""
                words = user_message_text.split()
                if len(words) > 0:
                    search_term = words[-1].strip("?.")
                if search_term:
                    spec_res = (
                        self.supabase_client.table("Specs")
                        .select(
                            "model, category, asset_cost, duration, total_monthly_installment"
                        )
                        .ilike("model", f"%{search_term}%")
                        .limit(1)
                        .execute()
                    )
                    if spec_res.data:
                        spec = spec_res.data[0]
                        bot_response_text = f"For the {spec.get('model', 'N/A')}, we have the following rental plan: Total monthly installment is ₹{spec.get('total_monthly_installment', 'N/A')} for a {spec.get('duration', 'N/A')} duration. The asset cost is ₹{spec.get('asset_cost', 'N/A')}. (Source: Rental Specs)"
                    else:
                        bot_response_text = f"Sorry, I couldn't find any rental information for a model named '{search_term}'. Please check the model name and try again."
            bot_message_res = (
                self.supabase_client.table("messages")
                .insert(
                    {
                        "content": bot_response_text,
                        "sender": "bot",
                        "chat_id": self.chat_id,
                    }
                )
                .execute()
            )
            bot_message = bot_message_res.data[0]
            self.messages.append(
                {
                    "id": bot_message["id"],
                    "content": bot_message["content"],
                    "sender": "bot",
                    "created_at": bot_message["created_at"],
                    "feedback": None,
                }
            )
        except Exception as e:
            logging.exception(f"Error sending message: {e}")
            self.messages.append(
                {
                    "id": "error",
                    "content": "An error occurred. Please try again.",
                    "sender": "bot",
                    "created_at": str(datetime.datetime.now()),
                    "feedback": None,
                }
            )
        finally:
            self.is_loading = False

    @rx.event
    async def handle_feedback(self, message_id: str, value: int):
        from app.states.auth_state import AuthState

        auth_state = await self.get_state(AuthState)
        user = auth_state.supabase_client.auth.get_user(auth_state.token).user
        try:
            existing_feedback = (
                self.supabase_client.table("feedback")
                .select("id, rating")
                .eq("message_id", message_id)
                .eq("user_id", user.id)
                .maybe_single()
                .execute()
            )
            current_rating = (
                existing_feedback.data.get("rating") if existing_feedback.data else None
            )
            new_rating = value if current_rating != value else None
            if existing_feedback.data:
                self.supabase_client.table("feedback").update(
                    {"rating": new_rating}
                ).eq("id", existing_feedback.data["id"]).execute()
            else:
                self.supabase_client.table("feedback").insert(
                    [
                        {
                            "message_id": message_id,
                            "user_id": user.id,
                            "rating": new_rating,
                        }
                    ]
                ).execute()
            for i, msg in enumerate(self.messages):
                if msg["id"] == message_id:
                    self.messages[i]["feedback"] = new_rating
                    break
            self.messages = self.messages
        except Exception as e:
            logging.exception(f"Error submitting feedback: {e}")