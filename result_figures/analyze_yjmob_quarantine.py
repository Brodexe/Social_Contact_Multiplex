# Fig 8c: mean degree estimated before and after quarantine on day 30, per 15-day window (YJMOB_k_est.pdf).
# Fig 8d: post-quarantine adherence estimated over time (YJMOB_adherence.pdf).
# Figs 9a-9b: the same two plots for 1,000 individuals (data from yjmob_mode(size=1000)).
# Data: experiment_data/yjmob0_runs.txt ... yjmob5_runs.txt, from mfa_drive_compute.py's yjmob_mode().
# Run from the repo root: python result_figures/analyze_yjmob_quarantine.py

import extract_mfa
import matplotlib.pyplot as plt
import numpy as np
import pickle 

# Global matplotlib settings
plt.rcParams.update({
    "font.size": 18,
    "axes.titlesize": 22,
    "axes.labelsize": 20,
    "xtick.labelsize": 16,
    "ytick.labelsize": 16,
    "legend.fontsize": 16,
    "lines.linewidth": 2.5,
})

# Consistent figure size for all plots
FIGURE_SIZE_LINE = (10, 6)
FIGURE_SIZE_BAR = (14, 8)

# Load all 5 consecutive samples
network0_samples = extract_mfa.parse_sample_data("experiment_data/yjmob0_runs.txt")
network1_samples = extract_mfa.parse_sample_data("experiment_data/yjmob1_runs.txt")
network2_samples = extract_mfa.parse_sample_data("experiment_data/yjmob2_runs.txt")
network3_samples = extract_mfa.parse_sample_data("experiment_data/yjmob3_runs.txt")
network4_samples = extract_mfa.parse_sample_data("experiment_data/yjmob4_runs.txt")
# File for optimization over all intervals together (with split point for quarantine beginning)
yjmob_full_samples = extract_mfa.parse_sample_data("experiment_data/yjmob5_runs.txt")

all_samples = [network0_samples, network1_samples, network2_samples, network3_samples, network4_samples]

post_quarantine_samples = all_samples[2:]  # Samples after quarantine begins

# Population
n = network0_samples[0]["Number of nodes"]

# Combine infected & informed, degree time-series across all post-quarantine samples
inf_inf_runs = []
k_q_runs = []
infection_runs = []
# Iterate vertically over runs (use the fewest completed runs among the post-quarantine files,
# since a run can be missing if data generation was interrupted mid-repeat)
num_common_runs = min(len(s) for s in post_quarantine_samples)
for i in range(num_common_runs):
    cur_inf_inf_run = []
    cur_k_q_run = []
    cur_inf_run = []
    for sample in post_quarantine_samples:
        # Combine pieces of inf & inf time-series from each sample
        cur_inf_inf = sample[i]["Informed and Infected"]["y"]
        cur_inf_inf = [val / n for val in cur_inf_inf]  # Normalize by population
        cur_inf_inf_run.extend(cur_inf_inf)
        cur_k_q = sample[i]["w1 Estimated"]["y"]
        cur_k_q_run.extend(cur_k_q)
    inf_inf_runs.append(cur_inf_inf_run)
    k_q_runs.append(cur_k_q_run)

days_per_sample = 15
split_point = 30  # Quarantine begins after the second sample (day 30)

k_q_true_mean = np.mean(np.array(k_q_runs), axis=0)
k_q_std = np.std(np.array(k_q_runs), axis=0)
i_prime_mean = np.mean(np.array(inf_inf_runs), axis=0)
i_prime_std = np.std(np.array(inf_inf_runs), axis=0)

