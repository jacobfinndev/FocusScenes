from focus_scenes.models import Scene
from focus_scenes.timer import Timer


def test_score_empty():
    s = Scene("x")
    assert s.score() == 0


def test_add_and_toggle():
    s = Scene("y")
    s.add_item("one")
    s.toggle(0)
    assert s.done[0] is True


def test_timer_init_guard():
    try:
        Timer(0)
        assert False, "expected ValueError"
    except ValueError:
        assert True
