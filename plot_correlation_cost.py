"""
plot_correlation_cost.py — Per-timestep cost terms under the inter-layer correlation conditions.

Usage
-----
    python plot_correlation_cost.py [--plot-only]

Uses the setup of drive_seed_selection.py's correlation ablation: the contact layer
rc_contact_network_bin{CORRELATION_BIN}.gml is held fixed and the social layer
(asm.SOCIAL_NETWORK_PATH) is relabeled onto it for each (social, contact) cell of the
high/low x high/low matrix (Correlate3.partial_rank_mapping, top/bottom
CORRELATION_EXTREME_FRACTION of nodes), plus a random-placement, no-correlation baseline
(Correlate3.random_mapping).

For each condition the SIRS model (SIR.Simulate_SIR) is run once over all T steps with
quarantine (q = asm.q), information spreading on the social layer from one fixed seed set
of asm.K random nodes per simulation, which is never reselected. There are no batches:
the contact network, quarantine state and informed set carry through the whole run.
Everything else (T, beta maps, gamma, mu, init, adherence, number of simulations) is
adaptive_seed_selection's default; mid-run injected infections are not supported. A no-quarantine run (q = False, no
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
CORRELATION_CONDITIONS       = [("high", "high"), ("high", "low"), ("low", "high"), ("low", "low"),
                                cost_curve_store.RANDOM_PLACEMENT]
CORRELATION_EXTREME_FRACTION = 0.25
CORRELATION_BIN             = 10
CORRELATION_SEED             = 123   # fixed so every condition's social layer is reproducible

# Simulation i reseeds `random` and `np.random` with RUN_SEED + i, so every condition and the
# no-quarantine run start simulation i from the same infected group and seed set.
RUN_SEED = 2026

STORE_PATH = "correlation_cost.pkl"
SAVE_PATH  = "capstone_result_figures/correlation_cost.pdf"

NO_QUARANTINE_KEY  = "no-quarantine"
# (color, linestyle) per CORRELATION_CONDITIONS entry, chosen to stay legible in print and
# for color-blind readers. Colors are Okabe-Ito (a color-blind-safe palette). Line style
# repeats the correlation sign: solid for the positively aligned cells (high/high,
# low/low), dashed for the negatively aligned ones. Random placement, the no-correlation
# baseline, is a neutral black dash-dot line. The reddish-purple/green pair is the closest
# under deuteranopia, so those two always differ in line style as well.
CONDITION_STYLES = [
    ("#0072B2", "-"),    # high social / high contact   blue
    ("#D55E00", "--"),   # high social / low contact    vermilion
    ("#009E73", "--"),   # low social / high contact    bluish green
    ("#CC79A7", "-"),    # low social / low contact     reddish purple
    ("black",   "-."),   # random placement             baseline
]
NO_QUARANTINE_STYLE = ("0.55", ":")
TERM_TITLES = ("Infection Term", "Edge-Loss Term")
INSET_STEPS = 20   # the inset zooms on timesteps 0 .. INSET_STEPS-1
# Inset (x0, y0, width, height) in axes fraction, one per TERM_TITLES panel. The main y-axis
# is [0, 1] (each term is capped at 1), so y0 and height are also cost values: each box sits
# in empty space after day 20, above the no-quarantine mean (infection) or below the
# quarantine means (edge loss).
INSET_BOUNDS = ((0.36, 0.60, 0.62, 0.37), (0.36, 0.06, 0.62, 0.35))
# Inset y-min per panel; None fits it to the mean curves. The edge-loss inset starts at 0.4
# to zoom on the quarantine curves' peak, leaving out the no-quarantine line at 0.
INSET_YMINS = (None, 0.4)


# ── correlation conditions (same as drive_seed_selection.py) ─────────────────
def _social_for_condition(contact, social, social_group, contact_group):
    """Relabel `social` onto `contact`'s nodes for one (social, contact) high/low cell, or at
    random for cost_curve_store.RANDOM_PLACEMENT, as drive_seed_selection._social_for_condition
    does. The contact layer is held fixed and the SOCIAL layer is relabeled, so the group
    arguments swap relative to partial_rank_mapping's names (its G is the fixed reference and
    its H the graph being relabeled)."""
    if (social_group, contact_group) == cost_curve_store.RANDOM_PLACEMENT:
        relabeled, _ = Correlate3.random_mapping(G=contact, H=social, random_seed=CORRELATION_SEED)
        return relabeled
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

    Each simulation is ONE Simulate_SIR call over all asm.T steps: the contact network, who
    is quarantining, and who is informed carry through the whole run, so an edge comes back
    only when that person's own quarantine ends (q = asm.q), never at an artificial boundary.

    quarantine=True: q = asm.q, with information spreading on `social` from a fixed set of
    asm.K random seeds for the whole run. quarantine=False: q = False and no seeds."""
    if any(any(c) for c in asm.infection_candidates):
        raise ValueError("introduced_infections injects infections mid-run, which a single "
                         "Simulate_SIR call over T steps cannot do; set its fraction to 0")

    nodes = list(asm.initial_contact.nodes())
    infection_curves, edge_curves = [], []
    for i in range(asm.num_simulations):
        print(f"  simulation {i}")
        random.seed(RUN_SEED + i)
        np.random.seed(RUN_SEED + i)
        state = asm.make_initial_state(asm.initial_contact)
        # Drawn with or without quarantine so both use the same random streams afterwards.
        seed_set = random.sample(nodes, asm.K)

        results = SIR.Simulate_SIR(
            contact_network=deepcopy(asm.initial_contact), social_network=deepcopy(social),
            T=asm.T,
            beta=asm.global_betas[i], gamma=asm.gamma, mu=asm.mu, init=asm.init,
            q=asm.q if quarantine else False,
            adherence=asm.adherence,
            begin_q=0,
            seeds=seed_set if quarantine else None,
            initial_state_dict=state,
        )
        dynamics = results[4]
        live_edges = [list(edges) for edges in results[10]]
        assert len(dynamics) == len(live_edges) == asm.T

        newly_infected = []
        infection_terms, edge_terms = [], []
        for t in range(asm.T):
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
            print(f"\n[correlation-cost] quarantine, {cost_curve_store._condition_label(cond)} "
                  f"(measured r = {measured[cond]:.3f})")
            curves[cond] = run_sirs(social, quarantine=True)

    results = {
        "curves": curves,   # key -> (infection_terms, edge_terms), each (num_simulations, T)
        "measured_correlation": measured,
        "settings": {"T": asm.T, "K": asm.K, "n": asm.n,
                     "q": asm.q, "num_simulations": asm.num_simulations,
                     "contact_bin": CORRELATION_BIN, "run_seed": RUN_SEED},
    }
    with open(store_path, "wb") as f:
        pickle.dump(results, f)
    print(f"[stored] {store_path}")
    return results


