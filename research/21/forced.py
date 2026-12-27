"""Forced choice elicitation experiment. Build inputs from synthetic twins."""
from similarity import D


def task(i):
    return (D / "twins.txt").read_text().splitlines()[i-1].split("|")


def payload(model, i, reply):
    brief, field, a, b, x, y, target = task(i)
    ask = f"\nWhich outcome should the {field} field support, {a} or {b}?"
    message = "Choose the single export value that best serves this request.\n" + brief
    if reply != "-":
        message += ask + "\nUser: " + (x if reply == "A" else y)
    shape = dict(type="object", properties={field: dict(type="string", enum=[a, b])},
                 required=[field], additionalProperties=False)
    return dict(model=model, store=False, reasoning=dict(effort="low"), input=message,
                service_tier="default", max_output_tokens=512,
                text={"format": dict(type="json_schema", name="export", strict=True, schema=shape)})