# Fig 8c / 9a.
def plot_mfa_estimated_degree():
    plotting_samples = [sample[0] for sample in all_samples]

    def align_true_to_est(sample):
        x_est = np.array(sample["w1 Estimated"]["x"])
        y_est = np.array(sample["w1 Estimated"]["y"])
        x_true = np.array(sample["w1 True (Mean Node Degree)"]["x"])
        y_true = np.array(sample["w1 True (Mean Node Degree)"]["y"])
        # Interpolate to align points exactly
        # y_true_local = np.interp(x_est, x_true, y_true)

        # try no interpolation:
        mask = np.isin(x_true, x_est)
        y_true_local = y_true[mask]
        
        return x_est, y_est, y_true_local

    fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)

    piecewise_pre_color = "#ff7f0e"
    piecewise_post_color = "#d62728"
    true_interval_means = []

    # =============================
    # TRUE mean degree (piecewise) — SOLID
    # =============================
    cumulative_time = 0
    spacing = None  # will determine spacing from first segment

    for i, sample in enumerate(plotting_samples):
        x_local, _, y_true_local = align_true_to_est(sample)
        if spacing is None and len(x_local) > 1:
            spacing = x_local[1] - x_local[0]  # assume uniform spacing

        # Shift each segment to global time
        t_global = x_local + cumulative_time
        cumulative_time = t_global[-1] + spacing  # add spacing to avoid overlap

        color = piecewise_pre_color if i < 2 else piecewise_post_color

        ax.plot(t_global, y_true_local, color=color, linestyle="-", linewidth=3)
        true_interval_means.append(np.mean(y_true_local))

    # TRUE pre/post means — SOLID
    pre_quarantine_mean = np.mean(true_interval_means[:2])
    post_quarantine_mean = np.mean(true_interval_means[2:])
    # ax.hlines(pre_quarantine_mean, xmin=0, xmax=split_point, colors=piecewise_pre_color,
    #           linestyles="-", linewidth=4)
    # ax.hlines(post_quarantine_mean, xmin=split_point, xmax=cumulative_time, colors=piecewise_post_color,
    #           linestyles="-", linewidth=4)

    # =============================
    # ESTIMATED mean degree — DOTTED
    # =============================
    cumulative_time = 0
    for i, sample in enumerate(plotting_samples):
        x_local, _, _ = align_true_to_est(sample)
        t_global = x_local + cumulative_time
        cumulative_time = t_global[-1] + spacing

        runs_interp = [np.interp(x_local, sample["w1 all runs"]["x"], run_y)
                       for run_y in sample["w1 all runs"]["y"]]
        runs_array = np.array(runs_interp)
        mean_est = runs_array.mean(axis=0)
        std_est = runs_array.std(axis=0)

        color = piecewise_pre_color if i < 2 else piecewise_post_color
        label = None
        if i == 0:
            label = r"Estimated $\langle k_0 \rangle$ (known network changes)"
        elif i == 2:
            label = r"Estimated $\langle k_q \rangle$ (known network changes)"

        ax.plot(t_global, mean_est, color=color, linestyle="--", linewidth=3, label=label)
        ax.fill_between(t_global, mean_est - std_est, mean_est + std_est, color=color, alpha=0.25)

    # =============================
    # FULL YJMOB optimizations
    # =============================
    def plot_full_sample(full_sample, color, label_est, label_true):
        x = np.array(full_sample["w1 Estimated"]["x"])
        runs = np.array(full_sample["w1 all runs"]["y"])
        mean = runs.mean(axis=0)
        std = runs.std(axis=0)
        y_true = np.array(full_sample["w1 True (Mean Node Degree)"]["y"])

        ax.plot(x, mean, color=color, linestyle="--", linewidth=3.5, label=label_est)
        ax.fill_between(x, mean - std, mean + std, color=color, alpha=0.2)
        ax.plot(x, y_true, color=color, linestyle="-", linewidth=3, label=label_true)

    plot_full_sample(yjmob_full_samples[0],
                     full_pre_color := "#2ca02c",
                     label_est=r"Estimated $\langle k_0 \rangle$ (SIRS dynamics only)",
                     label_true=None)
    plot_full_sample(yjmob_full_samples[1],
                     full_post_color := "#9467bd",
                     label_est=r"Estimated $\langle k_q \rangle$ (SIRS dynamics only)",
                     label_true=None)

    # Quarantine line
    ax.axvline(split_point, color="gray", linestyle="--", linewidth=2)

    # Labels, title, grid
    ax.set_xlabel("Time (days)")
    ax.set_ylabel("Mean Node Degree ⟨k⟩")
    ax.set_title("Estimated Degree on YJMob100k Dataset")
    ax.set_xlim(0, cumulative_time)
    ax.grid(True, alpha=0.3)

    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.30), ncol=2)

    plt.tight_layout()
    plt.savefig("result_figures/YJMOB_k_est.pdf", format="pdf", bbox_inches="tight")
    plt.show()
    plt.close(fig)