# ── plotting ──────────────────────────────────────────────────────────────────
def _plot_band(ax, curves, color, linestyle, label, linewidth=2.2, band_alpha=0.12):
    mean, std = curves.mean(axis=0), curves.std(axis=0)
    time = np.arange(len(mean))
    ax.plot(time, mean, color=color, linestyle=linestyle, linewidth=linewidth, label=label, zorder=3)
    ax.fill_between(time, mean - std, mean + std, color=color, alpha=band_alpha, zorder=1)


def _add_inset(ax, series, bounds, ymin=None, steps=INSET_STEPS):
    """Zoom on the first `steps` timesteps. The y-range fits the mean curves only (or starts
    at `ymin` if given), so the std bands may be clipped (and are drawn fainter); that keeps
    the means at full resolution."""
    inset = ax.inset_axes(bounds)
    means = []
    for curves, color, linestyle in series:
        _plot_band(inset, curves, color, linestyle, None, linewidth=1.8, band_alpha=0.05)
        means.append(curves.mean(axis=0)[:steps])
    lo, hi = np.min(means), np.max(means)
    pad = 0.05 * (hi - lo) or 0.01
    y_lo = lo - pad if ymin is None else ymin
    y_hi = hi + pad
    inset.set_xlim(0, steps - 1)
    inset.set_ylim(y_lo, y_hi)
    inset.set_xticks(range(0, steps, 5))
    inset.tick_params(labelsize=11)
    inset.grid(True, linewidth=0.3)
    # The zoom box is the inset's region cut to the main panel's y-range, which the inset's
    # can extend past (its padding below 0). Call after ax.set_ylim.
    main_lo, main_hi = ax.get_ylim()
    box_lo, box_hi = max(y_lo, main_lo), min(y_hi, main_hi)
    ax.indicate_inset((0, box_lo, steps - 1, box_hi - box_lo), inset_ax=inset,
                      edgecolor="0.4", alpha=0.6)


def plot_correlation_cost(results, save_path=SAVE_PATH):
    """Left: infection term over time; right: edge-loss term over time. Each panel has one
    curve per correlation condition (with quarantine) and one dashed no-quarantine curve."""
    curves = results["curves"]

    fig, axes = plt.subplots(1, 2, figsize=(20, 7.5), constrained_layout=True)
    for k, (ax, title) in enumerate(zip(axes, TERM_TITLES)):
        series = []   # (curves, color, linestyle), reused by the inset
        for cond, (color, linestyle) in zip(CORRELATION_CONDITIONS, CONDITION_STYLES):
            if cond not in curves:
                continue
            label = f"Quarantine, {cost_curve_store._condition_label(cond)}"
            _plot_band(ax, curves[cond][k], color, linestyle, label)
            series.append((curves[cond][k], color, linestyle))
        if NO_QUARANTINE_KEY in curves:
            color, linestyle = NO_QUARANTINE_STYLE
            _plot_band(ax, curves[NO_QUARANTINE_KEY][k], color, linestyle,
                       "No quarantine (any condition)")
            series.append((curves[NO_QUARANTINE_KEY][k], color, linestyle))

        ax.set_xlabel("Time (in days)")
        ax.set_ylabel("Weighted cost term")
        ax.set_title(title)
        ax.set_ylim(0, 1)   # each term is capped at 1
        ax.grid(True, linewidth=0.4)
        _add_inset(ax, series, INSET_BOUNDS[k], INSET_YMINS[k])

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
