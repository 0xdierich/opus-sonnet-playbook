from notes.cli import main


def run(tmp_path, *argv):
    lines = []
    main(["--file", str(tmp_path / "n.json"), *argv], out=lines.append)
    return lines


def test_add_and_list_newest_first(tmp_path):
    run(tmp_path, "add", "milk")
    run(tmp_path, "add", "bread", "--tag", "shop")
    assert run(tmp_path, "list") == ["2. bread [shop]", "1. milk"]


def test_list_by_tag(tmp_path):
    run(tmp_path, "add", "milk", "--tag", "shop")
    run(tmp_path, "add", "call Sam")
    assert run(tmp_path, "list", "--tag", "shop") == ["1. milk [shop]"]


def test_list_limit(tmp_path):
    run(tmp_path, "add", "milk")
    run(tmp_path, "add", "bread")
    assert len(run(tmp_path, "list", "--limit", "5")) == 2
