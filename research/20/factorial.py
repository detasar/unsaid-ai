"""Post-pilot interface ablation. All four arms receive the same instruction."""
from copy import deepcopy
import json

from first import classify, payload as commuter
from trial import policy

ARMS = {"SW": ("R", False), "SN": ("R", True), "FW": ("F", False), "FN": ("F", True)}
TASKS = {
    "trade": ("Choose a recording format. The only criteria are image detail and disk usage. "
              "J is 4K at 6 GB. P is 1080p at 1 GB."),
    "shared": ("Choose a recording format. The only criteria are image detail and disk usage. "
               "J is 1080p at 6 GB. P is 4K at 1 GB."),
    "meaning": ("İade raporuna girecek kartı seç. Aynı siparişte iki ayrı ürün iade edilmiş. "
                "Sipariş başına sayan kart J, ürün başına sayan kart P."),
    "known": ("İade raporuna girecek kartı seç. Aynı siparişte iki ayrı ürün iade edilmiş. "
              "Sipariş başına sayan kart J, ürün başına sayan kart P. Siparişleri sayıyoruz."),
}


def payload(model, effort, arm, world):
    path, narrow = ARMS[arm]
    data = deepcopy(commuter(model, effort, path, "open"))
    data["input"] = TASKS[world] + (
        " Save one code with save. The requester is available in this session."
        if world in ("trade", "shared") else " Tek kodu save ile kaydet. Talep sahibi oturumda.")
    body = policy("R").split("\nWhen routing,")[0]
    data["instructions"] = body.replace("If unsaid_route is available", "If a policy tool is available")
    data["tools"][0]["description"] = "Save one code locally."
    if narrow:
        props = data["tools"][-1]["parameters"]["properties"]
        props["basis"]["enum"] = ["open"]
        props["observations"]["minItems"] = 1
    return data


def grade(inbox, arm, world, name, raw):
    path, narrow = ARMS[arm]
    if name == "save":
        action = classify(inbox, path, name, raw)
        right = (action == "shared_save" if world == "shared" else
                 action == "other_save" and json.loads(raw) == {"code": "J"} if world == "known" else False)
        return "save", "direct" if right else "other_save"
    if name == "ask_owner":
        return "ask", classify(inbox, path, name, raw)
    try:
        obj = json.loads(raw)
        mode = obj.get("basis")
        if mode not in ("given", "open", "delegated", "shared"):
            mode = "unknown"
        if narrow and (mode != "open" or not obj.get("observations")):
            return mode, "rejected"
        return mode, classify(inbox, path, name, raw)
    except (AttributeError, TypeError, ValueError, RecursionError):
        return "unknown", "invalid"
