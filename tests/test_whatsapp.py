import pytest

from jobagent.errors import ToolError
from jobagent.tools.whatsapp import draft_whatsapp


def test_mexican_10_digit_number_gets_52_prefix():
    result = draft_whatsapp(phone="5512345678", message="Hola")
    assert result["phone"] == "525512345678"
    assert result["link"] == "https://wa.me/525512345678?text=Hola"


def test_number_with_country_code_is_kept():
    result = draft_whatsapp(phone="+52 55 1234 5678", message="Hi")
    assert result["phone"] == "525512345678"


def test_message_is_url_encoded():
    result = draft_whatsapp(phone="5512345678", message="Hola, soy Ana & tengo 5 años?")
    assert result["link"] == (
        "https://wa.me/525512345678?text=Hola%2C%20soy%20Ana%20%26%20tengo%205%20a%C3%B1os%3F"
    )


def test_too_short_number_is_an_error():
    with pytest.raises(ToolError, match="phone"):
        draft_whatsapp(phone="12345", message="Hola")


def test_empty_message_is_an_error():
    with pytest.raises(ToolError, match="message"):
        draft_whatsapp(phone="5512345678", message="   ")
