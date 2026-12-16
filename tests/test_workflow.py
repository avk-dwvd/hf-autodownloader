"""Offline regression checks for CLI input and repository paths."""

import argparse
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from hf_autodownloader.api import download_repository_file
from hf_autodownloader.main import destination_for, run


class WorkflowTests(unittest.TestCase):
    def test_expands_quoted_home_directory(self):
        args = argparse.Namespace(
            repo_id="owner/model",
            parent_dir=Path("~/Downloads"),
            output_name="model",
            revision=None,
        )
        with patch(
            "hf_autodownloader.main.list_repository_files", return_value=[]
        ) as list_files:
            self.assertEqual(run(args), 0)
            list_files.assert_called_once_with("owner/model", revision=None)
        with patch(
            "hf_autodownloader.main.destination_for", return_value=Path("/tmp")
        ) as destination:
            with patch("hf_autodownloader.main.list_repository_files", return_value=[]):
                run(args)
            self.assertEqual(
                destination.call_args.args[0],
                Path("~/Downloads").expanduser().resolve(),
            )

    def test_rejects_empty_output_name(self):
        with self.assertRaises(ValueError):
            destination_for(Path("/tmp"), "owner/model", "")

    def test_rejects_invalid_repository_id(self):
        args = argparse.Namespace(
            repo_id="a/b/c", parent_dir=None, output_name=None, revision=None
        )
        with patch("hf_autodownloader.main.ask_for_parent_directory") as prompt:
            self.assertEqual(run(args), 2)
            prompt.assert_not_called()

    def test_rejects_unsafe_paths_before_downloading(self):
        for path in (
            "",
            ".",
            "../outside",
            "/absolute",
            r"folder\..\outside",
            r"C:\outside",
            "a\0b",
        ):
            with (
                self.subTest(path=path),
                patch("hf_autodownloader.api.hf_hub_download") as download,
            ):
                with self.assertRaises(ValueError):
                    download_repository_file("owner/model", path, Path("/tmp"))
                download.assert_not_called()

    def test_rejects_existing_symlink_outside_destination(self):
        with (
            tempfile.TemporaryDirectory() as root,
            tempfile.TemporaryDirectory() as outside,
        ):
            destination = Path(root)
            (destination / "link").symlink_to(outside, target_is_directory=True)
            with patch("hf_autodownloader.api.hf_hub_download") as download:
                with self.assertRaises(ValueError):
                    download_repository_file("owner/model", "link/file", destination)
                download.assert_not_called()

    def test_accepts_nested_repository_path(self):
        with patch(
            "hf_autodownloader.api.hf_hub_download", return_value="/tmp/file"
        ) as download:
            download_repository_file("owner/model", "nested/file", Path("/tmp"))
            self.assertEqual(download.call_args.kwargs["filename"], "nested/file")


if __name__ == "__main__":
    unittest.main()
