"""registry.loading() pauses the cyclic garbage collector while data loads (task #734)."""

import gc
import unittest

from pybot.core import registry


class LoadingPauseTest(unittest.TestCase):
    def setUp(self):
        self.was_enabled = gc.isenabled()
        gc.enable()

    def tearDown(self):
        if self.was_enabled:
            gc.enable()
        else:
            gc.disable()

    def test_pauses_then_resumes(self):
        with registry.loading():
            self.assertFalse(gc.isenabled())
        self.assertTrue(gc.isenabled())

    def test_nested_pause_resumes_only_at_outermost_exit(self):
        with registry.loading():
            with registry.loading():
                self.assertFalse(gc.isenabled())
            self.assertFalse(gc.isenabled())
        self.assertTrue(gc.isenabled())

    def test_leaves_collector_off_when_it_was_off(self):
        gc.disable()
        with registry.loading():
            pass
        self.assertFalse(gc.isenabled())

    def test_error_inside_still_resumes(self):
        with self.assertRaises(ValueError):
            with registry.loading():
                raise ValueError("bad table")
        self.assertTrue(gc.isenabled())
        self.assertEqual(registry._pause["depth"], 0)

    def test_data_modules_load_in_name_order_and_resume(self):
        names = [m.__name__ for m in registry.data_modules("pybot.usual")]
        self.assertTrue(names)
        self.assertEqual(names, sorted(names))
        self.assertTrue(gc.isenabled())


if __name__ == "__main__":
    unittest.main()
