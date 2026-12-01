import datetime

import pytest

from scripts.zechub_bounty_alerts import is_claimable, quiet, MATCH_WORDS, TEST_TITLE


def test_quiet_replaces_mentions_and_refs():
    original = "Hello @user, see #123 and @team."
    expected = "Hello @​user, see #​123 and @​team."
    assert quiet(original) == expected


@pytest.mark.parametrize(
    "title,desc,expected_match",
    [
        ("Translate docs", "We need translation work", True),
        ("Random task", "Just a test", False),
        ("Newsletter update", "Weekly newsletter", True),
        ("Nonprofit grant", "Support a charity", True),
        ("Unrelated", "Nothing special", False),
    ],
)
def test_match_words_regex(title, desc, expected_match):
    combined = f"{title} {desc}"
    assert bool(MATCH_WORDS.search(combined)) == expected_match


def test_is_claimable_various_cases():
    today = datetime.date.today().isoformat()
    # Claimable bounty
    b1 = {
        "status": "TO_DO",
        "isApproved": True,
        "isPrivate": False,
        "assignees": [],
        "assignee": None,
        "title": "Valid bounty",
        "timeToComplete": f"{today}T23:59:59Z",
    }
    assert is_claimable(b1, today) is True

    # Not approved
    b2 = dict(b1, isApproved=False)
    assert is_claimable(b2, today) is False

    # Past deadline
    past_date = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
    b3 = dict(b1, timeToComplete=f"{past_date}T00:00:00Z")
    assert is_claimable(b3, today) is False

    # Test title should be ignored
    b4 = dict(b1, title="Test bounty")
    assert is_claimable(b4, today) is False

    # Private bounty should be ignored
    b5 = dict(b1, isPrivate=True)
    assert is_claimable(b5, today) is False