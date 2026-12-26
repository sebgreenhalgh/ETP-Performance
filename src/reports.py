"""Editable sources for both printable GitHub deliverables."""
from io import BytesIO
from textwrap import wrap

import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen.canvas import Canvas

from src import charts
from src.charts import INK, TEAL
from src.performance import align, evaluate
from src.prepare_data import ROOT, load

OUT = ROOT / "reports"
MUTED = "#496375"
W, H = A4


def line(x, y, text, size=11, color=INK, font="Helvetica"):
    pdf.setFillColor(HexColor(color))
    pdf.setFont(font, size)
    if x + pdf.stringWidth(text, font, size) > W-28:
        raise ValueError(text)
    pdf.drawString(x, y, text)


def paragraph(y, text, width=88, size=11.5, leading=16):
    for row in wrap(text, width):
        line(44, y, row, size)
        y -= leading
    return y


def heading(y, text):
    line(44, y, text, 16, TEAL, "Helvetica-Bold")


def page(n, subject, title):
    line(44, H-48, "BMCS QUANT    /    GROUP 2                                    " + subject.upper(),
         10, TEAL, "Helvetica-Bold")
    line(44, H-99, title, 25, INK, "Times-Bold")
    pdf.setStrokeColor(HexColor("#bfd2d5"))
    pdf.line(44, 52, W-44, 52)
    line(44, 32, "COMMODITY ETP PERFORMANCE GAP     /     JAN 2008 TO MAR 2024", 9, MUTED)
    line(W-78, 32, f"{n:02} / {total:02}", 9, MUTED)


def plot(name, top, width):
    image = ImageReader(BytesIO(images[name]))
    h = width * image.getSize()[1] / image.getSize()[0]
    pdf.drawImage(image, (W-width)/2, top-h, width, h)


def figures():
    figures = {"wealth": charts.paths(wealth, "wealth"),
               "monthly": charts.paths(gaps, "monthly"),
               "difference": charts.paths(cumulative, "difference"),
               "curve": charts.distribution(pairs), "fit": charts.scatter(pairs, model)}
    buffers = {}
    for key, fig in figures.items():
        stream = BytesIO()
        fig.savefig(stream, format="png", dpi=190)
        buffers[key] = stream.getvalue()
        plt.close(fig)
    return buffers


def notebook_link():
    slug = "sebgreenhalgh/ETP-Performance"
    line(44, 94, "Open the analysis notebook and source code on GitHub", 10, TEAL, "Helvetica-Bold")
    pdf.linkURL(f"https://github.com/{slug}/blob/main/notebooks/final_analysis.ipynb",
                (44, 90, 314, 108), relative=0)


