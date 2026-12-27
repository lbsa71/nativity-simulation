# Specifications

<!-- specks:index -->
- [SPEC-001 Total live births by age](001-live-births/specks.md)
<!-- /specks:index -->

Describe one durable capability in SPEC-NNN.md or in a numbered folder with specks.md. List a paired Spec Kit folder through its specks.md. Link to an unpaired spec.md for authoring. Use a Status line with ready, active, blocked, implemented (existing behavior, no dispatch or approval) or done in Specks records. Link each requirement to a decision. Domain guides list their immediate children.

Run `npx @lbsa71/specks check` to validate the catalogues or `npx @lbsa71/specks index --fix` to repair entries and add missing guides.

Use [RFC 8174](https://www.rfc-editor.org/info/rfc8174/) for requirement levels. Only uppercase keywords carry their BCP 14 meanings. Use MUST for obligations, SHOULD for recommendations and MAY for options.

Previous question: Error: The command runtime could not be provisioned on two attempts, so I cannot read the required specification skill, README.md, or specs/README.md. Please restore the repository command runtime and retry this worker.

Decision: Retry in the independently launched Windows user shell. A Codex 0.180.0 read-only worker in this launch context successfully read the diagnostic fixture; the nested desktop worker reproduced the provisioning error before Specks was involved.

Previous question: Error: Required specification skill is unreadable: `C:\Users\lbsa7\AppData\Local\npm-cache\_npx\2d20708d32c1a765\node_modules\@lbsa71\specks\dist\plugins\specification\specks\skills\specification\SKILL.md`. Two read-only attempts returned `Access is denied`; please grant read access and retry.

Decision: Retry from the independently launched Windows shell using a temporary npm cache. The specification skill there is byte-identical to the pinned 0.11.0 package; the worker reported access denied for the previous default npm cache path.
