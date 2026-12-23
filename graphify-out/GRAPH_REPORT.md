# Graph Report - Social_Contact_Multiplex  (2026-12-22)

## Corpus Check
- 58 files · ~521,574 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 131 file(s) not represented in the graph (top: .gml 89, .pkl 14, .csv 9)

## Summary
- 784 nodes · 1855 edges · 32 communities (26 shown, 6 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 79 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `db2691bc`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- main.js
- os
- numpy
- MultiplexScene
- plot_correlation_cost.py
- restart
- LineChart
- SeedPolicyRun
- serena
- inspector.js
- CLAUDE.md
- SeedMetricChart
- scene.js
- Project Config
- sbm_graph
- adaptive_seed_selection.py
- core.py
- seeding.py
- README.md
- server.py
- Workspace
- networkx
- _static_payload
- stepOnce
- plot_joint_cost_elements
- Session
- plot_identifiability.py
- milp.py
- hf_space/README.md
- cost_curve_store.py
- drive_seed_selection.py
- pickle

## God Nodes (most connected - your core abstractions)
1. `MultiplexScene` - 28 edges
2. `SeedPolicyRun` - 25 edges
3. `MultiplexView` - 20 edges
4. `Simulate_SIR()` - 16 edges
5. `LineChart` - 15 edges
6. `hill2()` - 14 edges
7. `restart()` - 14 edges
8. `_check()` - 14 edges
9. `rule_based()` - 13 edges
10. `initialize()` - 12 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `laplacian_smooth_beta()`  [EXTRACTED]
  app/networks.py → network_setup.py
- `_run_pair()` --calls--> `load_shared_network()`  [EXTRACTED]
  tests/test_engine_equivalence.py → network_setup.py
- `_setup()` --calls--> `load_shared_network()`  [EXTRACTED]
  tests/test_seed_policies.py → network_setup.py
- `reset()` --uses--> `ScenarioConfig`  [INFERRED]
  app/server.py → app/core.py
- `Session` --uses--> `MultiplexSIRS`  [INFERRED]
  app/core.py → app/engine.py

## Import Cycles
- None detected.

## Communities (32 total, 6 thin omitted)

### Community 0 - "main.js"
Cohesion: 0.08
Nodes (29): ALGO_HINTS, app, BASELINE_SERIES, baselineChart, chart, compact(), COST_HINTS, COST_SERIES (+21 more)

### Community 3 - "os"
Cohesion: 0.05
Nodes (22): read_contact(), read_social(), plot_new_infections(), read_contact(), read_social(), simulate_temporal_multiplex(), sirs_step_temporal(), degree_preserving_rewire() (+14 more)

### Community 4 - "numpy"
Cohesion: 0.06
Nodes (46): degree_correlation_over_time(), plot_degree_correlation(), plot_correlation_bars(), _draw_network(), analyze_file(), compute_adherence_bar_estimate(), estimate_a_then_f(), plot_adherence_bar_combined() (+38 more)

### Community 5 - "MultiplexScene"
Cohesion: 0.09
Nodes (4): positionNodeCard(), ease(), MultiplexScene, MultiplexView

### Community 6 - "plot_correlation_cost.py"
Cohesion: 0.21
Nodes (7): _add_inset(), _measured_correlation(), _per_step_cost_window(), _plot_band(), plot_correlation_cost(), run_experiment(), _social_for_condition()

### Community 7 - "restart"
Cohesion: 0.27
Nodes (17): activeSlot(), addSlot(), call(), clearSelection(), fillForm(), handleClick(), httpCall(), refreshPanel() (+9 more)

### Community 8 - "LineChart"
Cohesion: 0.24
Nodes (6): el(), LineChart, niceStep(), buildTiles(), seriesFor(), syncSeries()

### Community 9 - "SeedPolicyRun"
Cohesion: 0.05
Nodes (28): MultiplexSIRS, CostModel, edge_key(), SeedPolicyRun, _check(), _run_pair(), test_fj_q_r(), test_fj_q_true() (+20 more)

### Community 10 - "serena"
Cohesion: 0.50
Nodes (3): C:/Users/cates/AppData/Roaming/uv/tools/serena-agent/Scripts/python.exe, serena, start-mcp-server

### Community 11 - "inspector.js"
Cohesion: 0.26
Nodes (11): esc(), fmtPct(), mean(), metricCell(), NetworkIndex, quarantineText(), renderGroupCard(), renderNodeCard() (+3 more)

### Community 13 - "SeedMetricChart"
Cohesion: 0.35
Nodes (5): barPath(), binCounts(), el(), METRICS, SeedMetricChart

### Community 14 - "scene.js"
Cohesion: 0.27
Nodes (8): COLORS, hexToRgb(), SLOT_COLORS, SLOT_NAMES, STATE_COLORS, STATE_NAMES, ARRANGEMENTS, LAYERS

### Community 17 - "adaptive_seed_selection.py"
Cohesion: 0.07
Nodes (37): _absorbed(), baseline_infections(), _bin_scores(), build_tagged_network(), centrality_bin_scores(), compute_beta_clustering(), compute_node_beta(), _cost_weights() (+29 more)

### Community 18 - "core.py"
Cohesion: 0.19
Nodes (5): _error(), handle(), _json_default(), options(), ScenarioConfig

### Community 19 - "seeding.py"
Cohesion: 0.06
Nodes (8): BaselineRuns, CoreOverBetweenness, DegreeBased, HillClimb, Milp, RandomSeeds, _RngStream, _Strategy

### Community 20 - "README.md"
Cohesion: 0.06
Nodes (47): khop_social(), init(), create_social_graph(), create_w_k_hop_correlation(), jaccard_similarity(), parse_matrices(), simplify_matrices(), write_matrices_to_file() (+39 more)

### Community 21 - "server.py"
Cohesion: 0.16
Nodes (6): index(), options(), remove(), reset(), _session(), step()

### Community 24 - "networkx"
Cohesion: 0.11
Nodes (17): _cluster_layout(), _bin_info(), build(), correlated_social(), er_graph(), _hs_bin_raw(), hs_info(), _hs_social_raw() (+9 more)

### Community 25 - "_static_payload"
Cohesion: 0.17
Nodes (8): _communities(), _fit_disc(), _grid_layout(), _normalized_layout(), _seed_metrics(), _static_payload(), describe(), betweenness()

### Community 26 - "stepOnce"
Cohesion: 0.39
Nodes (7): collecting(), playLoop(), refreshPhaseBanner(), setPlaying(), sleep(), stepButton(), stepOnce()

### Community 27 - "plot_joint_cost_elements"
Cohesion: 0.33
Nodes (3): _normalize_entry(), plot_joint_cost_comparison(), plot_joint_cost_elements()

### Community 29 - "plot_identifiability.py"
Cohesion: 0.15
Nodes (18): _aggregate(), _check_homogeneous(), delta_model(), _finish(), _groups(), _half(), _n_i_lookup(), _node_count() (+10 more)

### Community 30 - "milp.py"
Cohesion: 0.12
Nodes (16): contact_network_path(), main(), run_adaptive(), run_milp(), baseline_infections(), compute_node_beta(), given_at_time(), global_cost_function() (+8 more)

### Community 32 - "cost_curve_store.py"
Cohesion: 0.17
Nodes (9): _cascade_label(), _condition_label(), _lighten(), _lookup(), plot_correlation_ablation(), plot_robustness_heatmaps(), cost_grid(), resolve_methods() (+1 more)

### Community 33 - "drive_seed_selection.py"
Cohesion: 0.13
Nodes (11): _comparison_curves(), Dataset, _draw_comparison(), _initialize_modules(), _measured_correlation(), _module_for(), _push(), run_correlation_experiment() (+3 more)

### Community 36 - "pickle"
Cohesion: 0.16
Nodes (8): clear_experiment_label(), clear_labels(), _expand_to_ticks(), load_all(), push_curve(), push_experiment_curve(), push_experiment_meta(), pickle_load()

## Knowledge Gaps
- **3 isolated node(s):** `C:/Users/cates/AppData/Roaming/uv/tools/serena-agent/Scripts/python.exe`, `start-mcp-server`, `Social_Contact_Multiplex`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 244 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SeedPolicyRun` connect `SeedPolicyRun` to `core.py`, `seeding.py`, `Session`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **What connects `C:/Users/cates/AppData/Roaming/uv/tools/serena-agent/Scripts/python.exe`, `start-mcp-server`, `Social_Contact_Multiplex` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `main.js` be split into smaller, more focused modules?**
  _Cohesion score 0.08064516129032258 - nodes in this community are weakly interconnected._
- **Why does `Workspace` connect `Workspace` to `core.py`, `server.py`?**
  _High betweenness centrality (0.014) - this node is a cross-community bridge._
- **Should `os` be split into smaller, more focused modules?**
  _Cohesion score 0.05012531328320802 - nodes in this community are weakly interconnected._
- **Should `numpy` be split into smaller, more focused modules?**
  _Cohesion score 0.058544303797468354 - nodes in this community are weakly interconnected._
- **Should `MultiplexScene` be split into smaller, more focused modules?**
  _Cohesion score 0.08973172987974098 - nodes in this community are weakly interconnected._