def note():
    page(1, "Research note   /   Findings", "How much of the gas fund gap can we predict?")
    paragraph(700, f"The shape of the natural gas futures curve explained {model.rsquared:.1%} of the variation in the next monthly return gap during 2008–18. On 63 subsequent months, the same equation reduced mean squared error by {skill:.1%} against a forecast of the historical average. That leaves substantial uncertainty about any single month.")
    heading(601, "Two ways to own a commodity")
    paragraph(575, "United States Natural Gas Fund (UNG) holds futures exposure. Its contracts expire, so it shifts exposure to later delivery. Henry Hub spot instead measures the current price of gas in Louisiana. SPDR Gold Shares (GLD) holds bullion. Comparing both funds with their references shows what changes when a product must replace expiring contracts.")
    plot("wealth", 488, 510)
    line(44, 311, "Figure 1. Each series starts at $1 in December 2007. Panels use different log scales.", 10, MUTED)
    heading(269, "The price of gas fell, and UNG lost much more")
    paragraph(243, f"By March 2024, a dollar in UNG had fallen to ${wealth.ung.iloc[-1]:.5f}. The Henry Hub price index ended at ${wealth.gas.iloc[-1]:.3f}. GLD reached ${wealth.gld.iloc[-1]:.3f} against ${wealth.gold.iloc[-1]:.3f} for the bullion proxy. The latter reflects gold value per ounce before the gradual decline in ounces backing each share.")
    paragraph(150, "An investor could buy fund shares. Replicating the spot paths would require buying, storing and transporting the commodities. The charts compare exposure and omit those costs. Different commodities also face different shocks, so gold provides a reference for scale rather than a matched experiment.")
    pdf.showPage()

    page(2, "Measurement", "Monthly return gaps and their cumulative effect")
    paragraph(705, "We use the last common quote date each month. Each gap equals the fund’s percentage change minus its reference’s percentage change. The two panels below use separate scales. A negative bar means the fund lagged its reference.")
    plot("monthly", 636, 505)
    line(44, 462, "Figure 2. Simple monthly return gaps, in percentage points (pp).", 10, MUTED)
    paragraph(433, f"UNG’s average monthly gap was {gaps.ung.mean():+.2f} pp. GLD’s was {gaps.gld.mean():+.3f} pp. Positive and negative months can cancel, so the typical size also matters. The mean absolute gap was {gaps.ung.abs().mean():.2f} pp for gas and {gaps.gld.abs().mean():.2f} pp for gold.")
    plot("difference", 360, 505)
    line(44, 186, "Figure 3. Compounded fund value less the indexed reference, per original dollar.", 10, MUTED)
    paragraph(152, "A 10% gain followed by a 10% loss leaves 99 cents. Adding the two percentages would miss the loss. We therefore compound both paths separately and subtract their values. The gas gap can narrow when spot collapses even if UNG recovers very little.")
    pdf.showPage()

    page(3, "Evidence", "Upward curves preceded wider shortfalls")
    paragraph(703, "For each month, take the last paired NYMEX settlements at least 14 days before calendar month end. This allows for publication delays and avoids expiry week. Divide the second contract price by the first, subtract one and multiply by 100. The return window starts at that month’s last common close and ends at the next one.")
    plot("curve", 618, 507)
    line(44, 443, "Figure 4. The slope distribution and following gaps cover the same 195 pairs.", 10, MUTED)
    heading(406, "What the curve sign tells us")
    paragraph(378, f"The median slope was {pairs.slope_pp.median():.2f}%. In contango the later month costs more. If spot is stable and the more expensive future converges down, a long position loses value. In backwardation the reverse can happen. The contract exchange itself creates no mechanical loss equal to the spread.")
    for y, values in zip([286, 263, 240, 217], [
            ["Prior curve", "Months", "Mean", "Median", "Std. dev."],
            *[ [key, str(int(row["size"])), f"{row["mean"]:+.2f}", f"{row["median"]:+.2f}",
               f"{row["std"]:.2f}" if row["size"] > 1 else "n/a"]
              for key, row in regimes.reindex(["Contango", "Backwardation", "Flat"]).iterrows()]]):
        for x, value in zip([44, 201, 284, 368, 454], values):
            line(x, y, value, 11, TEAL if y == 286 else INK)
    paragraph(178, "The average gap was 6.21 pp lower after contango than after backwardation. The groups differ in size and may capture seasonal demand, inventory conditions and weather. A single flat curve provides no reliable estimate of dispersion. These are pooled descriptions across both periods.")
    pdf.showPage()

    page(4, "Chronological test", "The slope helped, but large misses remained")
    paragraph(705, f"Across 132 training months the OLS fitted gap was {alpha:.2f} minus {abs(beta):.2f} times the slope. One more point of slope corresponded to a gap {abs(beta):.2f} pp lower. The 95% interval for the slope coefficient was [{lo:.2f}, {hi:.2f}]. It excludes zero under the chosen assumptions.")
    plot("fit", 632, 505)
    line(44, 436, "Figure 5. Each dot pairs a prior curve with one subsequent monthly gap. Only teal dots fit the line.", 10, MUTED)
    heading(401, "What happened after 2018")
    paragraph(372, f"From January 2019 through March 2024, root mean squared error was {rmse:.2f} pp versus {base:.2f} pp for the training mean and {zero:.2f} pp for zero. In October 2020 Henry Hub rose 82.53% while UNG gained 11.66%. Even a steep 17.51% September slope predicted only a 22.48 pp shortfall against the observed 70.87 pp.")
    heading(278, "Why the curve leaves a gap")
    paragraph(251, "UNG rolls before expiry. Trading costs and fees reduce returns while interest on collateral can offset losses. Spot can jump on immediate scarcity. GLD sells bullion to pay expenses. Its US close follows the London valuation. Using sponsor NAV per ounce also links both sides of the gold comparison.")
    paragraph(165, "Both futures histories end April 5, 2024. We use three-lag Newey-West errors and assume a stable linear relationship with limited dependence. Revisions and seasonal shocks weaken inference. The slope cannot isolate realized roll costs.")
    notebook_link()
    line(44, 78, "Sources   EIA Henry Hub daily tables, Yahoo Finance, SPDR Gold Shares and USCF.", 9, MUTED)
    line(44, 64, "The repository includes source links, release timing, terms and an AI-use disclosure.", 9, MUTED)
    pdf.showPage()


