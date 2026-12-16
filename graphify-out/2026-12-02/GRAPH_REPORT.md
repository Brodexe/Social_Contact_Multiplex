# Graph Report - Social_Contact_Multiplex  (2026-11-26)

## Corpus Check
- 57 files · ~518,909 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 131 file(s) not represented in the graph (top: .gml 89, .pkl 14, .csv 9)

## Summary
- 763 nodes · 1797 edges · 33 communities (27 shown, 6 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 77 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d69d0391`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- main.js
- milp.py
- README.md
- pandas
- matplotlib_pyplot
- MultiplexScene
- numpy
- restart
- LineChart
- SeedPolicyRun
- serena
- inspector.js
- CLAUDE.md
- SeedMetricChart
- scene.js
- Project Config
- extract_mfa.py
- adaptive_seed_selection.py
- browser_api.py
- _Strategy
- os
- server.py
- visualize_adaptive.py
- Workspace
- networkx
- core.py
- stepOnce
- Session
- plot_identifiability.py
- hf_space/README.md
- BaselineRuns
- drive_seed_selection.py
- Correlate3.py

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
10. `_static_payload()` - 12 edges

## Surprising Connections (you probably didn't know these)
- `khop_social()` --calls--> `create_social_graph()`  [EXTRACTED]
  app/networks.py → correlated_graphs.py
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

## Communities (33 total, 6 thin omitted)

### Community 0 - "main.js"
Cohesion: 0.08
Nodes (29): ALGO_HINTS, app, BASELINE_SERIES, baselineChart, chart, compact(), COST_HINTS, COST_SERIES (+21 more)

### Community 1 - "milp.py"
Cohesion: 0.10
Nodes (14): build(), main(), _parse_experiment_args(), contact_network_path(), main(), run_adaptive(), run_milp(), baseline_infections() (+6 more)

### Community 2 - "README.md"
Cohesion: 0.06
Nodes (45): init(), create_social_graph(), create_w_k_hop_correlation(), jaccard_similarity(), parse_matrices(), simplify_matrices(), write_matrices_to_file(), find_seed_set() (+37 more)

### Community 3 - "pandas"
Cohesion: 0.13
Nodes (7): degree_correlation_over_time(), read_contact(), read_social(), read_contact(), read_social(), simulate_temporal_multiplex(), sirs_step_temporal()

### Community 4 - "matplotlib_pyplot"
Cohesion: 0.17
Nodes (19): plot_optimizer_results(), compare_infections_adherence(), const_quarantines(), fj_quarantine(), informed_vs_noninformed(), jaccard_similarity(), misinformation_dynamics(), normal_dist_quarantines() (+11 more)

### Community 5 - "MultiplexScene"
Cohesion: 0.09
Nodes (4): positionNodeCard(), ease(), MultiplexScene, MultiplexView

### Community 6 - "numpy"
Cohesion: 0.18
Nodes (12): _draw_network(), analyze_file(), compute_adherence_bar_estimate(), estimate_a_then_f(), plot_adherence_bar_combined(), truncate_at_new_infection_cutoff(), two_stage_estimate(), mse_loss() (+4 more)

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

### Community 16 - "extract_mfa.py"
Cohesion: 0.25
Nodes (5): parse_sample_data(), align_true_to_est(), mean_std(), plot_k_est(), plot_sensitivity_results()

### Community 17 - "adaptive_seed_selection.py"
Cohesion: 0.08
Nodes (34): _absorbed(), baseline_infections(), _bin_scores(), build_tagged_network(), centrality_bin_scores(), compute_beta_clustering(), compute_node_beta(), _cost_weights() (+26 more)

### Community 18 - "browser_api.py"
Cohesion: 0.29
Nodes (3): _error(), handle(), _json_default()

### Community 19 - "_Strategy"
Cohesion: 0.10
Nodes (6): CoreOverBetweenness, DegreeBased, HillClimb, Milp, RandomSeeds, _Strategy

### Community 20 - "os"
Cohesion: 0.25
Nodes (4): plot_degree_correlation(), plot_new_infections(), plot_correlation_bars(), truncate_files()

### Community 21 - "server.py"
Cohesion: 0.15
Nodes (6): index(), options(), remove(), reset(), _session(), step()

### Community 22 - "visualize_adaptive.py"
Cohesion: 0.21
Nodes (7): load_data(), _node_metrics_and_selection(), _plot_selected_seed_counts(), plot_selected_seed_counts_by_metric_bin(), plot_selected_seed_counts_for_real_world_bins(), plot_selected_seed_metric_heatmaps(), selection_frequency()

### Community 24 - "networkx"
Cohesion: 0.08
Nodes (24): _bin_info(), build(), correlated_social(), er_graph(), _hs_bin_raw(), hs_info(), _hs_social_raw(), khop_social() (+16 more)

### Community 25 - "core.py"
Cohesion: 0.13
Nodes (11): _cluster_layout(), _communities(), _fit_disc(), _grid_layout(), _normalized_layout(), options(), ScenarioConfig, _seed_metrics() (+3 more)

### Community 26 - "stepOnce"
Cohesion: 0.39
Nodes (7): collecting(), playLoop(), refreshPhaseBanner(), setPlaying(), sleep(), stepButton(), stepOnce()

### Community 29 - "plot_identifiability.py"
Cohesion: 0.15
Nodes (18): _aggregate(), _check_homogeneous(), delta_model(), _finish(), _groups(), _half(), _n_i_lookup(), _node_count() (+10 more)

### Community 33 - "drive_seed_selection.py"
Cohesion: 0.05
Nodes (32): _cascade_label(), clear_experiment_label(), clear_labels(), _condition_label(), _expand_to_ticks(), _lighten(), load_all(), _lookup() (+24 more)

### Community 37 - "Correlate3.py"
Cohesion: 0.13
Nodes (10): degree_preserving_rewire(), make_contact_layer_conditions(), make_correlated_social(), partial_rank_mapping(), plot_five_conditions(), read_contact_time_zero(), read_social(), simulate_all_conditions() (+2 more)

## Knowledge Gaps
- **3 isolated node(s):** `C:/Users/cates/AppData/Roaming/uv/tools/serena-agent/Scripts/python.exe`, `start-mcp-server`, `Social_Contact_Multiplex`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 236 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SeedPolicyRun` connect `SeedPolicyRun` to `BaselineRuns`, `core.py`, `README.md`, `Session`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **What connects `C:/Users/cates/AppData/Roaming/uv/tools/serena-agent/Scripts/python.exe`, `start-mcp-server`, `Social_Contact_Multiplex` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `main.js` be split into smaller, more focused modules?**
  _Cohesion score 0.08064516129032258 - nodes in this community are weakly interconnected._
- **Why does `BaselineRuns` connect `BaselineRuns` to `README.md`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Should `milp.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09848484848484848 - nodes in this community are weakly interconnected._
- **Why does `Workspace` connect `Workspace` to `core.py`, `server.py`?**
  _High betweenness centrality (0.014) - this node is a cross-community bridge._
- **Should `README.md` be split into smaller, more focused modules?**
  _Cohesion score 0.05844155844155844 - nodes in this community are weakly interconnected._