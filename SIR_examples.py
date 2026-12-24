# Paper figures from this file: Fig 4a-4d and Fig 5d.
# Run from the repo root: uncomment the figure calls under __main__, then `python SIR_examples.py`.
# PDFs are written to result_figures/.

import networkx as nx
import SIR
import correlated_graphs
import matplotlib.pyplot as plt
from copy import deepcopy
import pickle
import numpy as np
import pandas as pd
import random
import find_seeds
from mpl_toolkits.axes_grid1.inset_locator import inset_axes, mark_inset, zoomed_inset_axes
from collections import defaultdict


# Global matplotlib settings for publication-quality figures
plt.rcParams.update({
    "font.size": 18,
    "axes.titlesize": 22,
    "axes.labelsize": 20,
    "xtick.labelsize": 16,
    "ytick.labelsize": 16,
    "legend.fontsize": 16,
    "lines.linewidth": 2.5,
})

# Consistent figure size for all plots (suitable for Overleaf inclusion)
FIGURE_SIZE_LINE = (10, 6)
FIGURE_SIZE_BAR = (14, 8)

n = 200
T = 100
NUM_SEEDS = 20

beta = 0.15 # Infection rate
gamma = 0.07 # Recovery rate
mu = 0.05 # Immunity loss rate
init = 0.05 # Initial infected portion

contact_network = nx.erdos_renyi_graph(n=n, p=0.05, seed=42)
n_contact = contact_network.number_of_nodes()

social_network = correlated_graphs.create_social_graph(contact_network, nE = 2 * n_contact)[0]
social_network = social_network.to_directed()

# Fixed initial infected group (reviewer request).
#   True:  every trial of every experiment below starts from the SAME group of initially infected
#          individuals. INITIAL_STATE_DICT is built once here by SIR.fixed_initial_state and passed as
#          Simulate_SIR's initial_state_dict, so the spread across trials (the std bands) comes from the
#          epidemic and information dynamics, not from which nodes were infected at t = 0. Paired
#          comparisons (e.g. quarantine vs. no quarantine) also start from identical conditions.
#   False: INITIAL_STATE_DICT is None and each trial draws a fresh random infected group from init
#          (each node infected with probability init), as before this option existed.
# Change INITIAL_INFECTED_SEED to pick a different group (it stays the same in every trial).
FIX_INITIAL_INFECTED = True
INITIAL_INFECTED_SEED = 42
INITIAL_STATE_DICT = (SIR.fixed_initial_state(contact_network, init, seed=INITIAL_INFECTED_SEED)
                      if FIX_INITIAL_INFECTED else None)

def informed_vs_noninformed(plot_data=False):
    T_runs = []
    Y_runs_informed = []
    Y_runs_noninformed = []

    num_trials = 25

    for _ in range(num_trials):
        data_inf = SIR.Simulate_SIR(
            contact_network=deepcopy(contact_network),
            social_network=deepcopy(social_network),
            T=T, 
            beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT,
            q=True
        )[2]
        T_runs.append(data_inf[0])
        Y_runs_informed.append(data_inf[1])

        data_noninf = SIR.Simulate_SIR(
            contact_network=deepcopy(contact_network),
            social_network=deepcopy(social_network),
            T=T, 
            beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT,
            q=False
        )[2]
        Y_runs_noninformed.append(data_noninf[1])

    x = T_runs[0]

    y_informed = np.array(Y_runs_informed)
    y_noninformed = np.array(Y_runs_noninformed)

    mean_inf = np.mean(y_informed, axis=0)
    std_inf = np.std(y_informed, axis=0)

    mean_noninf = np.mean(y_noninformed, axis=0)
    std_noninf = np.std(y_noninformed, axis=0)

    if plot_data:
        fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)
        ax.plot(x, mean_inf, label='With quarantine', color='blue')
        ax.fill_between(x, mean_inf - std_inf, mean_inf + std_inf, color='blue', alpha=0.3)

        ax.plot(x, mean_noninf, label='Without quarantine', color='red')
        ax.fill_between(x, mean_noninf - std_noninf, mean_noninf + std_noninf, color='red', alpha=0.3)

        ax.set_xlabel('Time (days)')
        ax.set_ylabel('# of Infected')
        ax.set_title('SIR with Permanent Quarantine')
        ax.legend()
        ax.grid(True)

        plt.tight_layout()
        plt.savefig('result_figures/informed_vs_noninformed.pdf', bbox_inches='tight')
        plt.close()

    return (x, mean_inf, std_inf), (x, mean_noninf, std_noninf)

