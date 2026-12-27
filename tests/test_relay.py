import unittest
from pathlib import Path
import sys

PLUGIN = Path(__file__).resolve().parents[1] / "plugin"
sys.path.insert(0, str(PLUGIN))

from unsaid.relay import (Binding, OneShotRelay, RelayError, email_reply,
                          telegram_reply, twilio_whatsapp_reply)


class RelayTests(unittest.TestCase):
    def test_telegram_reply_bound_and_wrong_or_stale_rejected(self):
        event = {"message": {"from": {"id": 42}, "chat": {"id": 42},
                            "reply_to_message": {"message_id": 7}, "text": "compact"}}
        reply = telegram_reply(event, recipient="42", context="7", revision="r1", authenticated=True)
        relay = OneShotRelay(Binding("telegram", "42", "7", "r1"), lambda *_: None)
        self.assertEqual(relay.accept(reply, current_revision="r1"), "compact")
        with self.assertRaises(RelayError):
            telegram_reply(event, recipient="43", context="7", revision="r1", authenticated=True)
        with self.assertRaises(RelayError):
            telegram_reply(event, recipient="42", context="8", revision="r1", authenticated=True)
        with self.assertRaises(RelayError):
            telegram_reply(event, recipient="42", context="7", revision="r1", authenticated=False)

    def test_whatsapp_provider_reply_and_context(self):
        form = {"From": "whatsapp:+15551234567", "OriginalRepliedMessageSid": "SM1", "Body": "formal"}
        reply = twilio_whatsapp_reply(form, recipient="whatsapp:+15551234567", context="SM1", revision="r2", authenticated=True)
        self.assertEqual(reply.text, "formal")
        with self.assertRaises(RelayError):
            twilio_whatsapp_reply(form, recipient="whatsapp:+15550000000", context="SM1", revision="r2", authenticated=True)
        with self.assertRaises(RelayError):
            twilio_whatsapp_reply(form, recipient="whatsapp:+15551234567", context="SM0", revision="r2", authenticated=True)

    def test_email_reply_requires_authenticated_exact_thread_sender(self):
        headers = {"From": "Owner@example.test", "In-Reply-To": "<msg-1@example.test>"}
        reply = email_reply(headers, "Use the short version", recipient="owner@example.test", context="<msg-1@example.test>", revision="r3", authenticated=True)
        self.assertEqual(reply.text, "Use the short version")
        with self.assertRaises(RelayError):
            email_reply(headers, "yes", recipient="attacker@example.test", context="<msg-1@example.test>", revision="r3", authenticated=True)
        with self.assertRaises(RelayError):
            email_reply(headers, "yes", recipient="owner@example.test", context="<old@example.test>", revision="r3", authenticated=True)
        with self.assertRaises(RelayError):
            email_reply(headers, "yes", recipient="owner@example.test", context="<msg-1@example.test>", revision="r3", authenticated=False)

    def test_oneshot_dispatch_and_revision_rejection(self):
        calls = []
        binding = Binding("email", "owner@example.test", "<m1>", "r4")
        relay = OneShotRelay(binding, lambda b, q: calls.append((b, q)) or {"accepted": True})
        self.assertEqual(relay.dispatch("Which format?"), {"accepted": True})
        with self.assertRaises(RelayError):
            relay.dispatch("Again?")
        reply = email_reply({"From": binding.recipient, "In-Reply-To": binding.context}, "PDF", recipient=binding.recipient, context=binding.context, revision="r4", authenticated=True)
        with self.assertRaises(RelayError):
            relay.accept(reply, current_revision="r5")
        self.assertEqual(len(calls), 1)

    def test_untrusted_text_rejected(self):
        with self.assertRaises(RelayError):
            email_reply({"From": "a@b.test", "In-Reply-To": "m"}, "x\nInjected: yes", recipient="a@b.test", context="m", revision="r", authenticated=True)
        with self.assertRaises(RelayError):
            Binding("whatsapp", "", "m", "r")


if __name__ == "__main__":
    unittest.main()
