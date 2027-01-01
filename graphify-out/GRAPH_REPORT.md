# Graph Report - Social_Contact_Multiplex  (2027-01-01)

## Corpus Check
- 58 files · ~550,632 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 131 file(s) not represented in the graph (top: .gml 89, .pkl 14, .csv 9)

## Summary
- 786 nodes · 1857 edges · 46 communities (37 shown, 9 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 79 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c17837da`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- main.js
- pandas
- BaselineRuns
- Correlate3.py
- matplotlib_pyplot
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
- README.md
- adaptive_seed_selection.py
- core.py
- _Strategy
- SIR.py
- server.py
- visualize_adaptive.py
- Workspace
- networks.py
- _static_payload
- stepOnce
- push_curve
- Session
- plot_identifiability.py
- milp.py
- hf_space/README.md
- cost_curve_store.py
- drive_seed_selection.py
- mean_field_approx.py
- networkx
- pickle
- os
- numpy
- seeding.py
- extract_mfa.py
- network_setup.py
- analyze_yjmob_quarantine.py
- drive_degree_correlation.py
- _normalized_layout
- _draw_comparison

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
10. `MultiplexSIRS` - 12 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `laplacian_smooth_beta()`  [EXTRACTED]
  app/networks.py → network_setup.py
- `_run_pair()` --calls--> `load_shared_network()`  [EXTRACTED]
  tests/test_engine_equivalence.py → network_setup.py
- `_setup()` --calls--> `load_shared_network()`  [EXTRACTED]
  tests/test_seed_policies.py → network_setup.py
- `Session` --uses--> `MultiplexSIRS`  [INFERRED]
  app/core.py → app/engine.py
- `Session` --uses--> `SeedPolicyRun`  [INFERRED]
  app/core.py → app/seeding.py

## Import Cycles
- None detected.

## Communities (46 total, 9 thin omitted)

### Community 0 - "main.js"
Cohesion: 0.08
Nodes (29): ALGO_HINTS, app, BASELINE_SERIES, baselineChart, chart, compact(), COST_HINTS, COST_SERIES (+21 more)

### Community 1 - "pandas"
Cohesion: 0.11
Nodes (9): degree_correlation_over_time(), plot_degree_correlation(), read_contact(), read_social(), plot_new_infections(), read_contact(), read_social(), simulate_temporal_multiplex() (+1 more)

### Community 3 - "Correlate3.py"
Cohesion: 0.13
Nodes (10): degree_preserving_rewire(), make_contact_layer_conditions(), make_correlated_social(), partial_rank_mapping(), plot_five_conditions(), read_contact_time_zero(), read_social(), simulate_all_conditions() (+2 more)

### Community 4 - "matplotlib_pyplot"
Cohesion: 0.16
Nodes (19): plot_optimizer_results(), compare_infections_adherence(), const_quarantines(), fj_belief_distribution(), fj_quarantine(), informed_vs_noninformed(), jaccard_similarity(), misinformation_dynamics() (+11 more)

### Community 5 - "MultiplexScene"
Cohesion: 0.09
Nodes (5): positionNodeCard(), hexToRgb(), ease(), MultiplexScene, MultiplexView

### Community 6 - "plot_correlation_cost.py"
Cohesion: 0.15
Nodes (9): _add_inset(), _cost_terms(), _measured_correlation(), _per_step_cost_window(), _plot_band(), plot_correlation_cost(), run_experiment(), run_sirs() (+1 more)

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
Cohesion: 0.29
Nodes (7): COLORS, SLOT_COLORS, SLOT_NAMES, STATE_COLORS, STATE_NAMES, ARRANGEMENTS, LAYERS

### Community 16 - "README.md"
Cohesion: 0.15
Nodes (12): init(), parse_matrices(), simplify_matrices(), write_matrices_to_file(), find_seed_set(), initialize_social_IM(), save_daily_infected_recovered(), adherence_mode() (+4 more)

### Community 17 - "adaptive_seed_selection.py"
Cohesion: 0.08
Nodes (35): _absorbed(), baseline_infections(), _bin_scores(), build_tagged_network(), centrality_bin_scores(), compute_beta_clustering(), compute_node_beta(), _cost_weights() (+27 more)

### Community 18 - "core.py"
Cohesion: 0.21
Nodes (5): _error(), handle(), _json_default(), options(), ScenarioConfig

### Community 19 - "_Strategy"
Cohesion: 0.10
Nodes (6): CoreOverBetweenness, DegreeBased, HillClimb, Milp, RandomSeeds, _Strategy

### Community 20 - "SIR.py"
Cohesion: 0.17
Nodes (11): break_quarantine(), competing_spread_step(), fj_belief_update(), misinfo_seed_set(), quarantine_edge_removal(), restore_edges(), set_info_label(), Simulate_SIR() (+3 more)

### Community 21 - "server.py"
Cohesion: 0.16
Nodes (6): index(), options(), remove(), reset(), _session(), step()

### Community 22 - "visualize_adaptive.py"
Cohesion: 0.18
Nodes (7): load_data(), _node_metrics_and_selection(), _plot_selected_seed_counts(), plot_selected_seed_counts_by_metric_bin(), plot_selected_seed_counts_for_real_world_bins(), plot_selected_seed_metric_heatmaps(), selection_frequency()

### Community 24 - "networks.py"
Cohesion: 0.10
Nodes (16): _bin_info(), build(), correlated_social(), describe(), er_graph(), _hs_bin_raw(), hs_info(), _hs_social_raw() (+8 more)

### Community 25 - "_static_payload"
Cohesion: 0.22
Nodes (6): _cluster_layout(), _communities(), _grid_layout(), _seed_metrics(), _static_payload(), betweenness()

### Community 26 - "stepOnce"
Cohesion: 0.39
Nodes (7): collecting(), playLoop(), refreshPhaseBanner(), setPlaying(), sleep(), stepButton(), stepOnce()

### Community 27 - "push_curve"
Cohesion: 0.33
Nodes (3): _expand_to_ticks(), push_curve(), push_experiment_curve()

### Community 29 - "plot_identifiability.py"
Cohesion: 0.15
Nodes (18): _aggregate(), _check_homogeneous(), delta_model(), _finish(), _groups(), _half(), _n_i_lookup(), _node_count() (+10 more)

### Community 30 - "milp.py"
Cohesion: 0.22
Nodes (7): baseline_infections(), compute_node_beta(), given_at_time(), global_cost_function(), initialize(), milp_seed_selection_stepwise(), no_quarantine_baseline_runs()

### Community 32 - "cost_curve_store.py"
Cohesion: 0.12
Nodes (14): _cascade_label(), _condition_label(), _lighten(), load_all(), _lookup(), _normalize_entry(), plot_correlation_ablation(), plot_joint_cost_comparison() (+6 more)

### Community 33 - "drive_seed_selection.py"
Cohesion: 0.14
Nodes (11): clear_experiment_label(), _comparison_curves(), Dataset, _initialize_modules(), _measured_correlation(), _module_for(), _push(), run_correlation_experiment() (+3 more)

### Community 34 - "mean_field_approx.py"
Cohesion: 0.23
Nodes (13): drive_optimizer(), given_at_time(), loss(), loss_k_only(), optimize_k_identifiability(), optimize_segment(), predict_n_i_from_k(), predict_n_r_from_k() (+5 more)

### Community 35 - "networkx"
Cohesion: 0.24
Nodes (7): khop_social(), random_mapping(), create_correlated_digraph(), create_social_graph(), create_w_k_hop_correlation(), jaccard_similarity(), parse()

### Community 36 - "pickle"
Cohesion: 0.31
Nodes (6): clear_labels(), contact_network_path(), main(), run_adaptive(), run_milp(), pickle_load()

### Community 37 - "os"
Cohesion: 0.23
Nodes (3): build(), main(), _parse_experiment_args()

### Community 38 - "numpy"
Cohesion: 0.30
Nodes (10): _draw_network(), analyze_file(), bounded_slope(), compute_adherence_bar_estimate(), estimate_a_then_f(), plot_adherence_bar_combined(), truncate_at_new_infection_cutoff(), two_stage_estimate() (+2 more)

### Community 39 - "seeding.py"
Cohesion: 0.23
Nodes (7): greedy_for_ic(), greedy_for_ic_target(), greedy_for_lt(), IC(), IC_prob_matrix(), LT(), lt_prob_matrix()

### Community 40 - "extract_mfa.py"
Cohesion: 0.25
Nodes (5): parse_sample_data(), align_true_to_est(), mean_std(), plot_k_est(), plot_sensitivity_results()

### Community 41 - "network_setup.py"
Cohesion: 0.39
Nodes (5): build_shared_network(), _current_params(), generate_global_betas(), laplacian_smooth_beta(), load_shared_network()

### Community 42 - "analyze_yjmob_quarantine.py"
Cohesion: 0.29
Nodes (3): mse_loss(), mse_slice(), plot_mfa_estimated_degree()

## Knowledge Gaps
- **3 isolated node(s):** `C:/Users/cates/AppData/Roaming/uv/tools/serena-agent/Scripts/python.exe`, `start-mcp-server`, `Social_Contact_Multiplex`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 246 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SeedPolicyRun` connect `SeedPolicyRun` to `core.py`, `BaselineRuns`, `Session`, `seeding.py`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **What connects `C:/Users/cates/AppData/Roaming/uv/tools/serena-agent/Scripts/python.exe`, `start-mcp-server`, `Social_Contact_Multiplex` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `main.js` be split into smaller, more focused modules?**
  _Cohesion score 0.08064516129032258 - nodes in this community are weakly interconnected._
- **Why does `BaselineRuns` connect `BaselineRuns` to `seeding.py`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Should `pandas` be split into smaller, more focused modules?**
  _Cohesion score 0.10666666666666667 - nodes in this community are weakly interconnected._
- **Why does `Workspace` connect `Workspace` to `core.py`, `server.py`?**
  _High betweenness centrality (0.014) - this node is a cross-community bridge._
- **Should `Correlate3.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13450292397660818 - nodes in this community are weakly interconnected._