def const_quarantines(plot_data=False):
    quarantine_constant = 14
    num_trials = 25

    T_runs = []
    Y_runs_quarantine = []
    Y_runs_noquarantine = []

    adherence = 1.0

    for _ in range(num_trials):
        data1 = SIR.Simulate_SIR(
            contact_network=deepcopy(contact_network),
            social_network=deepcopy(social_network),
            T=T, seeds=NUM_SEEDS,
            beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT,
             q=quarantine_constant, adherence=adherence
        )[2]
        T_runs.append(data1[0])
        Y_runs_quarantine.append(data1[1])

        data2 = SIR.Simulate_SIR(
            contact_network=deepcopy(contact_network),
            social_network=deepcopy(social_network),
            T=T, 
            beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT,
             q=False
        )[2]
        Y_runs_noquarantine.append(data2[1])

    x = T_runs[0]
    y_q = np.array(Y_runs_quarantine)
    y_noq = np.array(Y_runs_noquarantine)

    mean_q = np.mean(y_q, axis=0)
    std_q = np.std(y_q, axis=0)

    mean_noq = np.mean(y_noq, axis=0)
    std_noq = np.std(y_noq, axis=0)

    if plot_data:
        fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)
        ax.plot(x, mean_q, label=f'With constant quarantine (q={quarantine_constant})', color='blue')
        ax.fill_between(x, mean_q - std_q, mean_q + std_q, color='blue', alpha=0.3)

        ax.plot(x, mean_noq, label='Without quarantine', color='red')
        ax.fill_between(x, mean_noq - std_noq, mean_noq + std_noq, color='red', alpha=0.3)

        ax.set_xlabel('Time (days)')
        ax.set_ylabel('# of Infected')
        ax.set_title('SIR with Constant Quarantine')
        ax.legend()
        ax.grid(True)

        plt.tight_layout()
        plt.savefig('result_figures/const_quarantines.pdf', bbox_inches='tight')
        plt.close()

    return (x, mean_q, std_q), (x, mean_noq, std_noq)

def normal_dist_quarantines(plot_data=False, num_trials=25):

    T_runs = []
    Y_runs_normal = []
    Y_runs_noquarantine = []

    adherence = 1.0

    for _ in range(num_trials):
        data1 = SIR.Simulate_SIR(
            contact_network=deepcopy(contact_network),
            social_network=deepcopy(social_network),
            T=T, seeds=NUM_SEEDS,
            beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT,
             q=True, adherence=adherence
        )[2]
        T_runs.append(data1[0])
        Y_runs_normal.append(data1[1])

        data2 = SIR.Simulate_SIR(
            contact_network=deepcopy(contact_network),
            social_network=deepcopy(social_network),
            T=T, 
            beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT,
             q=False
        )[2]
        Y_runs_noquarantine.append(data2[1])

    x = T_runs[0]
    y_norm = np.array(Y_runs_normal)
    y_noq = np.array(Y_runs_noquarantine)

    mean_norm = np.mean(y_norm, axis=0)
    std_norm = np.std(y_norm, axis=0)

    mean_noq = np.mean(y_noq, axis=0)
    std_noq = np.std(y_noq, axis=0)

    if plot_data:
        fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)
        ax.plot(x, mean_norm, label='With Normal Dist. Quarantine', color='blue')
        ax.fill_between(x, mean_norm - std_norm, mean_norm + std_norm, color='blue', alpha=0.3)

        ax.plot(x, mean_noq, label='Without Quarantine', color='red')
        ax.fill_between(x, mean_noq - std_noq, mean_noq + std_noq, color='red', alpha=0.3)

        ax.set_xlabel('Time (days)')
        ax.set_ylabel('# of Infected')
        ax.set_title('SIR with Normally Distributed Quarantine')
        ax.legend()
        ax.grid(True)

        plt.tight_layout()
        plt.savefig('result_figures/normal_dist_quarantines.pdf', bbox_inches='tight')
        plt.close()

    return (x, mean_norm, std_norm), (x, mean_noq, std_noq)

# Fig 4a: probability of a social edge per Jaccard-similarity bin (jaccard_similarity.pdf).
def jaccard_similarity(num_runs=20, bins=10, plot_data=False):
    # Erdos-Renyi contact network of density 0.05 (module-level contact_network)
    contact_graph = contact_network

    all_bin_means = []

    for _ in range(num_runs):
        social_graph, sim = correlated_graphs.create_social_graph(
            contact_graph,
            nE=2 * contact_graph.number_of_edges()
        )
        I = social_graph.to_undirected()

        data = [(sim[pair], int(I.has_edge(*pair))) for pair in sim]
        df = pd.DataFrame(data, columns=['similarity', 'edge'])

        df['bin'] = pd.cut(df['similarity'], bins=bins)
        bin_means = df.groupby('bin')['edge'].mean()
        all_bin_means.append(bin_means.values)

    all_bin_means = np.array(all_bin_means)

    mean_bin_means = np.mean(all_bin_means, axis=0)
    std_bin_means = np.std(all_bin_means, axis=0)

    bin_labels = bin_means.index.astype(str)

    if plot_data:
        x = np.arange(len(bin_labels))

        fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)

        ax.bar(
            x,
            mean_bin_means,
            yerr=std_bin_means,
            capsize=6,
            alpha=0.85,
            edgecolor="black",
            linewidth=1.3
        )

        ax.set_title(
            "Correlation Between Social and Contact Networks",
            pad=20
        )

        ax.set_xlabel("Jaccard Similarity Bin")
        ax.set_ylabel("Probability of Edge Existence")

        ax.set_xticks(x)
        ax.set_xticklabels(bin_labels, rotation=45)

        ax.grid(axis="y", linestyle="--", alpha=0.4)

        plt.tight_layout()
        plt.savefig('result_figures/jaccard_similarity.pdf', bbox_inches='tight')
        plt.close()

    return df, bin_means

