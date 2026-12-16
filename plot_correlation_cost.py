"""
plot_correlation_cost.py — Per-timestep cost terms under the inter-layer correlation conditions.

Usage
-----
    python plot_correlation_cost.py [--plot-only]

Uses the setup of drive_seed_selection.py's correlation ablation: the contact layer
rc_contact_network_bin{CORRELATION_BIN}.gml is held fixed and the social layer
(asm.SOCIAL_NETWORK_PATH) is relabeled onto it for each (social, contact) cell of the
high/low x high/low matrix (Correlate3.partial_rank_mapping, top/bottom
CORRELATION_EXTREME_FRACTION of nodes), with cascade time CORRELATION_CASCADE.

For each condition the SIRS model (SIR.Simulate_SIR) is run with quarantine (q = asm.q)
from one fixed seed set of asm.K random nodes per simulation, which is never reselected.
Everything else (T, beta maps, gamma, mu, init, adherence, injections, number of
simulations) is adaptive_seed_selection's default. A no-quarantine run (q = False, no
seeds) is made too. SIRS spreads only on the contact layer, so without quarantine the
social layer's placement has no effect: that run is made once and drawn as one curve
for every condition.

At every timestep the cost is computed with adaptive_seed_selection.global_cost_function
over a one-step window (there are no batches, since the seed set never changes) and split
into its two capped, weighted terms:
    infection term = min(alpha_w * newly infected at t, 1)
    edge-loss term = min(beta_w * weight of contact edges removed at t, 1)

Curves are stored in correlation_cost.pkl and plotted (mean +/- std over simulations) to
capstone_result_figures/correlation_cost.pdf. --plot-only skips the runs and re-plots
the stored curves.
"""

import os
import sys
import pickle
import random
from contextlib import contextmanager
from copy import deepcopy

import numpy as np
import matplotlib.pyplot as plt

import adaptive_seed_selection as asm   # also applies the codebase's matplotlib rcParams
import SIR
import cost_curve_store
import Correlate1
import Correlate3

# Correlation-experiment settings, copied from drive_seed_selection.py (importing that
# script runs its main experiment, so they can't be imported). Keep them in step.
CORRELATION_CONDITIONS       = [("high", "high"), ("high", "low"), ("low", "high"), ("low", "low")]
CORRELATION_EXTREME_FRACTION = 0.25
CORRELATION_CASCADE          = 5
CORRELATION_BIN              = 10
CORRELATION_SEED             = 123   # fixed so every condition's social layer is reproducible

# Simulation i reseeds `random` and `np.random` with RUN_SEED + i, so every condition and the
# no-quarantine run start simulation i from the same infected group and seed set.
RUN_SEED = 2026

STORE_PATH = "correlation_cost.pkl"
SAVE_PATH  = "capstone_result_figures/correlation_cost.pdf"

NO_QUARANTINE_KEY  = "no-quarantine"
CONDITION_COLORS   = ["C0", "C1", "C2", "C4"]   # one per CORRELATION_CONDITIONS entry
NO_QUARANTINE_COLOR = "0.3"
TERM_TITLES = ("Infection Term", "Edge-Loss Term")


# ── correlation conditions (same as drive_seed_selection.py) ─────────────────
def _social_for_condition(contact, social, social_group, contact_group):
    """Relabel `social` onto `contact`'s nodes for one (social, contact) high/low cell, as
    drive_seed_selection._social_for_condition does. The contact layer is held fixed and the
    SOCIAL layer is relabeled, so the group arguments swap relative to partial_rank_mapping's
    names (its G is the fixed reference and its H the graph being relabeled)."""
    relabeled, _ = Correlate3.partial_rank_mapping(
        G=contact, H=social,
        social_group=contact_group,   # group of G (= contact layer here)
        contact_group=social_group,   # group of H (= social layer here)
        extreme_fraction=CORRELATION_EXTREME_FRACTION,
        random_seed=CORRELATION_SEED)
    return relabeled


def _measured_correlation(contact, social):
    """Pearson inter-layer degree correlation (Correlate1), social treated as undirected."""
    return Correlate1.degree_correlation_over_time(social.to_undirected(), [contact])[0]["degree_correlation"]


