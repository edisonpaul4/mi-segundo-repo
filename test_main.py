import threading
import unittest
from http.client import HTTPConnection
from http.server import HTTPServer

from main import HelloHandler


class HelloHandlerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), HelloHandler)
        cls.server_thread = threading.Thread(target=cls.server.serve_forever)
        cls.server_thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server_thread.join()
        cls.server.server_close()

    def test_get_responses(self):
        for path, expected in (
            ("/live", "ok"),
            ("/live?check=1", "ok"),
            ("/hola", "chao"),
            ("/", "Hola mundo"),
        ):
            with self.subTest(path=path):
                connection = HTTPConnection("127.0.0.1", self.server.server_port)
                try:
                    connection.request("GET", path)
                    response = connection.getresponse()
                    self.assertEqual(response.status, 200)
                    self.assertEqual(response.read().decode("utf-8"), expected)
                finally:
                    connection.close()


if __name__ == "__main__":
    unittest.main()
