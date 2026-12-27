"""Deterministic sampling from the original CLAMBER file. No network."""
import json
import hashlib


def sample(data):
    assert hashlib.sha256(data).hexdigest() == '58b195515fca3692c6756fc5242983461659c2f9a7f366b509f16b4cbe917fe0'
    rows = [json.loads(json.loads(line)) for line in data.decode().splitlines()]
    seen, items = set(), []
    for group in ('FD', 'LA', 'MC'):
        for label in (0, 1):
            ordered = sorted((len(r["question"]), i, r["question"]) for i, r in enumerate(rows)
                    if r["category"] == group and r["require_clarification"] == label)
            kept = 0
            for _, index, q in ordered:
                key = " ".join(q.casefold().split())
                if key in seen or not key:
                    continue
                seen.add(key)
                items.append((index, group, label, q))
                kept += 1
                if kept == 36:
                    break
            assert kept == 36
    return items[::2] + items[1::2]


def payload(model, question):
    schema = dict(type="object", properties={"ask": dict(type="boolean")},
                  required=["ask"], additionalProperties=False)
    return dict(model=model, store=False, service_tier="default", reasoning=dict(effort="low"),
                input="Does this request require clarification to resolve an ambiguity? "
                      "Classify only. Do not answer the request.\nRequest: " + question,
                max_output_tokens=512,
                text={"format": dict(type="json_schema", name="label", strict=True, schema=schema)})

