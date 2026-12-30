# Simulation code

[Third-birth follow-up](../docs/tredje-barnet.md) uses third_data.py for Swedish age, cohort and household evidence, third_queue.py for delayed or cancelled third births and third_panel.py for the matched comparisons. An optional per-trial callback keeps pending groups out of ordinary draws.

[Pandemic timing controls](../docs/pandemi-syskon.md) use pandemic.py for cohort transfers, pandemic_work.py for SCB windows and pandemic_panel.py for the matched comparisons. The optional spacing weights in sibling_risk.py leave ordinary runs unchanged.

[Sibling pressure checks](../docs/syskon-ekonomi.md) use pressure_data.py for Swedish household inputs, pressure_budget.py for monthly cost changes and pressure_panel.py for the fixed and free first-birth runs. pressure_effects.py compares matched samples. pressure_observed.py handles the external checks.

[Swedish discrepancy audit](../docs/avvikelser.md) uses audit_panel.py to compare national paths, historical individual runs and household benchmarks. Use audit_view.py on the aggregate tables for an offline comparison.

[First births](../docs/forsta-barnet.md) uses entry_panel.py for the cohort comparisons and its --sales option for sale delays and purchase vintages. entry_context.py, entry_finance.py and entry_sales.py retrieve inputs. entry_rules.py sets first-birth risks, entry_effects.py compares matched paths and entry_observed.py audits the outcomes.

[Swedish controls](../docs/syskon-och-dodlighet.md) combine sibling_risk.py and mortality_trend.py in controls_panel.py. register_ledger.py checks published adjustments after scoring.

[Monte Carlo comparison](../docs/slump-och-precision.md) uses chance_path.py for recursive draws, chance_score.py for whole-path ranks and chance_accuracy.py for cumulative error limits. Run chance_panel.py with the local Swedish archive.

[Birth turning points](../docs/vandpunkter.md) use turning_data.py for HFD exposure, turning_signals.py for dated hypotheses and turning_dates.py for timing. Run turning_panel.py with the local Swedish archive.

[Long Swedish paths](../docs/sverige69.md) use historical_bridge.py for the SCB join, cohort_path.py for annual projections and dated_changes.py for sensitivity tests. Run historic_panel.py to reproduce the scores.

[Waiting feedback](../docs/vantans-foljder.md) uses waiting_response.py during active attempts. Run waiting_panel.py followed by waiting_report.py. The optional [coordinate experiment](../docs/arv-och-avstand.md) in inheritance.py is independent of Swedish forecasts.

[Persistent fertility profiles and partner changes](../docs/partnerbyte.md) use fecundability.py and partner_controls.py. Run fecundity_panel.py, fecundity_openings.py and fecundity_report.py in that order. Profiles are disabled by default.

[Decision opportunities](../docs/beslutstid.md) are captured in decision_history.py. The optional trace uses existing draws in flow_events.py. Run decision_panel.py and decision_report.py for the seven paired policies. Defaults remain unchanged.

[Progression after a birth](../docs/nastaforsok.md) uses progression.py for event histories, progression_panel.py for opening scenarios, progression_times.py for the attempt clock and progression_report.py for paired controls. Only the diagnostic panel changes the opening.

[Swedish opening histories](../docs/starthistorik.md) use maternal_hfd.py for the local sampling bank, maternal_opening.py for age-specific parity and family links, maternal_panel.py for the diagnostic replay and maternal_report.py for comparisons against frozen first-birth controls and HFD exposures.

[Swedish first-birth controls](../docs/forstfodda.md) use first_lock.py for maternal histories and external deliveries, first_panel.py for paired runs and first_report.py for exact cohort sizes and uncertainty. Only the diagnostic runner replaces first deliveries. The standard individual simulator retains free first births.

[Time to next child](../docs/syskonintervall.md) uses `sibling_wait_months` for minimum time to new planned couple attempts after a live birth. Configure `second`, `third` and `fourth_plus` independently in continuous mode. Each defaults to six months. See spacing.py for the clock and cohort tracking, spacing_panel.py for scenarios and spacing_report.py for comparisons.

[Swedish parity calibration](../docs/paritet.md) adds four optional `parity_hazards` multipliers to planned attempts. Use parity_inputs.py for the Eurostat extract, parity_panel.py for the training, replay and restart runs, and parity_report.py for the checks. The calibrated values are experimental and never enabled by default.

[Age mechanisms](../docs/aldersprov.md) use the optional continuous-clock `age_model` settings in age_model.py. age_panel.py runs the matched scenarios and age_report.py computes the paired comparisons. [Schedule shifts](../docs/tidsforskjutning.md) are a separate calculation in tempo.py.

[Replication](../docs/kvarstaende-effekt.md) uses convergence.py with `--replication` for the larger matched panel and persistence.py for count decomposition and first motherhood. [Swedish counts and cohort recovery](../docs/alder-och-aterhamtning.md) use swedish_counts.py and catch_up.py. These data checks leave simulation parameters unchanged.

[Founder sensitivity](../docs/konvergens.md) uses convergence.py to run seven openings per seed and convergence_report.py to score the paired results independently. The six optional `opening_variant` settings in sweden.py change initialization only.

[Warmup](../docs/uppvarmning.md) uses warmup.py for the founder exit criterion. flow.py separates study and warmup results. Both archives retain initial identities.

[Opening family links](../docs/startfamiljer.md) use ancestry.py and parents.csv. ancestry_check.py reruns the frozen 2012 protocol with inferred adult parent links.

[Historical calibration](../docs/historisk-kalibrering.md) uses history_inputs.py for SCB extracts, migration.py for gross flows and history.py for the paired household runs. backtest.py and exposure.py provide separate aggregate benchmarks.

[Swedish opening population](../docs/sverigestart.md) uses swedish_tables.py to prepare SCB data, sweden.py to build households and sweden_check.py to compare decisions in flow_events.py. Run with examples/sverige.json.

[Naming](../docs/namn.md) uses naming.py and the local SCB tables. [Population and clock comparisons](../docs/tillvaxt-tidssteg.md) are isolated in diagnostics.py.

[SQLite runs](../docs/livslopp.md) stream through storage.py. Use livslopp.py to read one archive in the shared viewer. Projection and fictional names live in explore.py.

[Local life viewer](../docs/familjeliv.md) uses explore.py for snapshots and viewer.html for navigation. The optional family settings live in flow_people.py.

For the [synthetic individual flow](../docs/flodesmodell.md), start with World.tick in flow_events.py. The graph lives in flow_graph.py, resident and household state in flow_people.py, and reporting in flow.py.

`inputs.py` defines scenario assumptions. `fertility.py` calculates expected reproductive transitions, `population.py` tracks population stocks and flows, and `simulation.py` combines them in annual steps. Run `python -m nativity --help` from the repository root for the CSV interface.
