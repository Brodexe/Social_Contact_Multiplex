# Graph Report - Social_Contact_Multiplex  (2026-12-16)

## Corpus Check
- 58 files · ~521,050 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 131 file(s) not represented in the graph (top: .gml 89, .pkl 14, .csv 9)

## Summary
- 780 nodes · 1846 edges · 44 communities (36 shown, 8 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 79 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `cb648caa`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- main.js
- os
- SIR.py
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
- core.py
- _Strategy
- README.md
- server.py
- visualize_adaptive.py
- Workspace
- networks.py
- _static_payload
- stepOnce
- engine.py
- Session
- plot_identifiability.py
- milp.py
- hf_space/README.md
- cost_curve_store.py
- drive_seed_selection.py
- networkx
- seeding.py
- pickle
- Correlate3.py
- test_seed_policies.py
- network_setup.py
- plot_joint_cost_elements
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
10. `initialize()` - 12 edges

## Surprising Connections (you probably didn't know these)
- `build()` --calls--> `laplacian_smooth_beta()`  [EXTRACTED]
  app/networks.py → network_setup.py
- `_reference()` --calls--> `edge_key()`  [EXTRACTED]
  tests/test_seed_policies.py → app/seeding.py
- `_check_case()` --calls--> `SeedPolicyRun`  [EXTRACTED]
  tests/test_seed_policies.py → app/seeding.py
- `test_hill_climb_accepts_non_worsening_swap()` --calls--> `SeedPolicyRun`  [EXTRACTED]
  tests/test_seed_policies.py → app/seeding.py
- `test_milp_seed_term_shrinks_seed_set()` --calls--> `SeedPolicyRun`  [EXTRACTED]
  tests/test_seed_policies.py → app/seeding.py

## Import Cycles
- None detected.

## Communities (44 total, 8 thin omitted)

### Community 0 - "main.js"
Cohesion: 0.08
Nodes (29): ALGO_HINTS, app, BASELINE_SERIES, baselineChart, chart, compact(), COST_HINTS, COST_SERIES (+21 more)

### Community 1 - "os"
Cohesion: 0.23
Nodes (3): build(), main(), _parse_experiment_args()

### Community 2 - "SIR.py"
Cohesion: 0.16
Nodes (12): break_quarantine(), competing_spread_step(), fixed_initial_state(), fj_belief_update(), misinfo_seed_set(), quarantine_edge_removal(), restore_edges(), set_info_label() (+4 more)

### Community 3 - "pandas"
Cohesion: 0.10
Nodes (9): degree_correlation_over_time(), plot_degree_correlation(), read_contact(), read_social(), plot_new_infections(), read_contact(), read_social(), simulate_temporal_multiplex() (+1 more)

### Community 4 - "matplotlib_pyplot"
Cohesion: 0.19
Nodes (18): compare_infections_adherence(), const_quarantines(), fj_quarantine(), informed_vs_noninformed(), jaccard_similarity(), misinformation_dynamics(), normal_dist_quarantines(), permanent_quarantine() (+10 more)

### Community 5 - "MultiplexScene"
Cohesion: 0.09
Nodes (4): positionNodeCard(), ease(), MultiplexScene, MultiplexView

### Community 6 - "numpy"
Cohesion: 0.13
Nodes (16): plot_five_conditions(), _draw_network(), _plot_band(), plot_correlation_cost(), analyze_file(), compute_adherence_bar_estimate(), estimate_a_then_f(), plot_adherence_bar_combined() (+8 more)

### Community 7 - "restart"
Cohesion: 0.27
Nodes (17): activeSlot(), addSlot(), call(), clearSelection(), fillForm(), handleClick(), httpCall(), refreshPanel() (+9 more)

### Community 8 - "LineChart"
Cohesion: 0.24
Nodes (6): el(), LineChart, niceStep(), buildTiles(), seriesFor(), syncSeries()

### Community 9 - "SeedPolicyRun"
Cohesion: 0.06
Nodes (17): MultiplexSIRS, BaselineRuns, _RngStream, SeedPolicyRun, _check(), _run_pair(), test_fj_q_r(), test_fj_q_true() (+9 more)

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
Cohesion: 0.06
Nodes (40): _absorbed(), baseline_infections(), _bin_scores(), build_tagged_network(), centrality_bin_scores(), compute_beta_clustering(), compute_node_beta(), _cost_weights() (+32 more)

### Community 18 - "core.py"
Cohesion: 0.21
Nodes (5): _error(), handle(), _json_default(), options(), ScenarioConfig

### Community 19 - "_Strategy"
Cohesion: 0.10
Nodes (6): CoreOverBetweenness, DegreeBased, HillClimb, Milp, RandomSeeds, _Strategy

### Community 20 - "README.md"
Cohesion: 0.11
Nodes (25): init(), parse_matrices(), simplify_matrices(), write_matrices_to_file(), find_seed_set(), initialize_social_IM(), drive_optimizer(), given_at_time() (+17 more)

### Community 21 - "server.py"
Cohesion: 0.16
Nodes (6): index(), options(), remove(), reset(), _session(), step()

### Community 22 - "visualize_adaptive.py"
Cohesion: 0.21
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

### Community 27 - "engine.py"
Cohesion: 0.27
Nodes (7): greedy_for_ic(), greedy_for_ic_target(), greedy_for_lt(), IC(), IC_prob_matrix(), LT(), lt_prob_matrix()

### Community 29 - "plot_identifiability.py"
Cohesion: 0.15
Nodes (18): _aggregate(), _check_homogeneous(), delta_model(), _finish(), _groups(), _half(), _n_i_lookup(), _node_count() (+10 more)

### Community 30 - "milp.py"
Cohesion: 0.17
Nodes (11): contact_network_path(), main(), run_adaptive(), run_milp(), baseline_infections(), compute_node_beta(), given_at_time(), global_cost_function() (+3 more)

### Community 32 - "cost_curve_store.py"
Cohesion: 0.17
Nodes (9): _cascade_label(), _condition_label(), _lighten(), _lookup(), plot_correlation_ablation(), plot_robustness_heatmaps(), cost_grid(), resolve_methods() (+1 more)

### Community 33 - "drive_seed_selection.py"
Cohesion: 0.15
Nodes (11): _comparison_curves(), Dataset, _initialize_modules(), _measured_correlation(), _module_for(), _push(), run_correlation_experiment(), _run_cost_curves() (+3 more)

### Community 34 - "networkx"
Cohesion: 0.21
Nodes (8): khop_social(), make_correlated_social(), partial_rank_mapping(), create_correlated_digraph(), create_social_graph(), create_w_k_hop_correlation(), jaccard_similarity(), parse()

### Community 35 - "seeding.py"
Cohesion: 0.16
Nodes (4): CostModel, edge_key(), _FixedBaselines, test_cost_matches_research()

### Community 36 - "pickle"
Cohesion: 0.16
Nodes (8): clear_experiment_label(), clear_labels(), _expand_to_ticks(), load_all(), push_curve(), push_experiment_curve(), push_experiment_meta(), pickle_load()

### Community 37 - "Correlate3.py"
Cohesion: 0.18
Nodes (7): degree_preserving_rewire(), make_contact_layer_conditions(), read_contact_time_zero(), read_social(), simulate_all_conditions(), simulate_one_condition(), sirs_step()

### Community 38 - "test_seed_policies.py"
Cohesion: 0.29
Nodes (9): _check_case(), _reference(), _setup(), test_degree_lt(), test_degree_no_spread(), test_hill_climb_accepts_non_worsening_swap(), test_milp_seed_term_shrinks_seed_set(), test_random_ic_per_tick() (+1 more)

### Community 39 - "network_setup.py"
Cohesion: 0.39
Nodes (5): build_shared_network(), _current_params(), generate_global_betas(), laplacian_smooth_beta(), load_shared_network()

### Community 40 - "plot_joint_cost_elements"
Cohesion: 0.33
Nodes (3): _normalize_entry(), plot_joint_cost_comparison(), plot_joint_cost_elements()

## Knowledge Gaps
- **3 isolated node(s):** `C:/Users/cates/AppData/Roaming/uv/tools/serena-agent/Scripts/python.exe`, `start-mcp-server`, `Social_Contact_Multiplex`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 242 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **8 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SeedPolicyRun` connect `SeedPolicyRun` to `core.py`, `seeding.py`, `Session`, `test_seed_policies.py`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **What connects `C:/Users/cates/AppData/Roaming/uv/tools/serena-agent/Scripts/python.exe`, `start-mcp-server`, `Social_Contact_Multiplex` to the rest of the system?**
  _3 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `main.js` be split into smaller, more focused modules?**
  _Cohesion score 0.08064516129032258 - nodes in this community are weakly interconnected._
- **Why does `BaselineRuns` connect `SeedPolicyRun` to `seeding.py`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Should `pandas` be split into smaller, more focused modules?**
  _Cohesion score 0.09686609686609686 - nodes in this community are weakly interconnected._
- **Why does `Workspace` connect `Workspace` to `core.py`, `server.py`?**
  _High betweenness centrality (0.014) - this node is a cross-community bridge._
- **Should `MultiplexScene` be split into smaller, more focused modules?**
  _Cohesion score 0.08973172987974098 - nodes in this community are weakly interconnected._