# ── per-timestep cost ─────────────────────────────────────────────────────────
@contextmanager
def _per_step_cost_window():
    """Make asm.global_cost_function cost the single step t_cur. Its window normally runs from
    the most recent batch selection (asm._cost_window_start); here the seed set is fixed, so
    there are no batches and each step is costed on its own. alpha_w and beta_w are computed
    over the same window (asm._cost_weights), so both terms stay normalized to one step."""
    original = asm._cost_window_start
    asm._cost_window_start = lambda t_cur: t_cur
    try:
        yield
    finally:
        asm._cost_window_start = original


def _cost_terms(newly_infected, live_edges, seed_set_size, t_cur):
    """(infection term, edge-loss term) of asm.global_cost_function's cost at t_cur."""
    cost, (infected_sum, edge_removal_cost, _, alpha_w, beta_w) = asm.global_cost_function(
        newly_infected, live_edges, seed_set_size, t_cur)
    infection_term = min(alpha_w * infected_sum, 1.0)
    edge_term = min(beta_w * edge_removal_cost, 1.0)
    assert np.isclose(cost, infection_term + edge_term), "cost terms out of step with global_cost_function"
    return infection_term, edge_term


# ── simulation ────────────────────────────────────────────────────────────────
def run_sirs(social, quarantine):
    """asm.num_simulations SIRS runs on asm.initial_contact with `social` as the social layer.
    Returns (infection_terms, edge_terms), each an array of shape (num_simulations, T).

    quarantine=True: q = asm.q, with information spreading on `social` from a fixed set of
    asm.K random seeds. As in adaptive_seed_selection's methods, each Simulate_SIR call covers
    one cascade window of asm.batch_interval steps and restarts the informed set from the seeds.
    quarantine=False: q = False and no seeds."""
    if asm.information_spread:
        call_every, t_call = asm.batch_interval, asm.batch_interval
    else:
        call_every, t_call = 1, 0   # T=0: seeds only, no spread (as in the methods)

    nodes = list(asm.initial_contact.nodes())
    infection_curves, edge_curves = [], []
    for i in range(asm.num_simulations):
        print(f"  simulation {i}")
        random.seed(RUN_SEED + i)
        np.random.seed(RUN_SEED + i)
        state = asm.make_initial_state(asm.initial_contact)
        # Drawn with or without quarantine so both use the same random streams afterwards.
        seed_set = random.sample(nodes, asm.K)
        social_network = deepcopy(social)

        dynamics, live_edges, newly_infected = [], [], []
        infection_terms, edge_terms = [], []
        for t in range(asm.T):
            # Same injected infections as the methods (none at the default introduced_infections)
            if t % asm.introduced_infections[1] == 0 and t > 0:
                for node in asm.infection_candidates[i][asm.injection_times.index(t)]:
                    if state[node] == 2:
                        state[node] = 1

            if t % call_every == 0:
                results = SIR.Simulate_SIR(
                    contact_network=deepcopy(asm.initial_contact), social_network=social_network,
                    T=t_call,
                    beta=asm.global_betas[i], gamma=asm.gamma, mu=asm.mu, init=asm.init,
                    q=asm.q if quarantine else False,
                    adherence=asm.adherence,
                    begin_q=0,
                    seeds=seed_set if quarantine else None,
                    initial_state_dict=state,
                )
                dynamics += results[4]
                live_edges += [list(edges) for edges in results[10]]
                state = dict(dynamics[-1])

            newly_infected.append(asm.given_at_time(t, dynamics, asm.initial_contact))
            inf_term, edge_term = _cost_terms(newly_infected, live_edges,
                                              len(seed_set) if quarantine else 0, t)
            infection_terms.append(inf_term)
            edge_terms.append(edge_term)

        infection_curves.append(infection_terms)
        edge_curves.append(edge_terms)
    return np.array(infection_curves), np.array(edge_curves)


