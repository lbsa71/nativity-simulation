# SPEC-046 Swedish opening population

Status: active

## REQ-001 Seed Swedish families

Build a reproducible 2024 opening stock scaled to any requested population. Include existing partners, minors, earlier parity and ongoing pregnancies. Keep inferred links distinct from observed margins and exclude opening links from new births.

Use the lagged distribution of children per household to allow heterogeneous sibships. Include ongoing attempts separately from pregnancy without overwriting intentions for subsequent births. Count each existing person once.

[ADR-020#DEC-001](../adrs/ADR-020.md#dec-001-design)

## REQ-002 Check independent outcomes

Check totals and household consistency. Compare forward outcomes with withheld 2024 SCB flows and maternal ages. Preserve batch, archive and historical scenario behavior.

[ADR-020#DEC-002](../adrs/ADR-020.md#dec-002-evaluation)