# Fig 4b: infections under random vs. degree-based seed selection (random_vs_nonrandom_seeds.pdf).
def random_vs_nonrandom_seeds(num_comparisons, plot_data=False):
    num_trials = 50

    infections_random = []
    infections_nonrandom = []

    degree_dict = dict(contact_network.degree())
    sorted_nodes = sorted(degree_dict, key=degree_dict.get, reverse=True)

    random_seeds = [
        random.choice(list(contact_network.nodes()))
        for _ in range(num_comparisons)
    ]

    non_random_seeds = find_seeds.find_seed_set(
        social_graph=deepcopy(contact_network),
        num_seeds=num_comparisons,
        exponent=20 # Strictly degree-based
    )

    for i in range(1, num_comparisons + 1):
        inner_random_avg = []
        for _ in range(num_trials):
            data_random = SIR.Simulate_SIR(
                contact_network=deepcopy(contact_network),
                social_network=deepcopy(social_network),
                T=T,
                beta=beta,
                gamma=gamma,
                mu=mu,
                init=init,
                initial_state_dict=INITIAL_STATE_DICT,
                q=100,
                adherence=1.0,
                seeds=random_seeds[:i]
            )[2]
            inner_random_avg.append(np.mean(data_random[1]))

        infections_random.append(inner_random_avg)

        inner_nonrandom_avg = []
        for _ in range(num_trials):
            data_nonrandom = SIR.Simulate_SIR(
                contact_network=deepcopy(contact_network),
                social_network=deepcopy(social_network),
                T=T,
                beta=beta,
                gamma=gamma,
                mu=mu,
                init=init,
                initial_state_dict=INITIAL_STATE_DICT,
                q=100,
                adherence=1.0,
                seeds=non_random_seeds[:i]
            )[2]
            inner_nonrandom_avg.append(np.mean(data_nonrandom[1]))

        infections_nonrandom.append(inner_nonrandom_avg)

    avg_infections_random = np.array(
        [np.mean(run) for run in infections_random]
    )
    std_infections_random = np.array(
        [np.std(run) for run in infections_random]
    )

    avg_infections_nonrandom = np.array(
        [np.mean(run) for run in infections_nonrandom]
    )
    std_infections_nonrandom = np.array(
        [np.std(run) for run in infections_nonrandom]
    )

    if plot_data:
        x = np.arange(1, num_comparisons + 1)
        width = 0.35

        fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)

        ax.bar(
            x - width / 2,
            avg_infections_random,
            width,
            yerr=std_infections_random,
            capsize=6,
            label="Random Seeds",
            color="orange",
            alpha=0.75
        )

        ax.bar(
            x + width / 2,
            avg_infections_nonrandom,
            width,
            yerr=std_infections_nonrandom,
            capsize=6,
            label="Non-Random Seeds",
            color="blue",
            alpha=0.75
        )

        y_max = max(
            np.max(avg_infections_random + std_infections_random),
            np.max(avg_infections_nonrandom + std_infections_nonrandom)
        )

        y_min = min(
            np.min(avg_infections_random - std_infections_random),
            np.min(avg_infections_nonrandom - std_infections_nonrandom)
        )

        ax.set_ylim(y_min - 1, y_max + 1)

        ax.set_xlabel("Number of Seeds")
        ax.set_ylabel("# of Infected")
        ax.set_title("Random vs Degree-Based Seed Selection")

        ax.legend(frameon=False)
        ax.grid(axis="y", linestyle="--", alpha=0.6)

        plt.tight_layout()
        plt.savefig('result_figures/random_vs_nonrandom_seeds.pdf', bbox_inches='tight')
        plt.close()

    return (
        (x, avg_infections_random, std_infections_random),
        (x, avg_infections_nonrandom, std_infections_nonrandom),
    )

