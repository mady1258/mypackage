from mypackage import myModule

def test_top_n():
    assert myModule.top_n([8, 3, 2, 7, 4], 3) == [8, 7, 4]
    assert myModule.top_n([1, 2, 3, 4, 5], 2) == [5, 4]
    assert myModule.top_n([5, 5, 5, 5, 5], 1) == [5]
    assert myModule.top_n([], 3) == []