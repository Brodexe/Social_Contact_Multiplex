Social Network Influence & Epidemic Simulation:

This project provides a framework for simulating, analyzing, and visualizing social network dynamics, information spread, and epidemic processes under varying conditions of quarantine, adherence, and network structure. It integrates graph generation, influence maximization, SIR/SIRS-based epidemic modeling, Mean Field Approximation (MFA) analyses, and in its newer Capstone work, adaptive and MILP-based quarantine-seed-selection strategies compared on both synthetic and real-world contact-network datasets.

Project Structure:

Core Simulation & Analysis (.py files in main folder)
Implements:
Directed and correlated graph construction.

Social network modeling and seed selection for influence maximization (IC and LT models).

SIR/SIRS epidemic simulations with quarantine and information spread (Independent Cascade, Linear Threshold, and Friedkin-Johnsen opinion dynamics).

MFA-based parameter optimization, including an identifiability analysis.

Tools for processing real-world movement/contact networks (YJMob100k mobility data, an MIT Reality Commons dorm dataset, and a high-school contact dataset).

Adaptive (stochastic hill-climbing) and Mixed-Integer Linear Program (MILP) strategies for choosing which nodes to quarantine over time, compared against degree-based and random baselines under a shared cost model.

Result Generation & Visualization (result_figures/):
Provides scripts to:
Parse simulation outputs into structured formats.

Estimate quarantine adherence and optimize network parameters, on both synthetic data and the YJMob100k dataset.

Visualize infection, information, degree, and adherence dynamics.

Explore sensitivity and identifiability of MFA estimates.

Key Features:
Flexible graph and social network generation with controlled correlation and similarity.

Influence maximization under the Independent Cascade and Linear Threshold models.

Integration of quarantine and information propagation dynamics in epidemic simulations.

Mean Field Approximation framework for parameter inference, post-quarantine analysis, and identifiability testing.

Support for multiple real-world datasets: YJMob100k mobility data, an MIT Reality Commons dorm contact network, and a high-school contact network.

Adaptive and MILP-based quarantine policies compared against heuristic baselines under a shared epidemic-cost model.

Dependencies:
numpy, scipy — Numerical operations and optimization (including scipy.optimize.milp for the MILP seed-selection approach).

networkx — Graph representation and manipulation.

pandas — Tabular processing of survey/contact-network CSV datasets.

matplotlib — Visualization of results and plots.

pickle / shelve — Serialization and caching of simulation outputs.

py4cytoscape — Optional integration with Cytoscape for network visualization.

fastapi, uvicorn — Backend for the interactive app (app/). The app's 3D front end uses three.js r170, vendored under app/static/vendor/ so it runs offline.

Usage:
Simulation: Run core scripts to generate networks, simulate SIR/SIRS dynamics, and compute influence maximization metrics.

Pipelines: Run MFA several times to populate data files for analysis (mfa_drive_compute.py), or run the adaptive/MILP quarantine-selection drivers (adaptive_seed_selection.py, milp.py, dual_optimization_driver.py) to populate their respective pickle stores.

Analysis: Parse outputs using MFA tools (extract_mfa.py) and compute adherence, degree estimates, and loss metrics; or use visualize_adaptive.py / cost_curve_store.py to compare quarantine-selection strategies.

Visualization: Generate publication-quality plots of infection, informed populations, optimizer estimates, sensitivity/identifiability analyses, and quarantine-strategy comparisons.

Interactive app: `python -m app.server` from the repo root, then open http://127.0.0.1:8000. It shows the social and contact layers as two rotatable 3D planes while the dual process runs, with play/pause/step, click or shift-drag selection, per-node and sub-population statistics, and a scenario panel. Up to three multiplexes can run at once, each with its own scenario (tabs A/B/C, each framed in its own color in the scene); play and step advance all of them together. Layers can be laid out by force, by Louvain cluster (communities as separate islands), or on a grid grouped by community, each layer by its own structure or aligned on the contact layer's positions, with animated transitions. The panel builds both layers from parameters (app/networks.py): the contact layer as Erdős–Rényi G(n, p), a stochastic block model (same density, with the number of clusters, the share of block-model edges between clusters, and a triadic-closure share that sets the clustering coefficient separately), any non-empty high-school time bin, or a Reality Commons time bin (rc_weighted_contact_bin{i}.gml, whose edge weights feed the edge-removal cost); the social layer as k-hop similarity (correlated_graphs.create_social_graph with chosen k and density), an edge-level correlation c in [-1, 1] with the contact layer (c = 1 copies its edges, c = -1 takes its complement, c = 0 is independent), the high-school friendship survey, or the Reality Commons relationship survey (rc_social_network.gml; node cards and the scenario panel show its relationship-type weights and why they were chosen, from mit_rc_network_creation.py; with independent cascade, the weights can optionally serve as per-tie cascade probabilities in place of the single p). Node counts must match across layers and the app reports an error otherwise; the exception is a real contact bin paired with its own survey, which are aligned on the people present in both. The panel also sets the dynamics (IC/LT/FJ, quarantine mode, adherence, seeds, rates). An optional Misinformation section (off by default) adds a competing misinformation cascade (see SIR.py below): extra misinformation seeds, misinformation's own cascade value, and whether the two sides take each other's people over or only collide. With it on, misinformed people are magenta and slashed (they never adhere) in the social layer, misinformation seeds are magenta diamonds, misinformation's frontier ties are magenta, and the tiles, population chart, node and group cards add a Misinformed count. The Labels button in the view bar hides each network's multiplex letter and layer name. The simulation is app/engine.py's MultiplexSIRS, a step-at-a-time version of SIR.Simulate_SIR built from SIR.py's own helpers; tests/test_engine_equivalence.py checks it reproduces Simulate_SIR exactly under identical RNG seeds, so update both together if the Simulate_SIR loop changes.

The scenario panel's Seed selection section runs the capstone seed-selection strategies in the app (app/seeding.py): hill-climb, degree-based, coreness-over-betweenness, and random from adaptive_seed_selection.py, and the step-wise MILP from milp.py. With a strategy chosen, the no-quarantine baseline runs are collected first, as a visibly separate preliminary phase (each run covers Baseline T ticks, 100 by default as in the scripts' T, and is extended if the experiment runs longer); the strategy picks its first batch only once they are in, so the MILP's objective and every batch cost use the baseline-normalized weights. Then seeds are re-selected every batch of ticks from t = 0, and each batch restarts with only its seeds informed and quarantine cuts lifted, as the research scripts do by calling Simulate_SIR once per batch. The user sets the seeds per batch K (default 3/4 of the nodes, as in the scripts), the batch length, whether information spreads within a batch, the number of no-quarantine baseline runs that normalize the infection term, and which cost terms count: infections, edge removals, and seeds (seed-set size / n). Hill-climb accepts or rejects swaps on those terms and the MILP minimizes them, so the choice changes which seeds those two pick; the other strategies only report the cost. Seeds are drawn as diamonds in both layers, while people informed by spread stay discs. The panel can also show the baseline curves, the cost per batch (total and each term, with α_w and β_w), and visualize_adaptive.py's chart of selected seeds by degree, coreness, and betweenness, updated as the run goes, drawn as probability distributions: each bar is the share of all seed picks in that range, over the share of all nodes in it. Hill-climb seeds' node cards show their utilities. The app's hill-climb differs from hill2 in two ways: it keeps a swap that does not raise the batch cost (hill2 overwrites the candidate at the top of every tick, so it never accepts one), and it starts from exactly K seeds. Edge-removal cost also uses each tick's own live edges, whereas Simulate_SIR returns live views of one graph, so every tick of a research batch reports the end-of-batch edges. tests/test_seed_policies.py checks the app's batch loop against a Simulate_SIR reference loop, and its cost against global_cost_function. In the hosted build, scipy (for the MILP) is downloaded only when the MILP is first chosen.

