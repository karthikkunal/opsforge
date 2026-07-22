from opsforge_bridge.signing import generate_keypair,sign_payload,verify_payload
def test_sign_verify(tmp_path):
    priv=tmp_path/'k'; pub=tmp_path/'k.pub'; generate_keypair(priv,pub); env=sign_payload({'name':'secure'},priv); assert verify_payload({'name':'secure'},env,pub); assert not verify_payload({'name':'changed'},env,pub)
