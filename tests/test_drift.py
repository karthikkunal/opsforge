from opsforge_bridge.drift import detect_drift
def test_drift():
    r=detect_drift({'ssh':'disabled'},{'ssh':'enabled'}); assert not r.clean and r.findings[0].severity=='high'