def compare_infections_adherence(adherence, plot_data=False):
    num_trials = 25

    T_runs = []
    Y_runs_full_adherence = []
    Y_runs_partial_adherence = []

    for i in range(num_trials):
        data1 = SIR.Simulate_SIR(
            contact_network=deepcopy(contact_network),
            social_network=deepcopy(social_network),
            T=T, num_seeds=NUM_SEEDS,
            beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT, q="r"
        )[2]
        T_runs.append(data1[0])
        Y_runs_full_adherence.append(data1[1])

        data2 = SIR.Simulate_SIR(
            contact_network=deepcopy(contact_network),
            social_network=deepcopy(social_network),
            T=T, num_seeds=NUM_SEEDS,
            beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT, q="r", adherence=adherence
        )[2]
        Y_runs_partial_adherence.append(data2[1])

    x = T_runs[0]
    y_full = np.array(Y_runs_full_adherence)
    y_partial = np.array(Y_runs_partial_adherence)

    mean_full = np.mean(y_full, axis=0)
    std_full = np.std(y_full, axis=0)

    mean_partial = np.mean(y_partial, axis=0)
    std_partial = np.std(y_partial, axis=0)

    if plot_data:
        fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)
        ax.plot(x, mean_full, label=f'With full adherence', color='blue')
        ax.fill_between(x, mean_full - std_full, mean_full + std_full, color='blue', alpha=0.3)

        ax.plot(x, mean_partial, label='With partial adherence', color='red')
        ax.fill_between(x, mean_partial - std_partial, mean_partial + std_partial, color='red', alpha=0.3)

        ax.set_xlabel('Time (days)')
        ax.set_ylabel('# of Infected')
        ax.set_title('SIR with Constant Quarantine')
        ax.legend()
        ax.grid(True)

        plt.tight_layout()
        plt.savefig('result_figures/compare_infections_adherence.pdf', bbox_inches='tight')
        plt.close()

    return (x, mean_full, std_full), (x, mean_partial, std_partial)

def r_quarantine(plot_data=False):
    num_trials = 25

    T_runs = []
    Y_runs_r_quarantine = []
    Y_runs_noquarantine = []

    for _ in range(num_trials):
        data1 = SIR.Simulate_SIR(
            contact_network=deepcopy(contact_network),
            social_network=deepcopy(social_network),
            T=T, seeds=NUM_SEEDS,
            beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT,
             q="r", adherence=1.0
        )[2]
        T_runs.append(data1[0])
        Y_runs_r_quarantine.append(data1[1])

        data2 = SIR.Simulate_SIR(
            contact_network=deepcopy(contact_network),
            social_network=deepcopy(social_network),
            T=T, 
            beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT,
             q=False
        )[2]
        Y_runs_noquarantine.append(data2[1])

    x = T_runs[0]
    y_rq = np.array(Y_runs_r_quarantine)
    y_noq = np.array(Y_runs_noquarantine)

    mean_rq = np.mean(y_rq, axis=0)
    std_rq = np.std(y_rq, axis=0)

    mean_noq = np.mean(y_noq, axis=0)
    std_noq = np.std(y_noq, axis=0)

    if plot_data:
        fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)
        ax.plot(x, mean_rq, label='With quarantine', color='blue')
        ax.fill_between(x, mean_rq - std_rq, mean_rq + std_rq, color='blue', alpha=0.3)

        ax.plot(x, mean_noq, label='Without quarantine', color='red')
        ax.fill_between(x, mean_noq - std_noq, mean_noq + std_noq, color='red', alpha=0.3)

        ax.set_xlabel('Time (days)')
        ax.set_ylabel('# of Infected')
        ax.set_title('SIR with Quarantine Until Recovery')
        ax.legend()
        ax.grid(True)

        plt.show()
        plt.tight_layout()
        plt.savefig('result_figures/r_quarantine.pdf', bbox_inches='tight')
        plt.close()

    return (x, mean_rq, std_rq), (x, mean_noq, std_noq)

def permanent_quarantine(plot_data=False, num_trials=25):

    T_runs = []
    Y_runs_quarantine = []
    Y_runs_noquarantine = []

    for _ in range(num_trials):
        data1 = SIR.Simulate_SIR(
            contact_network=deepcopy(contact_network),
            social_network=deepcopy(social_network),
            T=T, seeds=NUM_SEEDS,
            beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT,
             q=T, adherence=1.0
        )[2]
        T_runs.append(data1[0])
        Y_runs_quarantine.append(data1[1])

        data2 = SIR.Simulate_SIR(
            contact_network=deepcopy(contact_network),
            social_network=deepcopy(social_network),
            T=T, 
            beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT,
             q=False
        )[2]
        Y_runs_noquarantine.append(data2[1])

    x = T_runs[0]
    y_q = np.array(Y_runs_quarantine)
    y_noq = np.array(Y_runs_noquarantine)
    mean_q = np.mean(y_q, axis=0)
    std_q = np.std(y_q, axis=0)
    mean_noq = np.mean(y_noq, axis=0)
    std_noq = np.std(y_noq, axis=0)

    if plot_data:
        fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)
        ax.plot(x, mean_q, label='With quarantine', color='blue')
        ax.fill_between(x, mean_q - std_q, mean_q + std_q, color='blue', alpha=0.3)
        ax.plot(x, mean_noq, label='Without quarantine', color='red')
        ax.fill_between(x, mean_noq - std_noq, mean_noq + std_noq, color='red', alpha=0.3)
        ax.set_xlabel('Time (days)')
        ax.set_ylabel('# of Infected')
        ax.set_title('SIR with Permanent Quarantine')
        ax.legend()
        ax.grid(True)

        plt.tight_layout()
        plt.savefig('result_figures/permanent_quarantine.pdf', bbox_inches='tight')
        plt.close()

    return (x, mean_q, std_q), (x, mean_noq, std_noq)

