from scrims import schedule

def test_schedule():
    rows=schedule(['13:04','14:24'])
    assert rows[0][0]=='01:04 PM'
    assert rows[0][1]=='01:10 PM'
    assert rows[1][3] is True
