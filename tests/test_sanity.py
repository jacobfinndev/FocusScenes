from focus_scenes.models import Scene


def test_score_empty():
    s = Scene("x")
    assert s.score() == 0


def test_add_and_toggle():
    s = Scene("y")
    s.add_item("one")
    s.toggle(0)
    assert s.done[0] is True

