from mdlite import convert


def test_paragraph_and_bold():
    assert convert("a **b** c") == "<p>a <strong>b</strong> c</p>"


def test_link():
    assert convert("see [x](http://e.com)") == '<p>see <a href="http://e.com">x</a></p>'


def test_two_links():
    assert convert("[a](1) [b](2)") == '<p><a href="1">a</a> <a href="2">b</a></p>'


def test_nested_brackets():
    assert convert("[[a](1)](2)") == '<p><a href="2"><a href="1">a</a></a></p>'.replace("&lt;", "<")


def test_code():
    assert convert("`x < y`") == "<p><code>x &lt; y</code></p>"


def test_repeated_headings():
    assert convert("# Hi\n# Hi\n# Hi").count("id=") == 3
    assert 'id="hi-3"' in convert("# Hi\n# Hi\n# Hi")


def test_heading_level():
    assert convert("### Deep") == '<h3 id="deep">Deep</h3>'
