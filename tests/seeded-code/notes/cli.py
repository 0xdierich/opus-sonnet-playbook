import argparse

from .store import Store


def fmt(item):
    tag = f" [{item['tag']}]" if item["tag"] else ""
    return f"{item['id']}. {item['text']}{tag}"


def main(argv=None, out=print):
    p = argparse.ArgumentParser(prog="notes")
    p.add_argument("--file", default="notes.json")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    a.add_argument("text")
    a.add_argument("--tag")
    l = sub.add_parser("list", help="list notes, newest first")
    l.add_argument("--tag")
    l.add_argument("--limit", type=int, metavar="N", help="show only the N newest notes")
    d = sub.add_parser("delete")
    d.add_argument("id", type=int)
    s = sub.add_parser("search")
    s.add_argument("word")
    args = p.parse_args(argv)
    store = Store(args.file)

    if args.cmd == "add":
        out(fmt(store.add(args.text, args.tag)))
    elif args.cmd == "list":
        items = store.load()
        if args.limit:
            items = items[-args.limit:]
        if args.tag:
            items = [i for i in items if i["tag"] == args.tag]
        for i in reversed(items):
            out(fmt(i))
    elif args.cmd == "delete":
        store.delete(args.id)
        out("Note deleted")
    elif args.cmd == "search":
        for i in store.search(args.word):
            out(fmt(i))
    return 0


if __name__ == "__main__":
    main()
