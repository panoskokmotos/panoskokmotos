import datetime
import pytest
from scripts import zechub_bounty_alerts as zba

def test_is_claimable_basic():
    today = "2026-12-01"
    bounty = {
        "status": "TO_DO",
        "isApproved": True,
        "isPrivate": False,
        "assignees": [],
        "assignee": None,
        "title": "Translate Zcash Shielded News",
        "timeToComplete": "2026-12-05T23:59:59Z",
    }
    assert zba.is_claimable(bounty, today) is True

def test_is_claimable_deadline_passed():
    today = "2026-12-10"
    bounty = {
        "status": "TO_DO",
        "isApproved": True,
        "isPrivate": False,
        "assignees": [],
        "assignee": None,
        "title": "Translate Zcash Shielded News",
        "timeToComplete": "2026-12-05T23:59:59Z",
    }
    assert zba.is_claimable(bounty, today) is False

def test_issue_for_missing_fields():
    bounty = {
        "id": "12345",
        "title": None,
        "bountyAmount": None,
        "team": None,
        "description": "Help translate the weekly shielded news.",
        "timeToComplete": None,
    }
    title, body, labels = zba.issue_for(bounty)
    # Title should contain a placeholder and 'N/A' for amount
    assert "ZecHub bounty:" in title
    assert "(N/A ZEC)" in title
    # Body should still contain the bounty URL and description
    assert f"bounty-id: {bounty['id']}" in body
    assert "Help translate the weekly shielded news." in body
    # Labels should always include the main label
    assert zba.LABEL in labels
    # Since the description does not contain any match words, MATCH_LABEL should not be present
    assert zba.MATCH_LABEL not in labels