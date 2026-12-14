import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from here import get_calling_script_file_path, here


class TestHereFunctions(unittest.TestCase):
    @patch("here.here.get_ipython")
    def test_get_calling_script_file_path_jupyter(self, mock_get_ipython):
        mock_get_ipython.return_value = MagicMock(config=True)
        self.assertEqual(get_calling_script_file_path(), str(Path.cwd()))

    @patch("here.here.inspect.stack")
    @patch("here.here.get_ipython")
    def test_get_calling_script_file_path_script(self, mock_get_ipython, mock_stack):
        mock_get_ipython.return_value = None
        mock_stack.return_value = [
            SimpleNamespace(function="get_calling_script_file_path", filename="here/here.py"),
            SimpleNamespace(function="here", filename="here/here.py"),
            SimpleNamespace(function="main", filename="/tmp/my_project/scripts/main.py"),
        ]

        self.assertEqual(
            get_calling_script_file_path(),
            str(Path("/tmp/my_project/scripts")),
        )

    @patch("here.here.inspect.stack")
    @patch("here.here.get_ipython")
    def test_get_calling_script_file_path_interactive(self, mock_get_ipython, mock_stack):
        mock_get_ipython.return_value = None
        mock_stack.return_value = []
        self.assertEqual(get_calling_script_file_path(), str(Path.cwd()))

    def test_here_resolve_relative_path(self):
        with patch(
            "here.here.get_calling_script_file_path",
            return_value="/Users/username/my_workspace",
        ):
            self.assertEqual(here("data/output"), "/Users/username/my_workspace/data/output")

    def test_here_resolve_parent_path(self):
        with patch(
            "here.here.get_calling_script_file_path",
            return_value="/Users/username/my_workspace",
        ):
            self.assertEqual(here("../config"), "/Users/username/config")

    def test_here_resolve_empty_path(self):
        with patch(
            "here.here.get_calling_script_file_path",
            return_value="/Users/username/my_workspace",
        ):
            self.assertEqual(here(), "/Users/username/my_workspace")


if __name__ == "__main__":
    unittest.main()
