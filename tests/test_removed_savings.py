import importlib
import unittest

from support import HttpMock


class RemovedSavingsTest(unittest.TestCase):
    def test_client_has_no_savings_resource(self):
        client = HttpMock(self).client

        self.assertFalse(hasattr(client, "Savings"))

    def test_savings_modules_are_gone(self):
        for module in ("killb.savings", "killb.types.savings"):
            with self.subTest(module=module):
                with self.assertRaises(ModuleNotFoundError):
                    importlib.import_module(module)


if __name__ == "__main__":
    unittest.main()
