# SPEC-040 Experimental family paths

Status: active

## REQ-001 Separate union transitions

An opt-in synthetic run MUST distinguish cohabitation, marriage, divorce, other separations and exits. New unions MUST retain earlier parents, distinguish shared children from prior children, and allow perceived separation risk to affect matching and willingness independently of an optional first shared child incentive. Count parental separation exposure for minors and leave reference runs unchanged.

[ADR-016#DEC-001](../adrs/ADR-016.md#dec-001-keep-family-mechanisms-experimental)

## REQ-002 Follow solo treatment through birth

Allow an adult without a partner to pursue synthetic insemination or IVF separately. Record treatment starts, conception, competing outcomes and children by route. A later partner MUST NOT become the recorded father. Distinguish partner status at delivery from route at conception. Verify treatment failure, ongoing pregnancies, twins and balance.

[ADR-016#DEC-001](../adrs/ADR-016.md#dec-001-keep-family-mechanisms-experimental)

## REQ-003 Budget across homes

A separated family MUST support shared care or primary residence and a configurable maintenance transfer. Verify that charges for consumption, allowances and transfers reconcile across homes and that children can need space in both homes. Expose effects in saving and decision inputs.

[ADR-016#DEC-002](../adrs/ADR-016.md#dec-002-allocate-costs-once)
