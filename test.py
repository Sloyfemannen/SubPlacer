from functions import testsrt

def test_testsrt():
    assert testsrt("test.srt") == True
    assert testsrt("test.txt") == False

test_testsrt()

