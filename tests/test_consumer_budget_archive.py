import hashlib
import unittest
from pathlib import Path
from unittest.mock import patch

from nativity.consumer_budget_archive import Brochure, archive_brochures


class ConsumerBudgetArchiveTests(unittest.TestCase):
    # @spec SPEC-037#REQ-003 @adr ADR-014#DEC-003
    brochure = b"%PDF-1.7\nSynthetic brochure fixture\n%%EOF"
    source = Brochure(
        "sample.pdf", "https://example.test/consumer.pdf", hashlib.sha256(brochure).hexdigest()
    )
    destination = Path("outputs/konsumentverket-test")

    def test_saves_verified_download_and_reuses_identical_cache(self) -> None:
        # @spec SPEC-037#REQ-003 @adr ADR-014#DEC-003
        path = self.destination / self.source.filename
        with (
            patch.object(Path, "read_bytes", side_effect=[FileNotFoundError, self.brochure]),
            patch.object(Path, "mkdir") as mkdir,
            patch.object(Path, "write_bytes") as save,
            patch.object(Path, "replace") as replace,
            patch("nativity.consumer_budget_archive.TemporaryDirectory") as temporary,
            patch("nativity.consumer_budget_archive.fetch", return_value=self.brochure) as fetch,
        ):
            temporary.return_value.__enter__.return_value = str(self.destination / "temporary")
            self.assertEqual(archive_brochures(self.destination, (self.source,)), [path])
            self.assertEqual(archive_brochures(self.destination, (self.source,)), [path])
        mkdir.assert_called_with(parents=True, exist_ok=True)
        fetch.assert_called_once_with(self.source.url)
        temporary.assert_called_once_with(dir=self.destination)
        save.assert_called_once_with(self.brochure)
        replace.assert_called_once_with(path)

    def test_rejects_an_error_page_or_an_unexpected_pdf_before_writing(self) -> None:
        # @spec SPEC-037#REQ-003 @adr ADR-014#DEC-003
        for content in (b"<html>Error</html>", b"%PDF-1.7\nWrong edition"):
            with (
                self.subTest(content=content),
                patch.object(Path, "read_bytes", return_value=b"previous download"),
                patch.object(Path, "mkdir"),
                patch.object(Path, "write_bytes") as save,
                patch.object(Path, "replace") as replace,
                patch("nativity.consumer_budget_archive.fetch", return_value=content),
                self.assertRaisesRegex(ValueError, "unexpected PDF"),
            ):
                archive_brochures(self.destination, (self.source,))
            save.assert_not_called()
            replace.assert_not_called()
