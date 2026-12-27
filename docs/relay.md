# Optional verified-channel relay primitives

This module is a small host-side adapter. It does not connect to Telegram, an email service, or WhatsApp. It stores no credentials and starts no background process. The host supplies an already-authorized send callback and must authenticate inbound provider events before passing `authenticated=True`.

## Boundary

Create a `Binding` only from trusted host state. Bind the exact channel, recipient, provider message/thread context, and a unique revision token for that question. In the [integrated workflow](workflow.md), this token must be the ticket’s question ID. The separate integer task revision is checked by the ledger. Do not let model input choose or replace these values. Dispatch once with `OneShotRelay`. Any timeout or exception consumes this in-memory attempt. The host must persist its own idempotency record and reconcile uncertain delivery across restarts.

Normalize a provider event with one of `telegram_reply`, `twilio_whatsapp_reply`, or `email_reply`. Then pass the result to `accept` with the host's current revision. Wrong sender, unauthenticated input, unthreaded or stale context, revision mismatch, empty text, and control-character injection are rejected. Do not use a reply to grant permission. Validate its meaning and apply only the resolved part of the work.

## Provider requirements

- **Telegram Bot API.** Webhooks can be configured with a `secret_token`; validate the `X-Telegram-Bot-Api-Secret-Token` header in the web framework before normalization. Use a private chat and bind both sender and chat IDs. Require the user's message to reply to the exact sent message ID. Telegram bots cannot start a conversation until the user first starts or adds the bot. See the [Bot API](https://core.telegram.org/bots/api) and [official bot overview](https://core.telegram.org/bots).
- **WhatsApp through Twilio.** Validate `X-Twilio-Signature` using Twilio's official SDK request validator, with the exact public webhook URL and all request parameters. Twilio documents `From`, `Body`, and, for replies to eligible recent messages, `OriginalRepliedMessageSid`. The adapter requires that original message SID for a threaded reply. A normal free-text message without this context is rejected. See [Twilio inbound webhook parameters](https://www.twilio.com/docs/messaging/guides/webhook-request) and [signature guidance](https://www.twilio.com/docs/usage/webhooks/webhooks-faq). Twilio may retry webhooks. Persist and deduplicate message SIDs in the host before invoking this adapter.
- **Email.** There is no universal authenticated email webhook payload. The host must use its chosen provider's authenticated API or webhook verification, resolve the normalized sender address, and pass the exact `In-Reply-To` message ID. Untrusted display names, subject-only matching, and an unverified `From` header are not enough. This package intentionally does not implement provider-specific authentication.

These channel shapes follow documented provider fields. Authentication and public webhook deployment are host responsibilities. No secrets, subscription, paid API key, billing change, account setup, message send, or network call is included here.

## Local mock roundtrip

```python
from unsaid.relay import Binding, OneShotRelay, telegram_reply

binding = Binding("telegram", "42", "7", "job-revision-3")
sent = []
relay = OneShotRelay(binding, lambda target, question: sent.append((target, question)))
relay.dispatch("Should the title mention the date?")
update = {"message": {
    "from": {"id": 42}, "chat": {"id": 42},
    "reply_to_message": {"message_id": 7}, "text": "Yes, include May 8."
}}
reply = telegram_reply(update, recipient="42", context="7",
                       revision="job-revision-3", authenticated=True)
assert relay.accept(reply, current_revision="job-revision-3") == "Yes, include May 8."
```

The test suite uses mock payloads only and makes no network requests. Run `python3 -m unittest discover -s tests -p test_relay.py` from the repository root.