def fj_quarantine(num_trials=25):

    T_runs = []
    Y_runs_fj = []

    for _ in range(num_trials):
        data = SIR.Simulate_SIR(
            contact_network=deepcopy(contact_network),
            social_network=deepcopy(social_network),
            T=T, seeds=NUM_SEEDS,
            beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT,
            q_mech=("FJ", 1.25), q=True, adherence=1.0
        )[2]
        T_runs.append(data[0])
        Y_runs_fj.append(data[1])

    x = T_runs[0]
    mean_fj = np.mean(np.array(Y_runs_fj), axis=0)
    std_fj = np.std(np.array(Y_runs_fj), axis=0)

    return (x, mean_fj, std_fj)

FJ_ALPHA = 0.02   # FJ inertia for fj_belief_distribution (see SIR.fj_belief_update)

def fj_belief_distribution(plot_data=False, num_trials=25, times=(0, T // 2, T),
                           alpha=FJ_ALPHA, num_points=401):
    """Distribution of FJ beliefs x_i (how informed each person is) at each step in `times`,
    with the module's default parameters: T, NUM_SEEDS seeds and the social network above.
    Drawn as the fraction of people whose belief is at least x, which needs no binning.
    On this network most beliefs sit near 0, so histogram bins mostly show noise.

    Plain FJ (alpha = 1) settles within about 8 steps on this network, so t = T/2 and t = T
    would look the same. With inertia alpha, each belief moves only alpha of the way to its
    FJ target per step. That leaves the final beliefs unchanged but spreads the approach
    over about 1/alpha times as many steps. At alpha = 0.02, beliefs are roughly halfway at
    T/2 and roughly 80% of the way at T.

    The belief field is the one Simulate_SIR uses with q_mech=("FJ", kappa), begin_q=0 and
    fj_alpha=alpha. Seeds are pinned at 1 and everyone else starts at 0; each step is
    SIR.fj_belief_update.
    The field depends only on the social network and the seeds, never on the epidemic or
    on kappa (kappa only sets the adoption draw x_i**kappa), so it is stepped directly
    rather than through Simulate_SIR, which does not return it.

    Each trial draws a new seed set, as Simulate_SIR does for seeds=NUM_SEEDS
    (find_seeds.find_seed_set, probability proportional to social degree^2). Each curve is
    the mean +/- std over the trials.
    Returns (x_grid, {t: (mean, std)}), the fraction of people with belief >= x_grid."""
    times = tuple(sorted(times))
    grid = np.linspace(0, 1, num_points)
    fractions = {t: [] for t in times}

    for _ in range(num_trials):
        social = deepcopy(social_network)   # find_seed_set tags the seeds on the graph
        seeds = set(find_seeds.find_seed_set(social, num_seeds=NUM_SEEDS, exponent=2))
        x = {node: (1.0 if node in seeds else 0.0) for node in social.nodes()}
        for t in range(times[-1] + 1):
            if t in fractions:
                beliefs = np.sort(list(x.values()))
                at_least = len(beliefs) - np.searchsorted(beliefs, grid, side='left')
                fractions[t].append(at_least / len(beliefs))
            x = SIR.fj_belief_update(social, x, seeds, alpha)

    stats = {t: (np.mean(fractions[t], axis=0), np.std(fractions[t], axis=0)) for t in times}

    if plot_data:
        # One blue, light to dark as time goes on; line styles tell the curves apart in print.
        colors = plt.cm.Blues(np.linspace(0.45, 0.95, len(times)))
        linestyles = [':', '--', '-', '-.']
        fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)
        for i, t in enumerate(times):
            mean, std = stats[t]
            ax.plot(grid, mean, color=colors[i], linestyle=linestyles[i % len(linestyles)],
                    label=f"$t = {t}$")
            ax.fill_between(grid, np.clip(mean - std, 0, None), mean + std,
                            color=colors[i], alpha=0.15)
        ax.set_xlabel("Belief $x$")
        ax.set_ylabel("Fraction with belief $\\geq x$")
        ax.set_title(f"FJ Belief Distribution")
        # Past 0.5 the curves only hold the seeds' flat 10% (their beliefs are pinned at 1).
        ax.set_xlim(0, 0.5)
        ax.set_ylim(0, None)
        ax.legend()
        ax.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('result_figures/fj_belief_distribution.pdf', bbox_inches='tight')
        plt.close(fig)

    return grid, stats

