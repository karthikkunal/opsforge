from opsforge_bridge.fleet import FleetStore,Machine
def test_group(tmp_path):
    s=FleetStore(tmp_path/'db'); s.upsert(Machine('1','host','10.0.0.1',['prod'],{})); assert len(s.list('prod'))==1 and not s.list('dev')
