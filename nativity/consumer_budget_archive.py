"""Download and verify the archived Konsumentverket brochures."""

import argparse
import hashlib
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import cast
from urllib.request import urlopen


@dataclass(frozen=True)
class Brochure:
    filename: str
    url: str
    sha256: str

    def matches(self, content: bytes) -> bool:
        # @spec SPEC-037#REQ-003 @adr ADR-014#DEC-003
        return content.startswith(b"%PDF-") and hashlib.sha256(content).hexdigest() == self.sha256


# @spec SPEC-037#REQ-003 @adr ADR-014#DEC-003
_BROCHURES = (
    Brochure(
        "koll-pa-pengarna-2024-umea.pdf",
        "https://www.umea.se/download/18.29fcd18218c0eabc4ad318/1701093066157/"
        "koll-pa-pengarna-2024-konsumentverket.pdf",
        "3669ca443abba8f31403eb7650f63ce94e3d36d95f9988ea4efebb47c6f5e47f",
    ),
    Brochure(
        "koll-pa-pengarna-2025-vfab.pdf",
        "https://www.vfab.se/wp-content/uploads/2025/06/Koll-pa-pengarna.pdf",
        "ee18c3a7232ceb8a738020b9a0b6a44796388e4dc109632558311dadb9ef4ca5",
    ),
)


def fetch(url: str) -> bytes:
    # @spec SPEC-037#REQ-003 @adr ADR-014#DEC-003
    with urlopen(url, timeout=30) as response:
        return cast(bytes, response.read())


def archive_brochures(destination: Path, sources: tuple[Brochure, ...] = _BROCHURES) -> list[Path]:
    # @spec SPEC-037#REQ-003 @adr ADR-014#DEC-003
    destination.mkdir(parents=True, exist_ok=True)
    paths = []
    for source in sources:
        path = destination / source.filename
        try:
            cached = path.read_bytes()
        except FileNotFoundError:
            cached = b""
        if not source.matches(cached):
            downloaded = fetch(source.url)
            if not source.matches(downloaded):
                raise ValueError(f"unexpected PDF for {source.filename}: {source.url}")
            with TemporaryDirectory(dir=destination) as staging:
                copy = Path(staging, source.filename)
                copy.write_bytes(downloaded)
                copy.replace(path)
        paths.append(path)
    return paths


def main() -> None:
    # @spec SPEC-037#REQ-003 @adr ADR-014#DEC-003
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--destination", type=Path, default=Path("outputs/konsumentverket"))
    args = parser.parse_args()
    for path in archive_brochures(args.destination):
        print(path)


if __name__ == "__main__":
    main()