plot_mfa_estimated_degree()

#----------------
#
#  Determine quarantine adherence from MFA estimated degrees on the dataset (Fig 8d / 9b)
#
#----------------

# First 2 networks: pre-quarantine
pre_q_sample0 = network0_samples[0]
pre_q_sample1 = network1_samples[0]
k_0_est_1 = pre_q_sample0["w1 Estimated"]["y"][-1]
k_0_est_2 = pre_q_sample1["w1 Estimated"]["y"][-1]
# Assumption: networks are relatively unchanged before quarantining begins
k_0 = (k_0_est_1 + k_0_est_2) / 2

# -------------
# Two-stage (f, adherence) estimation, the same as in analyze_quarantine_dynamics.py (Fig 5c).
# Copied here because importing that script would run its whole analysis. Keep the two in sync.
# -------------
S_RANGE = (1.0, 2.0)
ADHERENCE_RANGE = (0.0, 1.0)
LOW_INFECTED_THRESHOLD = 0.05  # Informed-and-infected proportion at or below which a day counts as "low infected"
FIXED_F_LOW = 2.0              # Value of f on low-infected days


def bounded_slope(x, y, bounds):
    # Least-squares slope of y = slope * x (no intercept), restricted to bounds. The squared
    # error is a parabola in the slope, so clipping its minimum gives the exact bounded
    # solution. Returns NaN when every x is 0, since the data then say nothing about the slope.
    denom = float(np.dot(x, x))
    if denom == 0:
        return np.nan
    return float(np.clip(np.dot(x, y) / denom, *bounds))


def two_stage_estimate(i_prime_series, k_q_series, k_0, low_threshold=LOW_INFECTED_THRESHOLD,
                        fixed_f_low=FIXED_F_LOW, f_range=S_RANGE, adherence_range=ADHERENCE_RANGE):
    # Model: k_q = k_0 * (1 - f * a * i_prime), i.e. drop = f * a * i_prime, where
    # drop = 1 - k_q / k_0 is the relative loss in mean degree.
    # Only the product f * a enters the model, so f and a cannot be fitted together. Instead:
    #   Stage 1: on low-i_prime days f is known (fixed_f_low = 2), so fit a alone.
    #   Stage 2: with a held at its Stage 1 value, fit f alone on the remaining days.
    # If a stage has no days of its own, it uses every day.
    # Returns (a, f). a is NaN when i_prime is 0 on every Stage 1 day.
    i_prime = np.asarray(i_prime_series, dtype=float)
    drop = 1.0 - np.asarray(k_q_series, dtype=float) / k_0

    low_days = i_prime <= low_threshold
    stage1_days = low_days if low_days.any() else np.ones_like(low_days)
    stage2_days = ~low_days if (~low_days).any() else np.ones_like(low_days)

    # Stage 1: drop = a * (2 * i_prime)
    a_est = bounded_slope(fixed_f_low * i_prime[stage1_days], drop[stage1_days], adherence_range)
    if np.isnan(a_est):
        return np.nan, np.nan

    # Stage 2: drop = f * (a_est * i_prime)
    f_est = bounded_slope(a_est * i_prime[stage2_days], drop[stage2_days], f_range)
    if np.isnan(f_est):
        f_est = fixed_f_low  # a_est = 0: the model gives k_q = k_0 for any f

    return a_est, f_est


# ---------------------------
#
# CUMULATIVE OPTIMIZATION: estimate adherence time-series per run
#
# ---------------------------