Hosted app: https://tarlok04-multiplex-sirs.static.hf.space (Hugging Face Space: https://huggingface.co/spaces/tarlok04/multiplex-sirs). It is a static build in which the same simulation code runs in the visitor's browser under Pyodide (app/static/js/pyodide-worker.js loads app/browser_api.py, which wraps app/core.py exactly as app/server.py does over HTTP), so no server is needed. The front end uses app/server.py when /api/ is reachable and falls back to Pyodide otherwise. To republish after changes: `hf auth login` once, then `python deploy/push_to_hf.py` from the repo root (it runs deploy/build_static.py, which writes deploy/site/; preview that locally with `python -m http.server -d deploy/site 8001`).

This README covers purpose and functionality of main folder .py files.

Files are grouped by area: graph/network generation utilities, influence
maximization, the core SIRS epidemic simulator, real-world dataset network
construction, the Mean Field Approximation (MFA) pipeline, and the
adaptive/MILP quarantine-seed-selection ("capstone") pipeline.

=====================================================
Graph & network generation utilities
=====================================================

correlated_graphs.py:
Implements methods for generating directed/undirected graphs correlated with
a base graph, used throughout the repo to build synthetic "social" layers on
top of "contact" layers.

`create_correlated_digraph(base_graph, correlation_factor, base_probability=0.01)`
builds a directed graph over `range(len(base_graph.nodes()))` where each
possible directed edge (i, j) is added with probability
`base_probability * (1 + correlation_factor)` if the undirected pair is an
edge in `base_graph`, else `base_probability * (1 - correlation_factor)`
(capped at 1.0). It indexes nodes by `range(num_nodes)`, so it assumes the
base graph's nodes are already labeled 0..n-1.

`create_w_k_hop_correlation(base_graph, k)` computes, for every node pair,
the Jaccard similarity of their k-hop ego-network node sets
(`nx.ego_graph(..., radius=k)`) and adds a directed edge i->j with
probability equal to that similarity. Returns `(correlated_graph, (x_vals,
y_vals))` for plotting similarity vs. edge-presence.

`create_social_graph(H, nE=None, K=2)` is the function actually used elsewhere in
the repo (yjmob_network_creation.py, mfa_drive_compute.py,
adaptive_seed_selection.py, milp.py, and the interactive app's k-hop social
model) as the default social-graph generator
from a contact graph: it builds radius-K ego networks for every node,
computes pairwise Jaccard similarity, ranks pairs by similarity, and samples
`nE` edges (default `2 * H.number_of_edges()`) with probability proportional
to `1/rank`, randomly assigning a direction to each sampled pair. Returns
`(G, sim)`.

Pure graph-generation utilities with no file I/O. Depends only on networkx,
numpy, random.


parse.py:
`parse(filename)` reads a whitespace-delimited edge-list text file (`i j`
integers per line) and builds an undirected `networkx.Graph` via
`G.add_edge(i, j)` for each line. Returns the graph. Used by
extract_loss_calc.py to load experiment_data/facebook_network0.txt.


network_setup.py:
Shared network/beta-generation module whose purpose (stated in its own
docstring) is to give adaptive_seed_selection.py and milp.py an identical
contact/social network and identical per-node transmission-rate ("beta")
assignments, so the two seed-selection approaches are actually compared on
the same input rather than on independently regenerated random networks.

Module-level config: `n=200`, `p=0.05` (Erdos-Renyi contact graph), `SEED=42`,
`HETEROGENEOUS_BETA=True`, `beta_L=0.05`, `beta_R=0.25`, `Gamma=2` (shape
parameter skewing the beta distribution toward `beta_R`), `num_simulations=10`.

`laplacian_smooth_beta(G, beta_low, beta_high, lam, alpha, seed)` generates a
spatially-smooth per-node beta assignment: draws Gaussian noise per node,
smooths it via `(I + alpha*L)^-1` (L = graph Laplacian) so adjacent nodes get
similar values, then rank-transforms the result to a `u**lam`-shaped
distribution over `[beta_low, beta_high]`.

`generate_global_betas(graph, num_sims, start_index)` returns `num_sims` beta
maps (or scalars if `HETEROGENEOUS_BETA=False`), deterministic given
`SEED + start_index + i`. `build_shared_network(num_sims)` builds the ER
contact graph (isolated nodes removed, relabeled to consecutive integers), a
social graph via `correlated_graphs.create_social_graph`, and the beta maps.

`load_shared_network(path="shared_network.pkl", min_simulations=None)` is the
entry point other scripts call: loads the pickle cache if present and its
stored params match the current module config; extends the cached beta-map
list in place if more simulations are requested than are cached; rebuilds
from scratch if parameters changed or the cache is missing/invalid; and
re-pickles to `path` whenever anything changed. Running the file directly
forces a full rebuild and overwrite of shared_network.pkl.

Reads/writes only shared_network.pkl (pickle, repo-root-relative by default).


=====================================================
Influence maximization & seed selection
=====================================================

IM.py:
Implements Independent Cascade (IC) and Linear Threshold (LT) influence
models and greedy seed-selection heuristics.

`IC_prob_matrix(g, S, p, mc=1000, quarantining=None)` runs `mc` Monte Carlo
trials of a single-hop activation attempt from seed set S (not a full
cascade), averages to a per-node marginal activation probability, and draws
one stochastic "final" informed set from those marginals. `p` may be a
scalar or an n x n array of edge-specific probabilities. Returns
`(quarantine_matrix, A_final)`. This is the function SIR.py calls in
production runs.

`IC(g, S, p, mc=1000)` runs the standard full multi-round IC cascade,
averaged over `mc` trials; `greedy_for_ic(g, k, p, mc, S=None)` greedily adds
k seeds maximizing `IC`-estimated spread. `lt_prob_matrix(g, S, threshold=1,
quarantining=None)` runs a single-pass LT activation (a node activates once
its count of already-active predecessors reaches `threshold`);
`greedy_for_lt(g, seed_candidates, k=3, threshold=1)` greedily selects up to
k seeds from a candidate pool; `LT(g, threshold, initial_active=None)` runs a
full iterative LT cascade to convergence. `greedy_for_ic_target(g, p, mc,
target, S_init=None)` greedily grows a seed set until a target spread is
reached rather than a fixed k.

Note: the `quarantining` parameter accepted by `IC_prob_matrix` and
`lt_prob_matrix` is not actually used to exclude quarantined nodes from
activating — in `lt_prob_matrix` the intended check is commented out, and in
`IC_prob_matrix` the parameter isn't referenced in the body at all. Despite
SIR.py passing quarantine status in, it currently has no effect on the IC/LT
spread calculations.


find_seeds.py:
`find_seed_set(social_graph, num_seeds, exponent=1)` computes a per-node
selection probability proportional to `degree^exponent` (with a small floor
to avoid zero-probability nodes), samples `num_seeds` nodes without
replacement, tags each with node attribute `is_seed='Seed'`, and returns the
list. Raises ValueError if fewer nodes have nonzero probability than
requested.

`initialize_social_IM(social_network, k=None, p=0.3, num_seeds=1,
lt_threshold=None)` draws a seed set via `find_seed_set`, then dispatches to
`IM.greedy_for_ic` (if `lt_threshold is None`) or `IM.greedy_for_lt`.

