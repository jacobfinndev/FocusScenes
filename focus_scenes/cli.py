import argparse
from .models import Scene
from .storage import Storage
from .timer import Timer


def _cmd_new(args: argparse.Namespace) -> None:
    store = Storage()
    scenes = store.load()
    scene = Scene(title=args.title)
    for it in args.item or []:
        scene.add_item(it)
    scenes.append(scene)
    store.save(scenes)
    print(f"added: {scene.title} ({len(scene.items)} items)")


def _cmd_list(_: argparse.Namespace) -> None:
    store = Storage()
    scenes = store.load()
    if not scenes:
        print("no scenes yet")
        return
    for idx, s in enumerate(scenes):
        pct = int(s.score() * 100)
        print(f"[{idx}] {s.title} — {pct}% done ({len(s.items)} items)")


def _cmd_toggle(args: argparse.Namespace) -> None:
    store = Storage()
    scenes = store.load()
    try:
        s = scenes[args.scene]
        s.toggle(args.index)
    except (IndexError, ValueError):
        print("invalid indices")
        return
    store.save(scenes)
    print("toggled")


def _cmd_start(args: argparse.Namespace) -> None:
    t = Timer(args.minutes)
    print(f"starting {args.minutes} min timer… (Ctrl+C to stop)")
    try:
        t.start()
    except KeyboardInterrupt:
        t.pause()
        print("\npaused")
    finally:
        print("remaining:", max(0, t.remaining), "s")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="fs", description="FocusScenes CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    pn = sub.add_parser("new", help="add a new scene")
    pn.add_argument("--title", required=True)
    pn.add_argument("--item", action="append", help="add checklist item (repeat)")
    pn.set_defaults(func=_cmd_new)

    pl = sub.add_parser("list", help="list scenes")
    pl.set_defaults(func=_cmd_list)

    pt = sub.add_parser("toggle", help="toggle item done")
    pt.add_argument("scene", type=int, help="scene index from list")
    pt.add_argument("index", type=int, help="item index in scene")
    pt.set_defaults(func=_cmd_toggle)

    pd = sub.add_parser("drop", help="remove a scene by index")
    pd.add_argument("index", type=int)
    pd.set_defaults(func=lambda a: print("removed" if Storage().remove(a.index) else "invalid index"))

    ps = sub.add_parser("start", help="start a short timer")
    ps.add_argument("--minutes", type=int, default=25, help="length of timer")
    ps.set_defaults(func=_cmd_start)

    return p


def main(argv=None) -> int:
    p = build_parser()
    args = p.parse_args(argv)
    args.func(args)
    return 0
