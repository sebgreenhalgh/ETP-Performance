"""Figures shared by the notebook, note and meeting slides."""
import matplotlib.pyplot as plt
import numpy as np

INK, TEAL, RUST = "#142e43", "#00796f", "#b94725"


def panels(count=1, height=3.5):
    fig, axes = plt.subplots(1, count, figsize=(10, height), layout="constrained")
    for ax in fig.axes:
        ax.spines[:].set_visible(False)
        ax.grid(axis="y", color="#dde5ea")
        ax.set_axisbelow(True)
        ax.tick_params(length=0, colors=INK, pad=6)
        ax.axhline(0, color=INK, lw=.7)
    return fig, axes


def paths(data, mode):
    fig, axes = panels(2, 3.1)
    dates = data.index.to_timestamp("M")
    for ax, (fund, ref, name) in zip(axes, [("ung", "gas", "Henry Hub"), ("gld", "gold", "Bullion proxy")]):
        if mode == "wealth":
            ax.plot(dates, data[ref], color=RUST, lw=1.7, label=name)
            ax.plot(dates, data[fund], color=TEAL, lw=1.7, label=fund.upper())
            ax.set_yscale("log")
            ax.set_ylim(top=7 if fund == "ung" else 4)
            ticks = [.003, .01, .1, 1, 3] if fund == "ung" else [.75, 1, 1.5, 2, 3]
            ax.set_yticks(ticks, [str(tick) for tick in ticks])
            ax.minorticks_off()
            ax.legend(frameon=False, ncol=2, fontsize=9, loc="upper left")
            ax.set_ylabel("Growth of $1  (log scale)")
        else:
            ax.set_title(f"{fund.upper()} minus {name}", color=INK, loc="left")
            if mode == "monthly":
                ax.bar(dates, data[fund], width=22, color=TEAL)
                ax.set_ylabel("Monthly gap (pp)")
            else:
                ax.plot(dates, data[fund], color=TEAL)
                ax.set_ylabel("Cumulative difference ($)")
        ax.set_xticks(dates[1::48], dates[1::48].year)
    return fig


def distribution(pairs):
    fig, (hist, means) = panels(2, 3.2)
    slopes = pairs.slope_pp
    bins = np.arange(2 * np.floor(slopes.min()/2), 2 * np.ceil(slopes.max()/2) + 3, 2)
    hist.hist(slopes, bins=bins, color=TEAL, edgecolor="white")
    hist.set_title(f"N = {len(slopes)}    |    Median {slopes.median():.2f}%", loc="left", color=INK, fontsize=11)
    hist.axvline(0, color=INK, lw=1)
    hist.set(xlabel="Prior curve slope (%)", ylabel="Months")
    groups = pairs.groupby("regime").next_month_gap
    for i, (key, color) in enumerate([("Contango", RUST), ("Backwardation", TEAL), ("Flat", INK)]):
        if key in groups.groups:
            sample = groups.get_group(key)
            means.barh(i, sample.mean(), color=color, height=.48)
            means.text(0, i, f"{sample.mean():+.2f}", color="white", va="center",
                       ha="right" if sample.mean() < 0 else "left", fontsize=9)
    means.set_yticks(range(3), [f"{k}  ({groups.size().get(k, 0)})"
                               for k in ["Contango", "Backwardation", "Flat"]])
    means.axvline(0, color=INK, lw=.8)
    means.set_xlabel("Mean following UNG gap (pp)")
    means.set_title("Outcome months    /    Jan 2008 to Mar 2024", loc="left", color=INK, fontsize=10)
    return fig


def scatter(pairs, model):
    fig, ax = panels()
    for label, sample, color in [("2008–18 fit", pairs.loc[:"2018"], TEAL),
                                 ("2019–Mar 2024 test", pairs.loc["2019":], RUST)]:
        ax.scatter(sample.slope_pp, sample.next_month_gap, s=21, color=color, alpha=.68, label=label)
    x = np.array([pairs.slope_pp.min(), pairs.slope_pp.max()])
    ax.plot(x, model.params["const"] + model.params["slope_pp"] * x, c=INK, label="Training line")
    ax.set(xlabel="Prior curve slope (%)", ylabel="Next UNG − spot (pp)")
    ax.legend(frameon=False, loc="lower left")
    return fig