Note: this file's call `IM.greedy_for_ic(social_network, k, seeds, p)` is
positionally mismatched against IM.py's current signature
`greedy_for_ic(g, k, p, mc, S=None)` — the `p` parameter receives the
`seeds` list and `mc` receives the float `p`. Calling
`initialize_social_IM(..., lt_threshold=None)` (the default, IC branch) will
currently raise a TypeError. The LT branch (passing an `lt_threshold`) is
argument-order-correct and works.


=====================================================
Core epidemic simulation
=====================================================

SIR.py:
Implements an SIRS epidemic model coupled to a separate social-network layer
used to spread awareness of quarantine measures. No file I/O of its own.

`sirs_step(G, state, L, beta, gamma, mu)` performs one synchronous SIRS
update: infected nodes (state 1) infect susceptible neighbors (state 0) with
probability `beta` (scalar, or per-node array/dict for heterogeneous
transmission) provided the neighbor's `L` flag allows it; infected nodes
recover to state 2 with probability `gamma`; recovered nodes lose immunity
back to state 0 with probability `mu`.

`quarantine_edge_removal(g, node, states, quarantine_statuses,
already_quarantining)` cuts all of a node's edges once it is both informed
and adhering, and marks it quarantining. `restore_edges(g_init, g, node,
already_quarantining)` restores a node's original edges (excluding edges to
neighbors still quarantining) once its quarantine ends.