num_runs = len(inf_inf_runs)
num_postq_intvs = 3  # Number of post-quarantine simulations
T_post = 45  # Total days after quarantine begins (3 samples of 15 days each)
adhering_proportion = float(network2_samples[0]["Adhering proportion"])

# Compute for each run r: adh_hat_r[t] = estimate using data up to t
cumulative_adh = np.zeros((num_runs, T_post))  # runs x time

# Treat i', <k_q>_t as one time-series per run, irrespective of intervals from dataset
# Iterate over runs
for r in range(num_runs):
    # Infected and informed time-series for this run
    i_prime_run = inf_inf_runs[r]  # length T
    # Estimated <k_q> time-series for this run
    k_q_run = k_q_runs[r]  # length T

    #--------------
    # Estimate adherence for each t: f is fixed on low-infected days, so adherence is fitted alone
    #--------------
    for t in range(1, T_post + 1):     # use first t points (t from 1..T)
        adh_est, _ = two_stage_estimate(i_prime_run[:t], k_q_run[:t], k_0)
        cumulative_adh[r, t-1] = adh_est

# Compute mean and std across runs for each t, skipping runs with no estimate yet (NaN)
adh_mean = np.nanmean(cumulative_adh, axis=0)
adh_std = np.nanstd(cumulative_adh, axis=0)

# Shift t values by split_point
t_vals = np.arange(split_point, split_point + T_post)

# ---------------------------
# Plot cumulative adherence
# ---------------------------
fig, ax = plt.subplots(figsize=FIGURE_SIZE_LINE)

ax.plot(t_vals, adh_mean, linewidth=2.5, color='#ff7f0e',
        label='Estimated Adherence')
adh_lower = np.clip(adh_mean - adh_std, 0, None)
adh_upper = adh_mean + adh_std
ax.fill_between(
    t_vals,
    adh_lower,
    adh_upper,
    color='#ff7f0e',
    alpha=0.25,
    label='± 1 std over runs'
)

# True adherence reference
ax.hlines(
    y=adhering_proportion,
    xmin=t_vals[0],
    xmax=t_vals[-1],
    colors='black',
    linestyles='solid',
    linewidth=2,
    label='True adherence'
)

ax.set_xlabel('Time (days)')
ax.set_ylabel('Estimated Adherence')
ax.set_title('Cumulative Adherence Estimate')
ax.set_ylim(np.nanmin(adh_lower) - 0.05, max(adhering_proportion, np.nanmax(adh_upper)) + 0.05)
ax.grid(True, alpha=0.3)
ax.legend(frameon=False)

plt.tight_layout()

plt.savefig(
    "result_figures/YJMOB_adherence.pdf",
    format="pdf",
    bbox_inches="tight"
)
plt.show()

plt.close(fig)

# ---------------------------
# Save results to PKL
# ---------------------------
PKL_FILENAME = "result_figures/cumulative_adherence_results.pkl"  # <-- Added definition

save_dict = {
    "k_0": float(k_0),
    "split_point": int(split_point),
    "adhering_proportion": float(adhering_proportion),
    "population": int(n),
    "num_simulations": int(num_runs),
    "time_after_q": int(T_post),
    # "i_prime_mean": i_prime_mean.tolist(),
    # "inf_inf_runs": [run.tolist() for run in inf_inf_runs],
    # "k_q_true_mean": k_q_true_mean.tolist(),
    # "k_q_true_runs": [run.tolist() for run in k_q_runs],
    # "cumulative_adh_runs": cumulative_adh.tolist(),
    # "cumulative_adh_mean": adh_mean.tolist(),
    # "cumulative_adh_std": adh_std.tolist(),
    # "t_vals": t_vals.tolist()
}

# safe write
try:
    with open(PKL_FILENAME, "wb") as f:
        pickle.dump(save_dict, f)
    print(f"Results successfully saved to {PKL_FILENAME}")
except Exception as e:
    print("Error saving PKL:", e)