# Fig 4d: infections under no, permanent, Gaussian and FJ quarantine (all_quarantine_strategies.pdf).
def plot_all_quarantine(num_trials=25):
    # --- Load data ---
    data_perm, data_noq = permanent_quarantine(num_trials=num_trials)
    data_gauss, _ = normal_dist_quarantines(num_trials=num_trials)
    data_fj = fj_quarantine(num_trials=num_trials)

    # Convert x to numpy array (all x are the same)
    x = np.array(data_noq[0])

    # Store results: (mean_vals, std_vals)
    results = {
        "No Quarantine": (np.array(data_noq[1]), np.array(data_noq[2])),
        "Permanent Quarantine": (np.array(data_perm[1]), np.array(data_perm[2])),
        "Gaussian Quarantine": (np.array(data_gauss[1]), np.array(data_gauss[2])),
        "FJ Quarantine": (np.array(data_fj[1]), np.array(data_fj[2])),
    }

    colors = ['blue', 'green', 'purple', 'orange']

    fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)

    # --- Plot main curves ---
    for i, (label, (mean_vals, std_vals)) in enumerate(results.items()):
        mean_vals = np.array(mean_vals)
        std_vals = np.array(std_vals)

        ax.plot(x, mean_vals, label=label, color=colors[i])
        ax.fill_between(
            x,
            mean_vals - std_vals,
            mean_vals + std_vals,
            color=colors[i],
            alpha=0.3
        )

    # --- Main plot labels ---
    ax.set_xlabel("Time (days)")
    ax.set_ylabel("# of Infected")
    ax.set_title("SIRS Infections Under Different Quarantine Strategies")

    ax.legend(
        loc="upper right",
    )

    ax.grid(True, linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.savefig('result_figures/all_quarantine_strategies.pdf', bbox_inches='tight')
    plt.close()

    return results

# Plot SIRS infection curve from Reality Commons coupled social-contact network
# Dataset: Social Evolution: survey + proximity data
def rc():
    beta = None

    # NOTE: For now, assume the most susceptible individuals 
    # are those around the highest degree nodes (across iterations)
    # Accumulate degree across all networks
    degree_totals = defaultdict(int)

    for i in range(1, 20):  # [1, 19] inclusive
        G = nx.read_gml(f"rc_contact_network_bin{i}.gml")
        for node, deg in G.degree():
            degree_totals[node] += deg

    # Sort by total degree descending, return as list (0th = most connected)
    ranking = sorted(degree_totals, key=lambda n: degree_totals[n], reverse=True)

    # Set beta for each node inversely proportional to degree rank: beta[i] = n / (rank[i] + 1)
    beta = np.array([n / (ranking.index(node) + 1) for node in sorted(ranking)])

    rc_social = nx.read_gml('capstone_proj_data/rc_social_network.gml')
    # 15 is a well-connected bin
    rc_contact = nx.read_gml('capstone_proj_data/rc_contact_network_bin10.gml')

    # Compare social_network and contact_network nodes to ensure they are aligned
    social_nodes = set(rc_social.nodes())
    contact_nodes = set(rc_contact.nodes())

    # Reorder social and contact network nodes to be sequential integers starting from 0 (if not already)
    mapping_social = {node: i for i, node in enumerate(sorted(social_nodes))}
    mapping_contact = {node: i for i, node in enumerate(sorted(contact_nodes))}
    rc_social = nx.relabel_nodes(rc_social, mapping_social)
    rc_contact = nx.relabel_nodes(rc_contact, mapping_contact)

    # Obtain weighted adjacency matrix from social network for activation probabilities
    A_weighted = nx.to_numpy_array(rc_social, weight='weight')

    # Fixed initial infected group (see FIX_INITIAL_INFECTED): built on rc_contact's own nodes, since
    # INITIAL_STATE_DICT covers the module-level contact_network instead
    rc_initial_state = (SIR.fixed_initial_state(rc_contact, init, seed=INITIAL_INFECTED_SEED)
                        if FIX_INITIAL_INFECTED else None)

    # Obtain infection curve from simulation data
    data = SIR.Simulate_SIR(
        contact_network=rc_contact,
        social_network=rc_social,
        T=T, beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=rc_initial_state, seeds=NUM_SEEDS,
        q=True, adherence=1.0, lt_threshold=None, p=A_weighted
    )[2]

    # Plot data
    x = data[0]
    y = data[1]
    fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)
    ax.plot(x, y, label='Infected', color='blue')
    ax.set_xlabel('Time (days)')
    ax.set_ylabel('# of Infected')
    ax.set_title('SIR Simulation on Reality Commons Network')
    ax.legend()
    ax.grid(True)
    plt.tight_layout()
    plt.savefig('result_figures/rc_sir_simulation.pdf', bbox_inches='tight')
    plt.show()
    plt.close()

# Plot newly infected curve
def plot_newly_infected():
    num_trials = 5
    q = False

    def given_at_time(time, sirs_dynamics, contact_graph):
        if time > 0:
            return sum(1 for node in contact_graph.nodes()
                       if sirs_dynamics[time][node] == 1 and sirs_dynamics[time-1][node] != 1)
        else:
            return sum(1 for node in contact_graph.nodes()
                       if sirs_dynamics[time][node] == 1)

    all_trials = []
    for _ in range(num_trials):
        cn_copy = deepcopy(contact_network)
        sn_copy = deepcopy(social_network)

        state_dynamics = SIR.Simulate_SIR(
            contact_network=cn_copy,
            social_network=sn_copy,
            T=T, beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT,
            q=q, adherence=1.0, seeds=NUM_SEEDS
        )[4]

        y = [given_at_time(t, state_dynamics, cn_copy) for t in range(T)]
        all_trials.append(y)

    arr  = np.array(all_trials)
    mean = arr.mean(axis=0)
    std  = arr.std(axis=0)
    x    = np.arange(T)

    fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)
    ax.plot(x, mean, color='orange', linewidth=2.5, label='Newly Infected (mean)')
    ax.fill_between(x, mean - std, mean + std, color='orange', alpha=0.20, label='±1 std')

    ax.set_xlabel('Time (days)')
    ax.set_ylabel('# of Newly Infected')
    ax.set_title('Daily New Infections Under Quarantine Until Recovery')
    ax.legend()
    ax.grid(True, linewidth=0.4)
    plt.tight_layout()
    plt.savefig('result_figures/new_infections.pdf', bbox_inches='tight')
    plt.show()
    plt.close()

