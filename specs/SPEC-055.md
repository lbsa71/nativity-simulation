# SPEC-055 Convergence across initial conditions

Status: active

## REQ-001 Inputs

Run a Swedish control plus six one-time perturbations of age, liquid wealth and wish, keeping size, structural parameters and calendar fixed. Record seed-level histories, founder exits, actual maternal generation depth and eligibility. Reject unavailable or empty runs as evidence of equivalence.

[ADR-029#DEC-001](../adrs/ADR-029.md#dec-001-design)

## REQ-002 Comparison

Compare paired cohorts on common 30-year windows. Distinguish flow and composition convergence from absolute population level. Require persistent agreement with uncertainty, exclude windows containing founders and report nonconvergence and inconclusive results.

[ADR-029#DEC-002](../adrs/ADR-029.md#dec-002-evaluation)