`Simulate_SIR(contact_network, social_network, T, beta, gamma, mu, init,
q=False, q_mech=("ic", 0.02), adherence=None, begin_q=0, seeds=None,
initial_state_dict=None, misinfo=False, misinfo_seeds=None,
misinfo_mode="takeover", misinfo_val=None)` is the main entry point.
  - `q` controls the quarantine mechanism: False (none); True (fixed-length
    or Normal(14, 2)-sampled duration, with edges restored once the period
    ends — pass an int > 1 to fix the duration); or "r" (edges removed on
    infection, restored immediately on recovery, no fixed duration).
  - `q_mech` is a (type, value) tuple selecting the information-spread
    model that drives who becomes "informed" and thus eligible to
    quarantine: `("ic", p)` Independent Cascade via `IM.IC_prob_matrix`,
    `("lt", threshold)` Linear Threshold via `IM.lt_prob_matrix`, or
    `("FJ", kappa)` Friedkin-Johnsen belief dynamics — beliefs evolve as
    `(s_i + sum of neighbor beliefs) / (1 + deg_i)` with seeds pinned at 1,
    a node becomes informed (absorbing) each step with probability
    `x_i**kappa`, and — uniquely for FJ — edge removal is partial and
    per-edge (`P(cut) = 1 - exp(-(x_i + x_j))`) rather than all-or-nothing
    per node.
  - `adherence` is a fraction in [0,1] or an explicit set of adhering
    nodes; `seeds` seeds the information cascade (explicit set, an int
    delegating to `find_seeds.find_seed_set`, or None/0 for no spread);
    `begin_q` delays the start of spread/quarantine; `initial_state_dict`
    lets a caller supply an explicit S/I/R assignment instead of sampling
    from `init` (see `fixed_initial_state` below to keep it the same in
    every run).
  - `misinfo=True` adds competing misinformation (off by default, when
    nothing else changes). Misinformation spreads on the social network by
    the same mechanism as information (`misinfo_val` is its own IC p / LT
    threshold / FJ kappa; None uses q_mech's), from a seed set that starts at
    `begin_q` just like information's: `misinfo_seeds` (a node set, or a
    count drawn with probability proportional to social degree^2 from people
    who aren't information seeds) plus every non-adherer. Misinformed people
    act as non-adherers: they never quarantine, and anyone misinformed
    mid-quarantine breaks it off (`break_quarantine`). Adherence is then
    "not misinformed", so someone won back by information adheres again.
    `misinfo_mode="takeover"` lets each side convert the other's non-seed
    members it reaches (LT needs a strict majority of active predecessors, so
    nodes don't flip every tick); `"collide"` only lets either side claim
    people who have neither, and no one switches afterwards. A person reached
    by both in one tick goes to one side at random (LT: to the side with more
    active predecessors). Under FJ, misinformation has its own belief field
    pinned at 1 on its seeds; information's field and its edge cutting are
    unchanged, except that misinformed people cut no ties. The per-tick step
    is `competing_spread_step`, shared with the app's engine.
  - Returns a 12-tuple: `(contact_network, state_changes, infection_data,
    quarantine_prob_matrix, state_series, social_network, dynamic_degree,
    informed_infected_series, informed_series, adhering, all_edges,
    misinformed_series)`; `misinformed_series` holds empty lists when
    misinfo is off.

`fixed_initial_state(contact_network, init, seed=42)` builds an
`initial_state_dict` that comes out the same every time it is called, so
that every run starts from the same group of initially infected people.
Each node is infected with probability `init`, as in Simulate_SIR's own
random start, but the draw uses a private RNG seeded with `seed`. So the same
nodes, `init` and `seed` always give the same group, in every trial and in
every separate script run, and the global numpy random stream is left
alone. Each node keeps its draw whatever `init` is, so on the same nodes a
larger `init` only adds people to the group. mean_field_approx.py
(`fix_initial_infected`) and SIR_examples.py (`FIX_INITIAL_INFECTED`) use
it.

Depends on find_seeds.py, correlated_graphs.py, and IM.py.


SIR_examples.py:
Drives SIR.Simulate_SIR under different quarantine/adherence/seeding
configurations, aggregates over repeated trials, and produces
publication-styled matplotlib figures saved under result_figures/. Builds a
shared Erdos-Renyi contact network (n=200, p=0.05, seed=42) and a correlated
social network at import time.

Fixed initial infected group: with the module-level boolean
`FIX_INITIAL_INFECTED = True` (the default), `INITIAL_STATE_DICT` is built
once at import with `SIR.fixed_initial_state(contact_network, init,
seed=INITIAL_INFECTED_SEED)` and passed as `initial_state_dict` to every
Simulate_SIR call. Every trial of every experiment, and both sides of each
quarantine vs. no-quarantine comparison, then start from the same infected
people, so the std bands reflect only the epidemic and information dynamics.
`rc()` builds its own group the same way on its Reality Commons contact
network. Set `FIX_INITIAL_INFECTED = False` to draw a fresh random group in
every trial (the earlier behavior). Change `INITIAL_INFECTED_SEED` (default
42) to pick a different fixed group. `SIR_pickle_dump` records both values
in its presets.

Current top-level functions:
  - `informed_vs_noninformed(plot_data=False)` — q=True vs. q=False, 25
    trials; saves result_figures/informed_vs_noninformed.pdf.
  - `const_quarantines(plot_data=False)` — fixed 14-step quarantine
    (adherence=1.0) vs. none; saves result_figures/const_quarantines.pdf.
  - `normal_dist_quarantines(plot_data=False, num_trials=25)` — Normal(14,2)
    quarantine duration vs. none; saves
    result_figures/normal_dist_quarantines.pdf.
  - `jaccard_similarity(num_runs=20, bins=10, plot_data=False)` — reads
    experiment_data/Freeman3.gml, bins Jaccard similarity of correlated
    social graphs against empirical edge probability; saves
    result_figures/jaccard_similarity.pdf; returns (df, bin_means).
  - `random_vs_nonrandom_seeds(num_comparisons, plot_data=False)` — random
    vs. degree-weighted (find_seeds, exponent=20) seed selection across
    increasing seed-set sizes, q=100, adherence=1.0; saves
    result_figures/random_vs_nonrandom_seeds.pdf.
  - `compare_infections_adherence(adherence, plot_data=False)` — full vs.
    partial adherence under q="r". Currently broken: calls
    `SIR.Simulate_SIR(..., num_seeds=NUM_SEEDS, ...)`, but Simulate_SIR has
    no `num_seeds` parameter (the current parameter is `seeds`) — raises
    TypeError if invoked.
  - `r_quarantine(plot_data=False)` — quarantine-until-recovery (q="r") vs.
    none; saves result_figures/r_quarantine.pdf.
  - `permanent_quarantine(plot_data=False, num_trials=25)` — calls
    Simulate_SIR with `q=T`, where T is the module-level simulation length
    (100), not the literal boolean True; works because T > 1 is treated as
    a fixed quarantine duration equal to the whole run, but is fragile if T
    ever changes. Saves result_figures/permanent_quarantine.pdf.
  - `fj_quarantine(num_trials=25)` — Friedkin-Johnsen quarantine
    (q_mech=("FJ", 1.25), adherence=1.0); data-only helper (no plot of its
    own), consumed by plot_all_quarantine.
  - `plot_all_quarantine(num_trials=25)` — combines permanent_quarantine,
    normal_dist_quarantines, fj_quarantine, and the no-quarantine baseline
    into one comparison figure; saves
    result_figures/all_quarantine_strategies.pdf. This is the function
    actually invoked from __main__.
  - `rc()` — loads rc_contact_network_bin{1..19}.gml (relative path,
    inconsistent with the experiment_data/ or capstone_proj_data/ prefixes
    used elsewhere) and capstone_proj_data/rc_social_network.gml. Currently
    broken: calls `SIR.Simulate_SIR(..., lt_threshold=None, p=A_weighted)`,
    neither of which are parameters of the current Simulate_SIR — raises
    TypeError if invoked.
  - `plot_newly_infected()` — daily new-infection counts under q=False;
    saves result_figures/new_infections.pdf.
  - `plot_information_dynamics(plot_data=False)` — informed-node count over
    time with begin_q=30, q="r", adherence=1.0; saves
    result_figures/proportion_informed.pdf.
  - `misinformation_dynamics(plot_data=False, num_trials=10, adherence=0.8,
    misinfo_seeds=NUM_SEEDS, begin_q=0)` — informed, misinformed and
    infected counts with no misinformation, takeover and collide; saves
    result_figures/misinformation_dynamics.pdf.
  - `run_simulations()` — orchestrates informed_vs_noninformed,
    const_quarantines, normal_dist_quarantines, r_quarantine,
    permanent_quarantine, random_vs_nonrandom_seeds(10),
    jaccard_similarity(20, 10); returns a 7-tuple.
  - `SIR_pickle_dump(filename='experiment_data/pickles.pkl')` — runs
    run_simulations() and pickles the results. Note: the saved dict labels
    `data[5]` (actually the random_vs_nonrandom_seeds result) as "Jaccard
    Similarity" — the real Jaccard result (data[6]) is never stored.
  - `pickle_load(filename='experiment_data/pickles.pkl')` — loads and
    prints that pickle file.



=====================================================
Real-world dataset network construction
=====================================================

yjmob_network_creation.py:
Builds per-time-interval contact networks and one directed social network
from a sampled YJMob100k-style movement CSV, with optional Cytoscape export.

Reads experiment_data/yjmob_1000_sample.csv (user_id, day, time, x, y).
`SAMPLE_SIZES = (100, 250, 500, 1000)` with `SAMPLE_SIZE_IDX` (hardcoded)
selecting how many distinct users (seeded with `random.seed(42)`) to keep.
Records are bucketed into 15-minute intervals. Within each interval, two
users "collide" (an edge) if their coordinates match exactly at the same
timestep or across a 1-step window; one undirected contact_network is built
per interval from collision pairs (edges are unweighted — collision counts
are tallied but not used to threshold or weight edges).

The social network is built once, from the first interval's contact network,
via `correlated_graphs.create_social_graph`, and reused for every interval
(this differs from an earlier percentile-based collision-count filtering
approach). All contact networks and the social network are unioned onto a
consistent node set and relabeled to consecutive integers. Writes
experiment_data/yjmob_{sample_size}_contact{interval}.gml and
experiment_data/yjmob_{sample_size}_social.gml (the latter rewritten
identically each interval). If `ping_cytoscape` (hardcoded True) is set, also
pushes each interval to a running Cytoscape instance via py4cytoscape.

No `__main__` guard — the entire script runs at import time.


high_school_network_creation.py:
One-shot script building a high-school social network and 19 time-binned
contact networks from interaction-survey data, with optional Cytoscape push.

Reads capstone_proj_data/high_school_social.csv (space-delimited, columns
u/v) into an undirected social graph, and capstone_proj_data/HS_data.csv
(space-delimited, columns t/u/v — a preprocessed version of the raw
High-School_data_2013.csv dataset) into 19 equal-width time bins via
`pd.cut`, building one contact graph per bin (isolated nodes removed). Every
node gets a `name` attribute set to its stringified id (needed for GML
round-tripping / Cytoscape display).

Writes capstone_proj_data/high_school_social.gml and capstone_proj_data/
high_school_contact_bin{1..19}.gml — these exact filenames are read back by
drive_seed_selection.py. If `ping_cytoscape` (hardcoded True) is set, also
pushes the networks to a running Cytoscape instance; there is no try/except
around the py4cytoscape calls, so this will fail/hang without Cytoscape
running.


rc_creation_simple.py:
One-shot script (no functions, executes top to bottom) building a "simple"
residential-college-style social and contact network from two raw CSVs.
Node universe is hardcoded as `ALL_NODES = set(range(1, 85))` (84 people).

Social network: reads capstone_proj_data/RelationshipsFromSurveys.csv, and
for each undirected pair builds one edge with one attribute per survey date
(`s_YYYYMMDD`), valued as the comma-joined set of relationship types reported
that date. No edge weights or time-binning (contrast with
mit_rc_network_creation.py below, hence "simple").

Contact network: reads capstone_proj_data/Proximity.csv, canonicalizes each
proximity ping into an undirected pair, and sets a boolean edge attribute per
unique raw timestamp (`c_YYYYMMDD_HHMMSS`) on that pair's single edge.

Writes capstone_proj_data/rc_social_simple.gml and
capstone_proj_data/rc_contact_simple.gml, and prints diagnostic summaries to
stdout. No other script in the repo currently reads these two output files.


mit_rc_network_creation.py:
One-shot script (no functions, no __main__ guard) that builds the "rc_*" GML
files used throughout the rest of the repo, from the MIT Reality Commons
"Social Evolution" dataset ("RC" = Reality Commons, a dorm-based
mobile-sensing study — not "residential college").

Social network: reads capstone_proj_data/RelationshipsFromSurveys.csv.
Relationship types are mapped to hardcoded weights (CloseFriend: 0.09,
SocializeTwicePerWeek: 0.07, PoliticalDiscussant: 0.05,
FacebookAllTaggedPhotos: 0.03, BlogLivejournalTwitter: 0.01 — no cited
derivation). Builds a directed graph with edges deliberately reversed
(nominee -> nominator); when a pair reports multiple relationship types, the
edge keeps the maximum weight (not the sum), on the reasoning that a
"CloseFriend" relationship is already explicit and strong. Node set is forced
to exactly {1..84}. Writes capstone_proj_data/rc_social_network.gml.

Contact networks: reads capstone_proj_data/Proximity.csv, bins timestamps
into 30-day windows (the origin of the "bin1..bin19" naming used across the
repo). For each proximity record, treats its reported `prob2` value as a
Bernoulli success probability and stochastically samples (unseeded — not
reproducible run to run) whether the contact "really" occurred. Produces:
  - capstone_proj_data/rc_contact_network_bin{1..N}.gml — one unweighted
    graph per bin, all 84 nodes present (including isolates).
  - capstone_proj_data/rc_contact_unified_all_bins.gml — one graph with a
    boolean `contact_bin_{i}` attribute per edge per bin plus a
    `total_realized_contacts` sum.
  - capstone_proj_data/rc_weighted_contact_bin{1..N}.gml — ground-truth
    edges are those realized in bin i, but each edge's weight is the
    fraction of the *other* bins (leave-one-out) that also contain that
    edge. This is the specific file family read by milp.py,
    drive_seed_selection.py, and dual_optimization_driver.py.

Note: the Bernoulli realization step is not seeded, so re-running this script
regenerates different rc_contact_network_bin*.gml / rc_weighted_contact_bin*
.gml files each time, even though every downstream script treats them as
fixed inputs. Also pushes all networks to Cytoscape via py4cytoscape
(requires a running local instance).


=====================================================
Mean Field Approximation (MFA) pipeline
=====================================================

mean_field_approx.py:
Core MFA simulation/optimization engine: simulates an SIRS model on a
contact network and fits a reduced mean-field model to the resulting
infection/recovery dynamics, writing results in the text format that
result_figures/extract_mfa.py parses. Mode is selected via the last CLI
argument (`sys.argv[-1]`); other positional args vary per mode (no argparse —
fragile to a wrong argument count).

  - Standard mode (no mode string): hardcoded defaults (n=200 ER contact
    graph p=0.05, T=100, beta=0.15, gamma=0.07, mu=0.05, init=0.1,
    adherence=0.6, split_point=30). Loads experiment_data/mfa_contact.gml /
    mfa_social.gml, generating them via `nx.erdos_renyi_graph` +
    `correlated_graphs.create_social_graph` if missing; picks 10 seeds via
    `find_seeds.find_seed_set` (exponent=2); writes to
    experiment_data/mfa_xy_data.txt.
  - "adherence mode": argv = [write_file, adherence] — used to sweep
    adherence levels.
  - "yjmob mode": argv = [file_index, yjmob_size]. Loads
    experiment_data/yjmob_{yjmob_size}_contact{idx}.gml /
    ..._social.gml, T=15, no split point. Intervals 0-4 are simulated
    individually, each continuing epidemic state from the previous interval
    via experiment_data/mfa_initial_state.pkl, and their per-interval
    dynamics are cached in a shelve database
    (experiment_data/yjmob_dynamics_shelve, key "Interval {i}"). Intervals
    0-1 use adherence=0 (pre-quarantine); interval 2 uses adherence=0.6 and
    fixes the adhering node set, which intervals >=3 reuse. file_index==5
    reads all 5 cached intervals back out of the shelve, concatenates them
    into one 75-step combined series, sets split_point=30, and reruns the
    full pre/post-quarantine optimization over the combined series — this
    is what produces the "full-period" yjmob5_runs.txt fit used by
    result_figures/analyze_yjmob_quarantine.py. Output:
    experiment_data/yjmob{file_index}_runs.txt.
  - "sensitivity analysis mode": argv = [seeds_literal, init, write_file]
    (seeds parsed via ast.literal_eval); pre-quarantine only, no split.

Fixed initial infected group: with the module-level boolean
`fix_initial_infected = True` (the default), every run starts the epidemic
from the same group of initially infected people. The `initial_state_dict`
passed to SIR.Simulate_SIR is fixed across runs with
`SIR.fixed_initial_state(contact_graph, init, seed=initial_infected_seed)`.
Run-to-run differences in the fitted weights then come from the epidemic and
information dynamics, not from which nodes were infected at t = 0. The group
depends only on the node labels, `init` and `initial_infected_seed`. So it
stays the same in the density sweep, where the contact graph's edges change,
and it only gains people when `init` is raised in the init sweep. Epidemic
states carried over from a previous run (YJMOB intervals 1-4, via
mfa_initial_state.pkl) take precedence, because those runs continue an
epidemic already under way. Set `fix_initial_infected = False` to draw a
fresh random group from `init` in every run (the earlier behavior). Change
`initial_infected_seed` (default 42) to pick a different fixed group. With
`verbose`, each run prints the group it uses.

Optional noise injection (module-level `noisy_data`, `noise_type`
"gaussian"/"poisson", `gaussian_noise_scale`, `poisson_noise_scale`) perturbs
the per-timestep newly-infected/newly-recovered ratios once, before any
optimization, so the same noisy series is used throughout a run.

Math: the standard model fits `n_i(t) = w1 * x1(t) * (x2(t) - w2)`, where
`x1 = beta * (n_r/gamma)`, `x2 = 1 - n_r/gamma`, `w1` is mean node degree
<k>, and `w2` is recovered fraction r. `optimize_segment` runs 25 independent
L-BFGS-B optimizations per segment, stepping through time with a
warm-started running average and previous-step value used as soft-penalty
anchors (the allowed drift `eps_w1` decays as `(1 - t/T)**0.5` to tighten
convergence over time); w1 is capped at a binomial upper bound
`n*p + sqrt(n*p*(1-p))`. When a split point is set, the pre- and
post-quarantine halves are each fit independently (this produces the "w1
True/Estimated" pre- vs. post- pairs consumed downstream). A separate,
always-on identifiability pass (`run_identifiability`) fits a reduced
one-parameter model where the recovered fraction is treated as known rather
than fit, then (1) regresses <k> alone from known n_i/n_r/r
(`optimize_k_identifiability`), (2) forward-predicts n_i from that <k>
(`predict_n_i_from_k`), and (3) numerically inverts the relation per-timestep
to back out n_r from the estimated <k> and known n_i/r
(`predict_n_r_from_k`) — testing whether <k> alone is enough to recover both
infection and recovery flows.

Output format (`save_xy_data`): appends one "==New Sample==" block per call
to the target file, each with "Number of nodes", "Adhering proportion", then
labeled x/y sections — SIR Infections, Newly Recovered, Dynamic degree, w1
True (Mean Node Degree), w1 Estimated, w1 all runs (all 25 raw run
trajectories), y_model values, y_pred all runs, w2 True (Recovered
Fraction), w2 Estimated, Informed and Infected, Informed, Given Newly
Infected Ratio, k Identifiability Estimated, n_i Predicted
(Identifiability), n_r Predicted (Identifiability). Separately,
`save_daily_infected_recovered()` (called unconditionally at the end of
every run) writes experiment_data/infected_recovered.txt as a
Day/Newly Infected/Newly Recovered table.

Depends on find_seeds.py and correlated_graphs.py.


mfa_drive_compute.py:
Driver that repeatedly shells out to `mean_field_approx.py` (via
`subprocess.run`) with different arguments to sweep parameters, 10 repeats
per configuration.

  - `adherence_mode()` — clears experiment_data/a_0.2, a_0.4, a_0.6, then
    runs mean_field_approx.py in "adherence mode" for adherence levels 0.2,
    0.4, 0.6 (3 levels, not the 6 an earlier version swept).
  - `simple_repeat()` — runs mean_field_approx.py with no extra arguments,
    repeated.
  - `yjmob_mode(size)` — size must be one of {100, 250, 500, 1000}. Clears
    experiment_data/yjmob{0..5}_runs.txt, then for each repeat and each of
    the 6 yjmob file indices, runs mean_field_approx.py in "yjmob mode".
  - `sensitivity_analysis()` — builds a default ER contact network (n=200,
    p=0.05) and social network, writing experiment_data/mfa_contact.gml /
    mfa_social.gml for mean_field_approx.py to read; sweeps (a) number of
    seeds (grown in batches of 5 up to 15 via find_seeds.find_seed_set,
    exponent=2) into experiment_data/sensitivity_num_seeds.txt, (b) initial
    infected proportion [0.025, 0.05, 0.10] into sensitivity_init.txt, and
    (c) network density [0.03, 0.04, 0.05] (regenerating the contact graph
    each time) into sensitivity_density.txt.

`__main__` builds an argparse parser with a `--yjmob-size` option, but the
parsed value is currently unused — the code calls `yjmob_mode(size=250)`
hardcoded regardless of the flag. `adherence_mode()`, `sensitivity_analysis()`,
and `simple_repeat()` are present in the file but commented out, so as
currently checked in, running this script only executes `yjmob_mode(size=250)`.


extract_loss_calc.py:
Loads the Facebook ego-network dataset (experiment_data/facebook_network0.txt,
via parse.py), computes/stores Independent Cascade and Linear Threshold loss
matrices across several correlated networks, and provides a re-parser.
`write_matrices_to_file` / `parse_matrices` serialize and reload
experiment_data/loss_matrices.txt with per-line column-count validation.
`simplify_matrices` reduces every matrix to only its final row.


=====================================================
Adaptive & MILP quarantine-seed-selection ("capstone") pipeline
=====================================================

This group of files compares strategies for choosing which nodes to
quarantine over time on a real or synthetic contact network, under a shared
per-timestep cost model that trades off epidemic spread against the cost of
edges removed by quarantine.

adaptive_seed_selection.py:
Runs an SIRS-with-quarantine simulation (SIR.Simulate_SIR) and compares
three strategies for re-selecting which nodes to quarantine every
`batch_interval` (2) of `T` (100) steps: an adaptive stochastic hill-climber
(`hill2`), a degree-based heuristic (`degree_based_selection`), and a random
baseline (`random_seed_selection`), plus a no-quarantine reference
(`no_quarantine_baseline_runs`). All three selection strategies choose
`K = int(3/4 * n)` nodes per round — i.e. quarantining roughly 75% of the
population at a time, not a small classic-influence-maximization seed set.

`initialize(network=None, social=None)` must be called first. With both
args None it loads the network shared with milp.py via
`network_setup.load_shared_network`; given a GML path (optionally with a
real social-network GML too) it loads and relabels those onto one shared
integer id space instead.

`global_cost_function(newly_infected, live_edges, seed_set_size, t_cur)`
scores a batch window as the sum of two capped, normalized terms: newly
infected count (normalized against the worst-case no-quarantine baseline)
and cumulative edge-removal cost (normalized against a static worst-case
bound — every edge lost every step — rather than a full-quarantine
simulated counterfactual, because aggressive quarantine can suppress spread
so effectively that it produces *less* cumulative edge loss than a realistic
policy, which would make that counterfactual an unsound bound).

`hill2()` initializes a random K-node seed set and per-node scalar
"utilities" ~ U(0,1); at each batch boundary it updates every node's utility
with an EWMA of the cost delta, then attempts exactly one add/drop swap per
batch (softmax-weighted by utility) and accepts it if the resulting cost is
no worse than the previous batch's. Across 10 simulation runs it keeps the
most common resulting seed set, and records the full per-run per-batch seed
history (`all_batch_seed_sets`) — this is what visualize_adaptive.py
consumes. Returns a 12-tuple: (most_common_seed_set, all_cost_curves,
all_infection_term_curves, all_edge_term_curves, all_edge_curves,
all_newly_infected_counts, all_newly_infected_frac, all_state_vectors,
tagged, all_batch_seed_sets, all_alpha_w_curves, all_beta_w_curves).
`degree_based_selection()` and `random_seed_selection()` return an analogous
11-tuple (no `all_batch_seed_sets`, plus `all_full_dynamics` in its place).

`__main__` runs all three methods against the synthetic shared network,
pickles hill2's per-batch seed sets and the social network to
adaptive_seed_data.pkl (read by visualize_adaptive.py), and pushes each
method's cost/infection/edge curves into cost_curve_store.py under labels
"Degree-Based", "Random Seeds", "Adaptive" for later joint comparison plots.

Depends on SIR.py, correlated_graphs.py, cost_curve_store.py,
network_setup.py.


visualize_adaptive.py:
Post-processing/visualization only (no simulation) for hill2's results,
examining which nodes get selected as quarantine seeds relative to their
network centrality (degree, k-core coreness, betweenness — computed on the
undirected social network).

Reads adaptive_seed_data.pkl (produced by adaptive_seed_selection.py's
__main__) for a single-network run, or adaptive_real_world.pkl (produced by
dual_optimization_driver.py sweeping the rc_weighted_contact_bin{i}.gml
files) for a multi-bin sweep.

`plot_selected_seed_counts_by_metric_bin` bins nodes by each raw metric
value and counts how many selected seeds fall in each bin, as a 3-panel bar
chart with a KDE density overlay of the network-wide distribution; writes
capstone_result_figures/adaptive_selected_seed_counts_by_metric_bin.pdf.
`plot_selected_seed_counts_for_real_world_bins` repeats this per real-world
bin, writing capstone_result_figures/
adaptive_selected_seed_counts_real_world_bin{i}.pdf per bin.
`plot_selected_seed_metric_heatmaps` condenses all real-world bins into one
figure: 3 heatmaps (degree/coreness/betweenness) with network bin index on
the x-axis, metric-value bin on the y-axis, and column-normalized selection
fraction as color; writes
capstone_result_figures/adaptive_selected_seed_metric_heatmaps.pdf.

The `__main__` mode (single-network vs. real-world sweep) is chosen by a
hardcoded `SELECTED_MODE` constant, not a CLI flag.

Note: "selected" here is a boolean (selected at least once across all
runs/batches) — the underlying per-node selection *frequency* is computed
but discarded, so these plots show which nodes were ever picked, not how
often.


milp.py:
An alternative to adaptive_seed_selection.py's heuristic hill-climb:
formulates quarantine-seed and edge-removal selection jointly as a
Mixed-Integer Linear Program, re-solved every `batch_interval` (5) steps via
`scipy.optimize.milp`. Because the true SIR dynamics are nonlinear and can't
be expressed inside a MILP, exposure is approximated by a linearized
auxiliary binary `z_e = y_e * (1 - x_u) * (1 - x_v)` ("edge e is live and
neither endpoint is quarantined"), encoded with the standard 4-constraint AND
linearization per edge; the sum of z_e over a batch window stands in for
actual epidemic exposure in the objective.

`initialize(network=None, social=None)` mirrors adaptive_seed_selection.py's
version (same shared-network loading via network_setup, same real-GML
loading/relabeling path) and additionally runs `num_simulations`
no-quarantine baseline trajectories via `baseline_infections` up front, used
only as a normalization bound for the cost function.

`global_cost_function(newly_infected, live_edges, t_cur)` uses the same
two-term capped/normalized cost as adaptive_seed_selection.py (infection
term bounded by the worst-case no-quarantine baseline, edge term bounded by
a static worst-case bound for the same reason described there).

`milp_seed_selection_stepwise()` builds the MILP constraint matrix once
(`sum(x) <= K` where `K = int(3/4 * n)`, matching adaptive_seed_selection.py's
budget, plus 4 linearization rows per edge), then for each simulation run
re-solves the MILP at every batch boundary with an objective that rewards
keeping edges live (weighted by the edge-cost normalization) and penalizes
the exposure proxy z_e (weighted by the infection-cost normalization);
selected nodes/edges are held fixed until the next batch, and
SIR.Simulate_SIR is called per batch with those seeds and `q="r"`. Returns a
10-tuple: (winner_sets, all_cost_curves, all_infection_term_curves,
all_edge_term_curves, all_edge_curves, all_newly_infected_counts,
all_newly_infected_frac, all_full_dynamics, all_alpha_w_curves,
all_beta_w_curves).

`__main__` runs against the synthetic shared network and pushes results into
cost_curve_store.py under the "MILP" label — milp.py does not write any
figure directly itself. Depends on correlated_graphs.py, network_setup.py,
SIR.py, cost_curve_store.py.


dual_optimization_driver.py:
Orchestrates both adaptive_seed_selection.py's `hill2()` and milp.py's
`milp_seed_selection_stepwise()` (as library calls, not subprocesses) against
the real-world rc_weighted_contact_bin{i}.gml family, for a configurable list
of bins (`--bins`, default 12-19) and method selection (`--methods
{adaptive,milp,both}`, default both).

Note: a module-level `RUN_MILP = False` kill-switch currently disables the
MILP path regardless of `--methods`, and also skips writing the combined
real_world_methods.pkl output entirely — only adaptive_real_world.pkl (the
file visualize_adaptive.py's real-world mode reads) gets written by default,
despite the docstring describing a combined-output default.

Writes real_world_methods.pkl (only if RUN_MILP is True) and
adaptive_real_world.pkl (whenever adaptive results exist), both to the
current working directory. Produces no plots itself.


cost_curve_store.py:
Shared storage + comparison-plotting module that decouples
adaptive_seed_selection.py, milp.py (and a since-removed milp_local.py
variant, per METHOD_STYLE's remaining "MILP-Local" entry) from each other:
each script independently computes its own cost curves and calls
`push_curve(label, cost_curves, infection_curves=None, edge_curves=None,
alpha_curves=None, beta_curves=None, batch_interval=1, T=None,
path="cost_curves_data.pkl")` to merge its results into one shared pickle,
so the scripts can be run separately, in any order/subset, and compared
later in one figure.

`_expand_to_ticks` repeats each method's once-per-batch cost value across
the ticks its batch covers, so methods using different `batch_interval`
values still align on one shared per-tick x-axis when compared.
`plot_joint_cost_comparison()` plots mean +/- std cost over time for every
method present in the store, writing
capstone_result_figures/joint_cost_comparison.pdf. `plot_joint_cost_elements()`
decomposes each method's total cost into its two capped, normalized
components (infection term, edge term) for methods that have both
populated, writing
capstone_result_figures/joint_cost_elements_comparison.pdf.

`__main__` just calls both plotting functions against whatever is currently
in cost_curves_data.pkl — meant to be run manually after one or more of
milp.py / adaptive_seed_selection.py have already populated the store.


drive_seed_selection.py:
A standalone comparison/visualization driver for adaptive_seed_selection.py
only (does not call milp.py or cost_curve_store.py). For each bin in a
configurable range, runs hill2, degree_based_selection, and
random_seed_selection against either the "rc" or "high_school" dataset
(`DATASET` enum, hardcoded), and renders a combined figure: a network-topology
panel (Kamada-Kawai layout, node color/size by degree) plus a triple-axis
comparison panel (edge-fraction, newly-infected-fraction, and cost curves
with std bands). Saves capstone_result_figures/dual_bin{bin_idx}.pdf per bin.

Note: this script is currently broken. It unpacks each
adaptive_seed_selection.py call into only 6 variables (e.g.
`_, hill_cc, hill_ec, hill_nc, hill_nf, hill_dyn = asm.hill2()`), but
hill2()/degree_based_selection()/random_seed_selection() currently return
12-, 11-, and 11-tuples respectively — this unpacking raises
`ValueError: too many values to unpack` on the very first call in the loop.
The existing dual_bin10.pdf-dual_bin19.pdf files in capstone_result_figures/
appear to be outputs from an earlier version of adaptive_seed_selection.py
with shorter return signatures. Also note: unlike milp.py and
dual_optimization_driver.py, this script's `initialize()` call only passes a
contact-network path (no real social-network GML), so it always synthesizes
its social network via correlated_graphs.create_social_graph rather than
using the real rc_social_network.gml.


This README covers usage and functionality of result-figure-generating .py
files in this folder. All of these scripts parse text/pickle output produced
by mean_field_approx.py (via extract_mfa.py) or by the analyze_* scripts in
this same folder, and save PDF figures (plus, for most, a companion .pkl of
the processed data) for downstream reporting.


extract_mfa.py:
Parses the text files written by mean_field_approx.py's `save_xy_data` into
a list of samples, each a dict of named datasets. `parse_sample_data(filename)`
splits the file on "==New Sample==" markers; within each sample it reads
"Number of nodes" and "Adhering proportion" scalars, and any of the following
dataset blocks (each a `x:`/`y:` pair of lines): SIR Infections, Dynamic
degree, w1 True (Mean Node Degree), w1 Estimated, w1 all runs, w2 True, w2
Estimated, Informed and Infected, Given Newly Infected Ratio, Informed,
y_true values, y_model values, y_pred all runs, Newly Recovered, k
Identifiability Estimated, n_i Predicted (Identifiability), n_r Predicted
(Identifiability). `w1 all runs`/`y_pred all runs` y-lines (nested lists,
possibly containing `np.float64(...)` wrapper text) and `Informed` y-lines
(nested lists) get special parsing via `ast.literal_eval` after stripping the
numpy wrapper; everything else parses as a flat float list, or as a nested
list if the line starts with `[`. Parsing failures are logged and degrade to
an empty list rather than aborting the whole file. Used by every other
script in this folder.


analyze_yjmob_quarantine.py:
Estimates quarantine adherence on the YJMob100k dataset from MFA-estimated
degree dynamics and the informed-and-infected fraction, and produces the two
headline YJMob figures.

Loads five consecutive interval samples (yjmob0_runs.txt through
yjmob4_runs.txt via extract_mfa) plus a sixth, yjmob5_runs.txt, which holds
the full-period (pre+post-quarantine combined) optimization produced by
mean_field_approx.py's yjmob-mode file_index==5 path. Samples 2-4 are treated
as post-quarantine; their "Informed and Infected" (normalized by population)
and "Dynamic degree" series are concatenated across samples, run-by-run, into
one continuous per-run time series (`inf_inf_runs`, `k_q_runs`), and their
mean/std across runs are computed.

`plot_mfa_estimated_degree()` builds YJMOB_k_est.pdf: it plots the true
piecewise mean degree and the MFA-estimated mean degree (with +/-1 std band)
for each of the 5 individual intervals, laid out on one shared time axis by
accumulating each interval's duration (pre-quarantine intervals in orange,
post-quarantine in red), then overlays the yjmob5_runs.txt full-period fit
(pre in green, post in purple) for comparison against the interval-by-interval
approach.

Adherence estimation: `k_0` is the average of the last pre-quarantine mean
degree from the first two interval samples. For each run, a cumulative
optimization (`mse_slice`, L-BFGS-B) fits scale factor S and adherence
jointly against `k_q_est = k_0 * (1 - S * adherence * i_prime)` using only
the data available up to time t, for every t from 1 to 45 days
post-quarantine — this produces a time-resolved adherence estimate per run,
averaged across runs into `adh_mean`/`adh_std`. `plot_mfa_estimated_degree()`
runs first and is followed by the cumulative-adherence plot
(YJMOB_adherence.pdf), which shows the estimated adherence curve with a
+/-1 std band against a horizontal line for the true adhering proportion
(pulled from the dataset's "Adhering proportion" field).

Saves result_figures/cumulative_adherence_results.pkl with k_0, split_point,
adhering_proportion, population, num_simulations, and time_after_q; the full
time-series fields (i_prime_mean, k_q_true_mean/runs, cumulative_adh_*,
t_vals) are present in the code as commented-out dict entries and are not
currently written to the pickle.


analyze_quarantine_dynamics.py:
Runs the same style of two-stage adherence/scale-factor fit as
analyze_yjmob_quarantine.py, but on synthetic data across three true
adherence levels (experiment_data/a_0.2, a_0.4, a_0.6) instead of the YJMob
dataset, and adds a degeneracy-aware two-stage estimator plus a
runs-truncation step to keep only the well-behaved part of each trajectory.

Every sample is first truncated to its first 70 timesteps ("for faster
testing", per an in-file comment). For each adherence level, `k_0`/`k_q` come
from the pre-/post-quarantine samples' true mean degree, and
"Informed and Infected"/"Dynamic degree" series across all post-quarantine
(odd-indexed) samples become per-run i_prime/k_q series, same as in
analyze_yjmob_quarantine.py.

`two_stage_estimate(i_prime_series, k_q_series, k_0)` addresses the fact
that jointly fitting scale factor f and adherence a is not identifiable
(only their product f*a enters the k_q model): stage 1 fits adherence alone
on days where informed-and-infected is low (a fixed f=2.0 plugged in as a
proxy for "low infection overall"); stage 2 then fits f alone, with
adherence fixed at its stage-1 value, on the remaining days. This is used
for the per-level "true vs. estimated <k_q>" comparison figures
(kq_true_vs_estimated_a{level}.pdf) and the cumulative-adherence-over-time
comparison (adherence_comparison.pdf).

`estimate_a_then_f(i_prime_run, k_q_run, k_0, anchor_idx=1)` is a different,
non-iterative estimator used only for the summary bar chart: near the very
start of quarantining, f is known exactly (=2, an initial-condition
property), so anchoring there lets p = f*a be solved as a single variable
and divided by the known f to recover adherence directly, without needing
the low-infection-day heuristic. `truncate_at_new_infection_cutoff` keeps
only the window from quarantine start through the first day the newly-
infected ratio drops below 0.01 (after which the k_q signal is dominated by
noise); `compute_adherence_bar_estimate` drops any run whose surviving
window is shorter than 5 timesteps, and truncates survivors to exactly 5 so
they can be averaged consistently. `plot_adherence_bar_combined` renders
these per-level mean estimates as a grouped bar chart (target vs. observed
adherence) into f_degeneration_combined.pdf.

Outputs per adherence level: result_figures/kq_true_vs_estimated_a{level}.pdf
and result_figures/analyze_quarantine_dynamics_data_a{level}.pkl. Combined
outputs: result_figures/f_degeneration_combined.pdf and
result_figures/adherence_comparison.pdf.


noisy_k_est.py:
Compares MFA-estimated mean degree against ground truth under three levels
each of Gaussian and Poisson measurement noise, using a fixed 6-run-per-noise
-type data generation protocol documented at the top of the file (each run
appends a pre-/post-quarantine sample pair to experiment_data/mfa_xy_data.txt,
with `clear=True` only on the very first run so all runs share the same
underlying network).

Loads all 12 samples from experiment_data/mfa_xy_data.txt via extract_mfa;
samples 0-5 are the 3 Gaussian noise levels (sigma, sigma/2, sigma/3, as
pre/post-quarantine pairs), samples 6-11 the 3 Poisson levels (scale 1/9,
1/4, 1). `plot_k_est(noise_groups, title, out_path)` plots the shared true
<k> curve once (all noise levels share the same underlying network) plus
each noise level's estimated <k> (with +/-1 std band) in a distinct color,
split at the quarantine boundary. Produces
result_figures/noisy_k_est.pdf (Gaussian) and
result_figures/noisy_k_est_poisson.pdf (Poisson).


plot_optimizer.py:
`plot_optimizer_results(samples, even_or_odd)` visualizes the raw
optimizer-run estimates (`w1 all runs`) from mean_field_approx.py, rather
than a pre-computed mean: for each sample matching the `even_or_odd` filter
(0 = pre-quarantine/even-indexed samples only, 1 = post-quarantine/odd-indexed
only, 2 = all), it pads all runs in that sample to a common length, plots the
mean +/-1 std across runs, and — only for the third sample (i == 2) — overlays
the true mean degree as a horizontal reference line, labeling each sample's
curve by an inferred beta value (`0.15 - 0.015 * i`, i.e. assuming the
samples correspond to a beta sweep). Saves
result_figures/optimizer_results.pdf and
result_figures/plot_optimizer_data.pkl. Run directly (`__main__`), it loads
experiment_data/mfa_xy_data.txt and calls `plot_optimizer_results(samples,
even_or_odd=2)`.


plot_split_optimization.py:
Compares MFA-estimated vs. true mean degree for one pre-quarantine sample and
one post-quarantine sample (samples[0] and samples[1] of
experiment_data/mfa_xy_data.txt), aligning the true series to the estimated
series' timestamps via `np.isin`. Plots both true curves (solid black) and
both estimated curves (dashed, distinct colors) with +/-1 std bands from
`w1 all runs`, with a vertical line marking the quarantine boundary. Saves
result_figures/mfa_degree_estimates.pdf and
result_figures/mfa_degree_estimates_data.pkl (the raw per-run data is present
in the code as commented-out dict entries and not currently written).


sensitivity_analysis.py:
`plot_sensitivity_results(file_path, parameter_name, value_range)` plots, for
each sample in a sensitivity-sweep data file, the mean +/-1 std of the
`w1 all runs` estimator trajectories against a horizontal true-<k_0> reference
line, one curve per sample labeled by its corresponding value in
`value_range`. Called three times against the sweep files produced by
mfa_drive_compute.py's `sensitivity_analysis()`:
experiment_data/sensitivity_num_seeds.txt (seed counts [5, 10, 15]),
sensitivity_init.txt (initial-infected proportions [0.025, 0.05, 0.10]), and
sensitivity_density.txt (network densities [0.03, 0.04, 0.05]). Saves
result_figures/sensitivity_{parameter_name}.pdf per sweep.


plot_identifiability.py:
Visualizes the identifiability analysis mean_field_approx.py runs alongside
its main MFA fit (see mean_field_approx.py's identifiability mode above).
Two independent plotting functions, both parameterized by `even_or_odd`
(0 = pre-quarantine/even samples, 1 = post-quarantine/odd samples, 2 = all,
with a vertical line marking the boundary between the two halves when
applicable):

`plot_model(samples, even_or_odd=2)` compares the true newly-infected ratio
("Given Newly Infected Ratio") against the estimator's predicted newly
-infected ratio (mean +/-1 std of "y_pred all runs", padded to a common
length across runs). Saves result_figures/identifiability_results.pdf and
result_figures/plot_identifiability_data.pkl.

`plot_identifiability_results(samples, even_or_odd=2)` compares true vs.
predicted n_i (newly infected ratio, from "Given Newly Infected Ratio" vs.
"n_i Predicted (Identifiability)") and true vs. predicted n_r (newly
recovered ratio — true value is "Newly Recovered" raw counts divided by
node count, since that dataset stores counts rather than a ratio; predicted
value is "n_r Predicted (Identifiability)" directly). Node count is pulled
from the first sample's "Number of nodes" field, falling back to 200 if
missing. Saves result_figures/identifiability_n_i_n_r.pdf and
result_figures/plot_identifiability_n_i_n_r_data.pkl.

Run directly (`__main__`), it loads experiment_data/mfa_xy_data.txt and
calls `plot_identifiability_results(samples, even_or_odd=2)` only —
`plot_model` is defined but not invoked from `__main__`.
