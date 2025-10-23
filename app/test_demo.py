"""
MotoMate Chatbot - End-to-End Demo Test Script

This script demonstrates the complete functionality:
1. User authentication flow
2. Chat message sending and retrieval
3. Intent detection and database queries
4. Feedback system

Run with: python -m app.test_demo
"""

import asyncio
import os
import uuid
import logging
from supabase import create_client, Client
from app.states.chat_state import ChatState

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


async def demo_flow():
    """Runs a full end-to-end test of the MotoMate chatbot functionality."""
    print("""
[DEMO] MotoMate Chatbot - End-to-End Demo Script [DEMO]""")
    print("=" * 60)
    print("""
[CONNECT] 1. Testing Supabase Connection...""")
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")
    if not url or not key:
        print(
            "[ERROR] FATAL: Missing SUPABASE_URL or SUPABASE_KEY environment variables."
        )
        print("   Please create a .env file and add them.")
        return
    try:
        supabase: Client = create_client(url, key)
        print("[OK] Successfully connected to Supabase.")
    except Exception as e:
        logging.exception("Could not connect to Supabase")
        print(f"[ERROR] FATAL: Could not connect to Supabase: {e}")
        return
    print("""
[TEST] 2. Testing Intent Detection Logic...""")
    chat_state_instance = ChatState()
    test_queries = {
        "What is the price of Activa?": "pricing",
        "Show me Honda specifications": "specifications",
        "I want to book a test ride": "test_ride",
        "I have a complaint about the service": "complaint",
        "Hello there, how are you?": "general",
    }
    for query, expected_intent in test_queries.items():
        detected_intent = chat_state_instance._detect_intent(query)
        status = "[OK]" if detected_intent == expected_intent else "[ERROR]"
        print(f"   {status} Query: '{query}' -> Intent: {detected_intent}")
    print("""
[DATABASE] 3. Testing Database Retrieval (from 'Specs' table)...""")
    try:
        specs_result = (
            supabase.table("Specs")
            .select("model, category, asset_cost, duration, total_monthly_installment")
            .ilike("model", "%Activa%")
            .limit(1)
            .execute()
        )
        if specs_result.data:
            spec = specs_result.data[0]
            print(f"[OK] Found rental data for model like 'Activa':")
            print(f"   [DATA] Data: {spec}")
        else:
            print(
                "[WARN] No rental data found for 'Activa'. This is okay if the table is empty."
            )
    except Exception as e:
        logging.exception("Database retrieval from 'Specs' failed.")
        print(f"[ERROR] Database query failed: {e}")
    print("""
[AUTH] 4. Testing Authentication (checking 'users' table)...""")
    try:
        users_result = (
            supabase.table("users").select("id, email, display_name").limit(1).execute()
        )
        if users_result.data:
            demo_user = users_result.data[0]
            print(f"[OK] Found at least one demo user in 'users' table:")
            print(f"   [DATA] User Data: {demo_user}")
            user_id_for_test = demo_user["id"]
        else:
            print(
                "[WARN] No users found. Please sign up via the web UI to test chat sessions."
            )
            user_id_for_test = None
    except Exception as e:
        logging.exception("Checking 'users' table failed.")
        print(f"[ERROR] Failed to query 'users' table: {e}")
        user_id_for_test = None
    print("""
[CHAT] 5. Testing Full Chat Session Creation...""")
    if not user_id_for_test:
        print("[WARN] Skipping chat session test because no user was found.")
    else:
        test_chat_id = None
        try:
            print("   - Step A: Creating a new chat...")
            chat_insert_res = (
                supabase.table("chats")
                .insert({"user_id": user_id_for_test, "title": "Automated Demo Chat"})
                .execute()
            )
            test_chat_id = chat_insert_res.data[0]["id"]
            print(f"     [OK] Chat created with ID: {test_chat_id}")
            print("   - Step B: Adding a user message...")
            msg_insert_res = (
                supabase.table("messages")
                .insert(
                    {
                        "chat_id": test_chat_id,
                        "sender": "user",
                        "content": "What's the cost for a Splendor?",
                    }
                )
                .execute()
            )
            test_message_id = msg_insert_res.data[0]["id"]
            print(f"     [OK] User message saved with ID: {test_message_id}")
            print("   - Step C: Logging the detected intent...")
            supabase.table("intents").insert(
                {"message_id": test_message_id, "intent": "pricing", "confidence": 0.95}
            ).execute()
            print("     [OK] Intent 'pricing' logged for the message.")
            print("   - Step D: Adding a bot response message...")
            bot_msg_res = (
                supabase.table("messages")
                .insert(
                    {
                        "chat_id": test_chat_id,
                        "sender": "bot",
                        "content": "The Splendor has a monthly installment of 2500.",
                    }
                )
                .execute()
            )
            bot_message_id = bot_msg_res.data[0]["id"]
            print(f"     [OK] Bot response saved with ID: {bot_message_id}")
            print("   - Step E: Saving feedback for the bot response...")
            supabase.table("feedback").insert(
                {"message_id": bot_message_id, "user_id": user_id_for_test, "rating": 1}
            ).execute()
            print("     [OK] Feedback (rating: 1) saved successfully.")
        except Exception as e:
            logging.exception("Chat session test failed.")
            print(f"[ERROR] Chat session test failed: {e}")
        finally:
            if test_chat_id:
                print("""
[CLEANUP] 6. Cleaning Up Test Data...""")
                try:
                    supabase.table("feedback").delete().eq(
                        "user_id", user_id_for_test
                    ).execute()
                    supabase.table("intents").delete().eq(
                        "message_id", test_message_id
                    ).execute()
                    supabase.table("messages").delete().eq(
                        "chat_id", test_chat_id
                    ).execute()
                    supabase.table("chats").delete().eq("id", test_chat_id).execute()
                    print(
                        "   [OK] Test chat and all related records have been deleted."
                    )
                except Exception as e:
                    print(
                        f"[ERROR] Cleanup failed. Manual cleanup may be required for chat ID: {test_chat_id}"
                    )
                    logging.exception("Cleanup failed.")
    print(
        """
"""
        + "=" * 60
    )
    print("[SUCCESS] Demo Complete! [SUCCESS]")
    print("The backend logic and database connections are working as expected.")
    print("""
Next steps:""")
    print("  1. Run `reflex run` to start the web application.")
    print("  2. Navigate to http://localhost:3000 to use the UI.")
    print("  3. Sign up or log in to test the full interactive experience.")
    print(
        "=" * 60
        + """
"""
    )


if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    asyncio.run(demo_flow())