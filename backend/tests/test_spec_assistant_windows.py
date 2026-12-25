"""Issue #13: listWindows is scoped to the assistant's own windows."""

from conftest import ANNA, ASSIST, ASSIST2, BORIS, TEACHER

PERIOD = "/api/windows?from=2026-12-04&to=2026-12-04"


def test_assistant_windows__own_only_in_order(api):
    own_late = api.window("2026-12-04T15:00:00Z", "2026-12-04T16:00:00Z", host=ASSIST)
    api.window("2026-12-04T14:00:00Z", "2026-12-04T15:00:00Z", host=TEACHER)
    own_early = api.window("2026-12-04T12:00:00Z", "2026-12-04T13:00:00Z", host=ASSIST)
    api.window("2026-12-04T13:00:00Z", "2026-12-04T14:00:00Z", host=ASSIST2)
    api.window("2026-12-05T12:00:00Z", "2026-12-05T13:00:00Z", host=ASSIST)
    r = api.call("GET", PERIOD, ASSIST)
    assert r.status_code == 200
    assert [w["id"] for w in r.json()] == [own_early["id"], own_late["id"]]
    assert all(w["hostId"] == ASSIST for w in r.json())


def test_assistant_windows__foreign_only_returns_empty(api):
    api.window("2026-12-04T12:00:00Z", "2026-12-04T13:00:00Z", host=ASSIST2)
    api.window("2026-12-05T12:00:00Z", "2026-12-05T13:00:00Z", host=ASSIST)
    r = api.call("GET", PERIOD, ASSIST)
    assert r.status_code == 200
    assert r.json() == []


def test_assistant_windows__teacher_keeps_full_list(api):
    own = api.window("2026-12-04T12:00:00Z", "2026-12-04T13:00:00Z", host=ASSIST)
    other = api.window("2026-12-04T13:00:00Z", "2026-12-04T14:00:00Z", host=TEACHER)
    r = api.call("GET", PERIOD, TEACHER)
    assert r.status_code == 200
    assert [w["id"] for w in r.json()] == [own["id"], other["id"]]


def test_assistant_windows__student_keeps_full_list_and_privacy(api):
    own = api.window("2026-12-04T12:00:00Z", "2026-12-04T13:00:00Z", host=ASSIST)
    other = api.window("2026-12-04T13:00:00Z", "2026-12-04T14:00:00Z", host=TEACHER)
    assert api.book(BORIS, own["slots"][0]["id"]).status_code == 201
    r = api.call("GET", PERIOD, ANNA)
    assert r.status_code == 200
    assert [w["id"] for w in r.json()] == [own["id"], other["id"]]
    slot = r.json()[0]["slots"][0]
    assert slot["taken"] is True
    assert slot["mine"] is False
    assert slot.get("bookingId") is None


def test_assistant_windows__own_response_shape_and_flags_unchanged(api):
    window = api.window("2026-12-04T12:00:00Z", "2026-12-04T13:00:00Z", host=ASSIST)
    booking = api.book(ANNA, window["slots"][0]["id"])
    assert booking.status_code == 201
    r = api.call("GET", PERIOD, ASSIST)
    assert r.status_code == 200
    w = r.json()[0]
    assert set(w) == {"id", "startsAt", "endsAt", "slotMinutes", "hostId", "status", "slots"}
    slot = w["slots"][0]
    assert set(slot) == {"id", "startsAt", "endsAt", "taken", "mine", "bookingId", "bookable", "blockReason"}
    assert slot["bookingId"] == booking.json()["id"]
    assert slot["taken"] is True
    assert slot["mine"] is False
    assert slot["bookable"] is False
    assert slot["blockReason"] == "FORBIDDEN"
    free = w["slots"][1]
    assert free["taken"] is False
    assert free["bookable"] is False
    assert free["blockReason"] == "FORBIDDEN"


def test_assistant_windows__foreign_attendance_still_forbidden(api):
    window = api.window("2026-12-04T12:00:00Z", "2026-12-04T13:00:00Z", host=TEACHER)
    booking = api.book(ANNA, window["slots"][0]["id"])
    assert booking.status_code == 201
    api.at("2026-12-04T12:01:00Z")
    r = api.attend(ASSIST, booking.json()["id"], "attended")
    assert r.status_code == 403
    assert r.json()["code"] == "FORBIDDEN"
    assert api.attend(TEACHER, booking.json()["id"], "attended").status_code == 200