def deck():
    slides = [
        ("Question", "Can the gas curve explain UNG’s shortfall?",
         "The curve explained 49% of monthly gap variation in training. It cut squared forecast error by 28% in the later test.", None),
        ("Mechanics", "The two funds own different kinds of exposure",
         "UNG rolls gas futures over four days and earns interest on collateral. GLD holds bullion and sells some to pay fees. Both funds can diverge from spot.", None),
        ("Sample", "Every forecast starts with an earlier curve",
         "We measure 195 monthly gaps through March 2024. Both futures histories end April 5, 2024. We use the last paired quotes at least 14 days before month end.", None),
        ("Performance", "UNG ended below one cent per initial dollar",
         "Henry Hub ended near 22 cents. GLD and its bullion reference both more than doubled.", "wealth"),
        ("Monthly gaps", "Gas tracking varied widely from month to month",
         "The average absolute gap was 5.75 pp for gas and 0.75 pp for gold. Each panel has its own scale.", "monthly"),
        ("Curve regimes", "UNG lagged by 3.64 points after contango",
         "It led by 2.58 points after backwardation. The later contract cost more in 158 of 195 observations.", "curve"),
        ("Training estimate", "A steeper slope predicted a lower UNG gap",
         "Each point of slope predicted a 1.31 pp lower gap (95% interval -1.58 to -1.05). Only the 132 training months determine the line.", "fit"),
        ("Held-out evidence", "The curve improved forecasts but missed shocks",
         "Over 63 test months, root mean squared error for the curve model was 10.63 pp versus 12.54 pp for the training mean. Roll timing, collateral income, fees and spot shocks all affect the gap.", None)]
    for i, (tag, title, body, figure) in enumerate(slides, 1):
        page(i, tag, title)
        if figure:
            plot(figure, H-125, 600)
            paragraph(91, body, 92, 14, 18)
        else:
            paragraph(278, body, 56, 21, 28)
            line(44, 106, ["UNG and Henry Hub spot   /   GLD and bullion",
                           "Monthly gap = fund return minus reference return",
                           "Prior slope (%) = 100 × (second contract / front contract - 1)",
                           "Test period   /   January 2019 to March 2024"][{1:0,2:1,3:2,8:3}[i]],
                 15, TEAL, "Helvetica-Bold")
        pdf.showPage()


if __name__ == "__main__":
    prices, curve, audit = load()
    returns, wealth, gaps, cumulative, pairs = align(prices, curve)
    model, scores, regimes = evaluate(pairs)
    alpha, beta = model.params
    lo, hi = model.conf_int().loc["slope_pp"]
    rmse, base, zero = scores.RMSE_pp
    skill = scores.loc["Slope", "R2_vs_mean"]
    images = figures()
    for title, render, size, total in [("Research note", note, A4, 4),
                                       ("Presentation", deck, (800, 450), 8)]:
        W, H = size
        pdf = Canvas(str(OUT / (render.__name__ + ".pdf")), pagesize=size, invariant=1)
        pdf.setTitle("Commodity ETP performance gap | " + title)
        render()
        pdf.save()
