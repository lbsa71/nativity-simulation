# Synthetic dating-app selection null test

## Scenario

Start with 2,048 equally weighted synthetic single people divided equally among four combinations of pre-app childbearing desire and practical support. Childbearing desire is binary and measured twice. At follow-up, it can change even in the null case. App initiation, formation of a couple and remaining together at follow-up are separate events. App initiation is not a measure of how any particular couple met.

The fixture uses the following illustrative probabilities. They serve as a test of the method and carry no empirical interpretation.

| Pre-app desire | Probability of using the app | Follow-up desire with low support | Follow-up desire with high support |
| --- | ---: | ---: | ---: |
| No | 1/4 | 1/8 | 3/8 |
| Yes | 3/4 | 5/8 | 7/8 |

| App use | Pre-app support | Probability of forming a couple | Probability of remaining together given a couple formed |
| --- | --- | ---: | ---: |
| No | Low | 1/4 | 1/2 |
| No | High | 1/2 | 3/4 |
| Yes | Low | 1/2 | 1/2 |
| Yes | High | 3/4 | 1/2 |

In the null fixture, both exposure groups share the follow-up desire probabilities conditional on pre-app desire and support. Couple events and follow-up desire are independently allocated given the fixture's relevant inputs. For the positive control, increase the probability of follow-up desire by `1/16` for app users in every baseline stratum and keep the selection rules fixed.

The uppercase keyword follows [RFC 8174](https://www.rfc-editor.org/info/rfc8174/).

### Functional Requirements

- **FR-001**: The synthetic fixture MUST use the declared baseline, exposure, relationship and outcome probabilities and keep people who never form a couple and people who separate in the starting cohort.
- **FR-002**: The analysis MUST report app-user and non-user denominators and the user-minus-non-user desire gap in the starting cohort, among everyone who formed a couple and among those still together, both raw and standardized to the starting cohort's pre-app desire distribution and joint pre-app desire and support distribution.
- **FR-003**: The runnable test MUST report whether the fully standardized gaps equal zero in the null fixture, signal a nonzero process exit when the null check fails, and be verifiable against the separate positive control.

## Acceptance examples

- The starting cohort contains 1,024 users and 1,024 non-users. Of those, 640 users and 384 non-users form couples, and 320 users and 256 non-users remain together. Follow-up desire can differ from pre-app desire in both exposure groups.
- Fixture verification MUST check counts after exposure and conditional relationship probabilities at each pre-app desire and support combination. Both follow-up desire outcomes MUST have the declared weights in each combination of baseline, exposure and relationship outcome. Check the positive-control shift within those same strata, with each stratum's population held fixed.
- In the starting cohort the raw desire gap is `1/4` and adjustment for pre-app desire alone recovers zero. In the formed-couple sample the pre-app-desire-adjusted gap is `−1/60`. Among those still together it is `−3/80`. Joint standardization recovers exact zero in all three groups.
- If an injected shift affects only app users with pre-app desire and high support, the fully standardized effect of a `1/16` shift is `1/64` in every population. The comparison target remains the full starting cohort even when relationship selection changes the distribution of these variables.
- In the positive control the same joint standardization returns `1/16` in all three groups. This checks that the method can detect a nonzero effect.
- `python -m nativity.dating_null` writes a JSON report to stdout, with both group denominators and the three gaps in percentage points for each population. The standard command uses only the synthetic null fixture and exits zero when it recovers the null.
- Dispatch regression checks MUST execute the module as `__main__` and verify the full JSON report, including each denominator and percentage-point gap, along with the process exit code. Check both a recovered null and an injected nonzero gap. Verify that the command actually calls the package-level dependency carrying the injected case. A nonzero joint gap in any one population must be sufficient to fail the command.

[Research inventory and proposed negative control](../../docs/forskningssparbarhet.md#urval-och-negativ-kontroll) describe a separate future empirical question. The fixture depends on observing the pre-app variables and follow-up desire throughout the initial cohort.
