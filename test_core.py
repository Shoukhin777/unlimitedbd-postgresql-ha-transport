# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch,MagicMock
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_tls(self):
        self.assertTrue(run(E)["transport_ready"])
    def test_db_not_claimed(self):
        self.assertFalse(run(E)["database_ready"])
    def test_refused(self):
        self.assertFalse(run({"negotiation":"N","tls_verified":False})["transport_ready"])
    def test_invalid(self):
        self.assertRaises(ValueError,run,{"negotiation":"N","tls_verified":True})
    def test_no_connection(self):
        from core import probe
        with patch("core.socket.create_connection",side_effect=OSError):self.assertEqual(probe("example.test",5432)["negotiation"],"unreachable")
    def test_negotiation_socket(self):
        import socket,threading,struct
        from core import probe
        s=socket.socket();s.bind(("127.0.0.1",0));s.listen(1);s.settimeout(5);received=[]
        def serve():
            with s.accept()[0] as c:received.append(c.recv(8));c.sendall(b"N")
        t=threading.Thread(target=serve);t.start()
        try:self.assertEqual(probe("127.0.0.1",s.getsockname()[1])["negotiation"],"N")
        finally:t.join(6);s.close()
        self.assertEqual(received,[struct.pack("!II",8,80877103)])