# Fig 4c: number of informed over time (proportion_informed.pdf).
def plot_information_dynamics(plot_data=False):
    split_point = 30
    num_trials = 25

    informed_runs = []

    for _ in range(num_trials):
        result = SIR.Simulate_SIR(
            contact_network=deepcopy(contact_network),
            social_network=deepcopy(social_network),
            T=T, beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT,
            q="r", adherence=1.0, begin_q=split_point,
            seeds=NUM_SEEDS
        )
        informed = result[8]
        informed_runs.append([len(informed[t]) for t in range(T)])

    informed_array = np.array(informed_runs)
    informed_mean = np.mean(informed_array, axis=0)
    informed_std = np.std(informed_array, axis=0)
    x = np.arange(T)

    if plot_data:
        fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)
        ax.plot(x, informed_mean, color='blue', label='Mean Informed')
        ax.fill_between(x, informed_mean - informed_std, informed_mean + informed_std,
                        color='blue', alpha=0.3)
        ax.axvline(split_point, color='gray', linestyle='dashed', label='Quarantine Begins')
        ax.set_xlabel("Time (days)")
        ax.set_ylabel("# of Informed")
        ax.set_title("Information Dynamics")
        ax.legend()
        ax.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('result_figures/proportion_informed.pdf', bbox_inches='tight')
        plt.close(fig)

    return x, informed_mean, informed_std

# Fig 5d: informed, infected and informed-infected over time (informed_infected_overlap.pdf).
def plot_informed_infected_overlap(plot_data=False, num_trials=25, begin_q=30):
    informed_runs = []
    infected_runs = []
    overlap_runs = []

    for _ in range(num_trials):
        result = SIR.Simulate_SIR(
            contact_network=deepcopy(contact_network),
            social_network=deepcopy(social_network),
            T=T, beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT,
            q="r", adherence=0.6, begin_q=begin_q,
            seeds=NUM_SEEDS
        )
        informed = result[8]
        informed_infected = result[7]
        infected = result[2][1]

        informed_runs.append([len(informed[t]) for t in range(T)])
        overlap_runs.append([len(informed_infected[t]) for t in range(T)])
        # Skip the pre-simulation count so infected aligns with the per-step informed/overlap series
        infected_runs.append(infected[1:T + 1])

    x = np.arange(T)

    # Proportions of the population
    informed_array = np.array(informed_runs) / n_contact
    infected_array = np.array(infected_runs) / n_contact
    overlap_array = np.array(overlap_runs) / n_contact

    informed_mean = np.mean(informed_array, axis=0)
    informed_std = np.std(informed_array, axis=0)

    infected_mean = np.mean(infected_array, axis=0)
    infected_std = np.std(infected_array, axis=0)

    overlap_mean = np.mean(overlap_array, axis=0)
    overlap_std = np.std(overlap_array, axis=0)

    if plot_data:
        fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)

        ax.plot(x, informed_mean, label='Informed', color='blue')
        ax.fill_between(x, informed_mean - informed_std, informed_mean + informed_std,
                        color='blue', alpha=0.3)

        ax.plot(x, infected_mean, label='Infected', color='red')
        ax.fill_between(x, infected_mean - infected_std, infected_mean + infected_std,
                        color='red', alpha=0.3)

        ax.plot(x, overlap_mean, label='Informed and Infected', color='green')
        ax.fill_between(x, overlap_mean - overlap_std, overlap_mean + overlap_std,
                        color='green', alpha=0.3)

        ax.axvline(begin_q, color='gray', linestyle='dotted', label='Quarantine Start')

        ax.set_xlabel('Time (days)')
        ax.set_ylabel('Proportion of Population')
        ax.set_title('Information and Infection Dynamics')
        ax.legend()
        ax.grid(True, alpha=0.3)

        plt.tight_layout()
        plt.savefig('result_figures/informed_infected_overlap.pdf', bbox_inches='tight')
        plt.close(fig)

    return (x, informed_mean, informed_std), (x, infected_mean, infected_std), (x, overlap_mean, overlap_std)

