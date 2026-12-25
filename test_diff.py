from diff import diff

def test_added_field():
    result = diff({"a": 1}, {"a": 1, "b": 2})
    assert result["added"] == {"b": 2}
    assert result["removed"] == {}
    assert result["changed"] == {}

def test_removed_field():
    result = diff({"a": 1, "b": 2}, {"a": 1})
    assert result["added"] == {}
    assert result["removed"] == {"b": 2}
    assert result["changed"] == {}

def test_changed_field():
    result = diff({"a": 1, "b": 2}, {"a": 1, "b": 3})
    assert result["added"] == {}
    assert result["removed"] == {}
    assert result["changed"] == {"b": (2, 3)}