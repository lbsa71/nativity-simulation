# Simulation code

For the [synthetic individual flow](../docs/flodesmodell.md), start with World.tick in flow_events.py. The graph lives in flow_graph.py, resident and household state in flow_people.py, and reporting in flow.py.

`inputs.py` defines scenario assumptions. `fertility.py` calculates expected reproductive transitions, `population.py` tracks population stocks and flows, and `simulation.py` combines them in annual steps. Run `python -m nativity --help` from the repository root for the CSV interface.