# Information vs. competing misinformation (SIR.Simulate_SIR(misinfo=True)), under both
# meeting rules, plus a no-misinformation reference. With misinformation on, every
# non-adherer (1 - adherence of the nodes) is a misinformation seed alongside
# misinfo_seeds, and the misinformed never quarantine.
def misinformation_dynamics(plot_data=False, num_trials=10, adherence=0.8, misinfo_seeds=NUM_SEEDS, begin_q=0):
    x = np.arange(T)
    scenarios = {"none": {}, "takeover": {"misinfo_mode": "takeover"}, "collide": {"misinfo_mode": "collide"}}
    results = {}
    for name, opts in scenarios.items():
        informed_runs, misinformed_runs, infected_runs = [], [], []
        for _ in range(num_trials):
            result = SIR.Simulate_SIR(
                contact_network=deepcopy(contact_network),
                social_network=deepcopy(social_network),
                T=T, beta=beta, gamma=gamma, mu=mu, init=init, initial_state_dict=INITIAL_STATE_DICT,
                q="r", adherence=adherence, begin_q=begin_q, seeds=NUM_SEEDS,
                misinfo=bool(opts), misinfo_seeds=misinfo_seeds, **opts
            )
            informed_runs.append([len(result[8][t]) for t in range(T)])
            misinformed_runs.append([len(result[11][t]) for t in range(T)])
            infected_runs.append(result[2][1][1:T + 1])
        results[name] = {key: (np.mean(runs, axis=0), np.std(runs, axis=0)) for key, runs in
                         (("informed", informed_runs), ("misinformed", misinformed_runs), ("infected", infected_runs))}

    if plot_data:
        fig, axes = plt.subplots(1, 3, figsize=(15, 4), sharey=True)
        for ax, name in zip(axes, scenarios):
            for key, color in (("informed", 'goldenrod'), ("misinformed", 'magenta'), ("infected", 'red')):
                if name == "none" and key == "misinformed":
                    continue
                mean, std = results[name][key]
                ax.plot(x, mean, color=color, label=key.capitalize())
                ax.fill_between(x, mean - std, mean + std, color=color, alpha=0.25)
            ax.set_title("No misinformation" if name == "none" else f"Misinformation: {name}")
            ax.set_xlabel("Time (days)")
            ax.grid(True, alpha=0.3)
        axes[0].set_ylabel("# of Individuals")
        axes[-1].legend()
        plt.tight_layout()
        plt.savefig('result_figures/misinformation_dynamics.pdf', bbox_inches='tight')
        plt.close(fig)

    return x, results

def run_simulations():
    data0 = informed_vs_noninformed()
    data1 = const_quarantines()
    data2 = normal_dist_quarantines()
    data3 = r_quarantine()
    data4 = permanent_quarantine()
    data5 = random_vs_nonrandom_seeds(num_comparisons=10)
    data6 = jaccard_similarity(num_runs=20, bins=10)

    return data0, data1, data2, data3, data4, data5, data6

def SIR_pickle_dump(filename='experiment_data/pickles.pkl'):
    presets = {'T': T, 'beta': beta, 'gamma': gamma, 'mu': mu, 'init': init,
               'fix_initial_infected': FIX_INITIAL_INFECTED, 'initial_infected_seed': INITIAL_INFECTED_SEED}

    data = run_simulations()

    with open(filename, 'wb') as f:
        f.truncate(0)
        all_data = {
            'SIR Default presets': presets,
            'Informed vs Non-Informed': data[0],
            'Constant Quarantines': data[1],
            'Normal Dist. Quarantines': data[2],
            'Quarantine Upon Recovery': data[3],
            'Permanent Quarantine': data[4],
            'Jaccard Similarity': data[5]
        }
        pickle.dump(all_data, f)

def pickle_load(filename='experiment_data/pickles.pkl'):
    with open(filename, 'rb') as file:
        data = pickle.load(file)

    print(data)

if __name__ == "__main__":
    # Paper figures:
    #   Fig 4a: jaccard_similarity(plot_data=True)
    #   Fig 4b: random_vs_nonrandom_seeds(<num_comparisons>, plot_data=True)
    #   Fig 4c: plot_information_dynamics(plot_data=True)
    #   Fig 4d: plot_all_quarantine()
    #   Fig 5d: plot_informed_infected_overlap(plot_data=True)
    # r_quarantine(plot_data=True)
    # plot_all_quarantine()
    # random_vs_nonrandom_seeds(4, plot_data=True)
    # r_quarantine(plot_data=True)
    # FJ()
    # const_quarantines(plot_data=True)
    # permanent_quarantine(plot_data=True)
    # random_vs_nonrandom_seeds(3, plot_data=True)
    # jaccard_similarity(plot_data=True)
    # rc()
    # plot_newly_infected()
    # compare_FJ_IC(plot_data=True)
    # plot_all_quarantine(num_trials=5)
    # plot_informed_infected_overlap(plot_data=True, num_trials=10, begin_q=30)
    # plot_mfa_new_infections(data_file='experiment_data/mfa_xy_data.txt', use_true_weights=False)
    fj_belief_distribution(plot_data=True, num_trials=10, times=(0, T // 2, T), alpha=FJ_ALPHA, num_points=401)