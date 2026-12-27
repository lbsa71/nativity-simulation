"""Run the dating-app null diagnostic as a Python module."""

# @spec SPEC-030#REQ-003 @adr ADR-008#DEC-003
from . import main

# @spec SPEC-030#REQ-003 @adr ADR-008#DEC-003
if __name__ == "__main__":
    raise SystemExit(main())
