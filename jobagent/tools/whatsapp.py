"""draft_whatsapp: build a wa.me link. It never sends anything."""

import re
from urllib.parse import quote

from jobagent.errors import ToolError

MEXICO_COUNTRY_CODE = "52"


def normalize_phone(phone: str) -> str:
    """Return digits only, with a country code.

    A 10-digit number is treated as Mexican and gets the 52 prefix.
    11 to 15 digits are assumed to already include a country code.
    """
    digits = re.sub(r"\D", "", phone)
    if len(digits) == 10:
        return MEXICO_COUNTRY_CODE + digits
    if 11 <= len(digits) <= 15:
        return digits
    raise ToolError(f"Invalid phone number {phone!r}: expected 10 digits (Mexico) or a full international number.")


def draft_whatsapp(phone: str, message: str) -> dict[str, str]:
    if not message.strip():
        raise ToolError("The WhatsApp message is empty.")

    number = normalize_phone(phone)
    # safe="" encodes every special character, including "/", "&" and "?"
    link = f"https://wa.me/{number}?text={quote(message, safe='')}"
    return {"phone": number, "link": link}