def run_experiment(store_path=STORE_PATH):
    contact_path = f"capstone_proj_data/rc_contact_network_bin{CORRELATION_BIN}.gml"
    print(f"[correlation-cost] Loading {contact_path}")
    asm.initialize(contact_path, asm.SOCIAL_NETWORK_PATH)
    # Cascade time CORRELATION_CASCADE, set as drive_seed_selection._set_cascade does.
    asm.information_spread = True
    asm.batch_interval = CORRELATION_CASCADE

    observed_social = asm.initial_social
    measured = {"observed": _measured_correlation(asm.initial_contact, observed_social)}
    print(f"[correlation-cost] observed social layer: r = {measured['observed']:.3f}")

    curves = {}
    with _per_step_cost_window():
        print("\n[correlation-cost] no quarantine (single, correlation-independent run)")
        curves[NO_QUARANTINE_KEY] = run_sirs(observed_social, quarantine=False)

        for cond in CORRELATION_CONDITIONS:
            social = _social_for_condition(asm.initial_contact, observed_social, *cond)
            measured[cond] = _measured_correlation(asm.initial_contact, social)
            print(f"\n[correlation-cost] quarantine, {cond[0]} social -> {cond[1]} contact "
                  f"(measured r = {measured[cond]:.3f})")
            curves[cond] = run_sirs(social, quarantine=True)

    results = {
        "curves": curves,   # key -> (infection_terms, edge_terms), each (num_simulations, T)
        "measured_correlation": measured,
        "settings": {"T": asm.T, "K": asm.K, "n": asm.n, "cascade": CORRELATION_CASCADE,
                     "q": asm.q, "num_simulations": asm.num_simulations,
                     "contact_bin": CORRELATION_BIN, "run_seed": RUN_SEED},
    }
    with open(store_path, "wb") as f:
        pickle.dump(results, f)
    print(f"[stored] {store_path}")
    return results


# ── plotting ──────────────────────────────────────────────────────────────────
def _plot_band(ax, curves, color, linestyle, label):
    mean, std = curves.mean(axis=0), curves.std(axis=0)
    time = np.arange(len(mean))
    ax.plot(time, mean, color=color, linestyle=linestyle, linewidth=2.2, label=label, zorder=3)
    ax.fill_between(time, mean - std, mean + std, color=color, alpha=0.12, zorder=1)


def plot_correlation_cost(results, save_path=SAVE_PATH):
    """Left: infection term over time; right: edge-loss term over time. Each panel has one
    curve per correlation condition (with quarantine) and one dashed no-quarantine curve."""
    curves = results["curves"]
    measured = results.get("measured_correlation", {})

    fig, axes = plt.subplots(1, 2, figsize=(20, 7.5), constrained_layout=True)
    for k, (ax, title) in enumerate(zip(axes, TERM_TITLES)):
        for cond, color in zip(CORRELATION_CONDITIONS, CONDITION_COLORS):
            if cond not in curves:
                continue
            label = f"Quarantine, {cost_curve_store._condition_label(cond)}"
            r = measured.get(cond)
            if r is not None and np.isfinite(r):
                label += f" (r = {r:.2f})"
            _plot_band(ax, curves[cond][k], color, "-", label)
        if NO_QUARANTINE_KEY in curves:
            _plot_band(ax, curves[NO_QUARANTINE_KEY][k], NO_QUARANTINE_COLOR, "--",
                       "No quarantine (any condition)")

        ax.set_xlabel("Time (in days)")
        ax.set_ylabel("Weighted cost term")
        ax.set_title(title)
        ax.set_ylim(bottom=0)
        ax.grid(True, linewidth=0.4)

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, fontsize=13, ncols=3, loc="outside lower center")

    os.makedirs(os.path.dirname(save_path) or ".", exist_ok=True)
    fig.savefig(save_path, format="pdf", bbox_inches="tight")
    print(f"[saved] {save_path}")
    plt.close(fig)  # non-blocking: review the PDF afterwards


if __name__ == "__main__":
    if "--plot-only" in sys.argv[1:]:
        if not os.path.exists(STORE_PATH):
            sys.exit(f"No stored curves at {STORE_PATH}; run `python plot_correlation_cost.py` first.")
        with open(STORE_PATH, "rb") as f:
            _results = pickle.load(f)
    else:
        _results = run_experiment()
    plot_correlation_cost(_results)
