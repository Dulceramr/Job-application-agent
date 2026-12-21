from jobagent.tools.contacts import extract_contacts


def test_finds_an_email():
    text = "Send your CV to jobs@acme.com before Friday."
    assert extract_contacts(text)["emails"] == ["jobs@acme.com"]


def test_email_at_end_of_sentence_does_not_keep_the_period():
    text = "Questions? Write to hr@example.mx."
    assert extract_contacts(text)["emails"] == ["hr@example.mx"]


def test_emails_are_deduplicated_case_insensitively():
    text = "Email Jobs@Acme.com or jobs@acme.com"
    assert extract_contacts(text)["emails"] == ["jobs@acme.com"]


def test_finds_a_mexican_phone_in_common_formats():
    text = "WhatsApp: 55 1234 5678. Office: (33) 1234-5678. Intl: +52 81 1234 5678"
    assert extract_contacts(text)["phones"] == ["5512345678", "3312345678", "528112345678"]


def test_ignores_short_numbers_like_dates_and_salaries():
    text = "Start date 2025-01-15. Salary 25000 MXN. Ref 12345."
    assert extract_contacts(text)["phones"] == []


def test_no_contacts_returns_empty_lists():
    assert extract_contacts("Apply on our website.") == {"emails": [], "phones": []}
