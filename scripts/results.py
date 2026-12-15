"""Rebuild the teaching figures and their source tables offline.

Only the Iris measurements are observations. All other examples are synthetic.
Run from the repository root, for example:
    python scripts/results.py --out gallery-build --formats png svg pdf
"""
import argparse
import csv
from pathlib import Path

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, TwoSlopeNorm, LinearSegmentedColormap
from matplotlib.patches import Patch
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.stats import linregress
from sklearn.datasets import load_iris
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import PredefinedSplit
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures
from skimage.filters import threshold_otsu
from skimage.draw import ellipse
from skimage.measure import label

NAVY, BLUE, TEAL, RUST, INK, GREY = (
    "#203e55", "#417ca4", "#007b77", "#bb4b22", "#172f3c", "#576976"
)
STYLE = {
    "figure.facecolor": "white", "axes.facecolor": "white",
    "font.family": "DejaVu Sans", "font.size": 8.4, "axes.labelsize": 8.5,
    "xtick.labelsize": 7.6, "ytick.labelsize": 7.6, "legend.fontsize": 7.7,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.linewidth": 0.65, "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": INK, "ytick.color": INK, "axes.edgecolor": INK,
    "xtick.major.size": 3, "ytick.major.size": 3, "legend.frameon": False,
    "svg.fonttype": "none", "svg.hashsalt": "scientific-figures",
    "pdf.fonttype": 42, "axes.unicode_minus": True,
}


def table(folder, name, fields, rows):
    with (folder / (name + ".csv")).open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(fields.split())
        writer.writerows(rows)


def spread(height, note, headers):
    fig = plt.figure(figsize=(180 / 25.4, height / 25.4))
    for x, letter, title in headers:
        fig.text(x, .96, letter, fontsize=11, weight="bold", va="top")
        fig.text(x + .035, .955, title, fontsize=9.1, weight="bold", va="top")
    fig.text(.018, .042, note, color=GREY, fontsize=7.5, va="bottom")
    return fig


def river(out):
    # Rows are sites, columns are visits. One invented reading per cell.
    sites = ["A", "B", "C"]
    x = np.arange(1, 4)
    obs = np.array([[184, 171, 159], [236, 254, 217], [207, 214, 193]])
    change = obs - obs[:, :1]
    table(out, "river", "site visit conductivity_uS_per_cm change_from_first",
          [(s, j+1, obs[i,j], change[i,j]) for i,s in enumerate(sites) for j in range(3)])
    fig = spread(77, "Simulated readings   /   One sample per site and visit. Changes are relative to each site’s first visit.",
                 [(.018, "a", "Conductivity by site"), (.554, "b", "Change from visit 1  (µS/cm)")])
    ax = fig.add_axes([.113, .26, .36, .57])
    for i, (color, marker) in enumerate(zip([NAVY, TEAL, RUST], ["s", "^", "D"])):
        ax.plot(x, obs[i], lw=1.6, marker=marker, ms=4.6, color=color)
        ax.text(3.12, obs[i, -1], sites[i], color=color, weight="bold", va="center")
    ax.set(xlim=(.85, 3.34), ylim=(140, 270), xticks=x, xlabel="Visit",
           ylabel="Conductivity (µS/cm)", yticks=[150, 175, 200, 225, 250])
    ax.spines["bottom"].set_bounds(1, 3)
    ax = fig.add_axes([.624, .26, .341, .57])
    cmap = LinearSegmentedColormap.from_list("change", ["#255579", "#f7f8f6", "#ad4319"])
    ax.imshow(change, aspect="auto", norm=TwoSlopeNorm(0, -25, 25), cmap=cmap)
    for (i,j), value in np.ndenumerate(change):
        v = f"{value:+d}".replace("-", "−") if value else "0"
        ax.text(j, i, v, ha="center", va="center", color="white" if abs(value)>=16 else INK,
                weight="bold", fontsize=9.5)
    ax.set_xticks(range(3), x)
    ax.set_yticks(range(3), sites)
    ax.set(xlabel="Visit", ylabel="Site")
    ax.tick_params(length=0)
    for pos in [.5, 1.5]:
        ax.axvline(pos, color="white", lw=1.4)
        ax.axhline(pos, color="white", lw=1.4)
    ax.spines[:].set_visible(False)
    return fig


def optics(out):
    rng = np.random.default_rng(817)
    wavelength = np.arange(400, 721, dtype=float)
    blank = 60000 * np.exp(-.5*((wavelength-550)/144)**2)
    concentrations = np.array([0., 1., 2., 3., 4., 5.])
    # An invented two-band absorber with random scan-to-scan response and count noise.
    extinction = .18*np.exp(-.5*((wavelength-540)/21)**2) + .076*np.exp(-.5*((wavelength-619)/31)**2)
    amplitude = concentrations[:,None,None] * rng.normal(1, .024, size=(6, 3, 1))
    intensity = rng.poisson(blank * 10.0**(-amplitude * extinction))
    spectra = np.log10(blank / intensity)
    peak = spectra[:, :, wavelength == 540].squeeze(-1)
    c = concentrations.repeat(3)
    fit = linregress(c, peak.ravel())
    pred = fit.intercept + fit.slope*concentrations
    residual = peak - pred[:,None]
    table(out, "optics", "concentration_uM replicate wavelength_nm blank_counts sample_counts absorbance",
          ((concentrations[i], j+1, wavelength[k], blank[k], intensity[i,j,k], spectra[i,j,k])
           for i,j,k in np.ndindex(spectra.shape)))
    table(out, "calibration", "concentration_uM replicate A540 fitted residual",
          ((concentrations[i], j+1, peak[i,j], pred[i], residual[i,j])
           for i,j in np.ndindex(peak.shape)))
    fig = spread(86, "Simulated spectra   /   Three scans per level. Lines in a show means. Points in b and c show individual scans.",
                 [(.018,"a","Absorbance spectra"),(.564,"b","Calibration at 540 nm")])
    ax = fig.add_axes([.096,.232,.407,.594])
    colors = ["#839198","#92b6be","#3f98a0","#007970","#27516e",RUST]
    for color, level, band in zip(colors, concentrations, spectra.mean(axis=1)):
        ax.plot(wavelength, band, lw=1.2, color=color, label=f"{level:.0f}")
    ax.set(xlim=(400,720), ylim=(-.03,1), xticks=[400,480,560,640,720],
           ylabel="Absorbance", xlabel="Wavelength (nm)")
    ax.legend(title="µM", title_fontsize=7.5, loc="upper right", borderaxespad=.02,
              handlelength=1.3, handletextpad=.5, labelspacing=.27)
    top = fig.add_axes([.656,.524,.31,.31])
    bot = fig.add_axes([.656,.232,.31,.141])
    fig.text(.564, .45, "c", weight="bold", fontsize=11, va="center")
    fig.text(.599, .45, "Residuals", weight="bold", fontsize=9.1, va="center")
    top.plot(concentrations, pred, color=NAVY, linewidth=1.1)
    top.set(xticks=concentrations, ylim=(-.06,1), yticks=[0,.5,1], ylabel="Absorbance")
    top.tick_params(labelbottom=False)
    bot.axhline(0, color=GREY, lw=.7, ls="--")
    bot.set(xticks=concentrations, xlabel="Concentration (µM)")
    for a, y in [(top,peak),(bot,residual)]:
        a.set_xlim(-.25,5.25)
        a.scatter(c, y.ravel(), s=13, fc="white", ec=RUST, lw=.9, zorder=3)
    return fig


def validation(out):
    rng = np.random.default_rng(5173)
    groups = np.repeat(np.arange(12), 16)
    x = rng.uniform(-2.5,2.5,size=(len(groups),1))
    y = (.75*x[:,0] + .16*x[:,0]**2 + rng.normal(0,.42,12)[groups]
         + rng.normal(0,.22,len(groups)))
    pred = np.full((len(y), 2), np.nan)
    folds = groups // 3
    for train, test in PredefinedSplit(folds).split():
        assert set(groups[train]).isdisjoint(groups[test])
        for j, degree in enumerate((1,2)):
            model = make_pipeline(PolynomialFeatures(degree=degree,include_bias=False),
                                  LinearRegression())
            pred[test,j] = model.fit(x[train], y[train]).predict(x[test])
    assert np.isfinite(pred).all()
    err = abs(pred - y[:,None])
    mae = np.array([err[groups==g].mean(axis=0) for g in range(12)])
    delta = mae[:,1] - mae[:,0]
    ids = [f"{i+1:02d}" for i in range(12)]
    table(out, "predictions", "group held_fold x observed pred_A pred_B",
          ((ids[g], f+1, feature, target, *row)
           for g,f,feature,target,row in zip(groups,folds,x[:,0],y,pred)))
    table(out, "group_mae", "group held_fold mae_A mae_B B_minus_A",
          ((ids[g], g//3+1, *mae[g], delta[g]) for g in range(12)))
    fig = spread(89, "Simulated regression   /   12 groups × 16 observations. Each group is tested once. Negative differences favour B.",
                 [(.018, "a", "Held-out absolute errors"), (.543, "b","Paired difference by group")])
    ax = fig.add_axes([.107,.239,.349,.589])
    for j, (color, name, ls) in enumerate([(NAVY, "A   Linear", "-"),(RUST,"B   Quadratic","--")]):
        e = np.sort(err[:,j])
        ax.step(np.r_[0,e], np.arange(len(e)+1)/len(e), where="post", color=color,
                lw=1.4, label=name, ls=ls)
    ax.legend(loc="lower right", borderaxespad=.25)
    ax.set(xlabel="Absolute error", ylabel="Cumulative fraction", xlim=(0,err.max()*1.03),
           ylim=(0,1.04), yticks=[0,.25,.50,.75,1])
    ax = fig.add_axes([.647,.239,.323,.605])
    for y0 in [2.5,5.5,8.5]:
        ax.axhline(y0, color="#bbc9ce", lw=.5)
    ax.axvline(0, color=INK, lw=.75)
    ax.barh(range(12),delta, height=.64, color=np.where(delta<0,RUST,NAVY))
    limit = max(abs(delta)) * 1.1
    ax.set(yticks=range(12), yticklabels=ids, ylim=(11.6,-.6), xlim=(-limit, limit),
           xlabel="Group MAE, B − A")
    ax.tick_params(axis="y",length=0)
    ax.spines["left"].set_visible(False)
    return fig


def iris(out):
    # Fisher, R. (1936). Iris. UCI, DOI 10.24432/C56C76, CC BY 4.0.
    # Values are from the copy included in scikit-learn, not a fresh UCI download.
    data = load_iris()
    table(out,"iris", "species sepal_length_cm sepal_width_cm petal_length_cm petal_width_cm",
          ((data.target_names[t], *row) for t,row in zip(data.target, data.data)))
    fig = spread(78, "Iris   /   Fisher (1936) via scikit-learn. 50 observations per species. Coincident measurements overlap.",
                 [(.018, "a","Petal dimensions"),(.523,"b","Sepal width distribution")])
    ax = fig.add_axes([.096,.247,.359,.586])
    bx = fig.add_axes([.608,.247,.356,.586])
    for j, (color, marker, style) in enumerate([(TEAL,"o","-"), (RUST,"^","--"), ("#59478c","s","-.")]):
        sample = data.data[data.target==j]
        ax.scatter(sample[:,2], sample[:,3], s=18, marker=marker, color=color,
                   edgecolor="white", linewidth=.35, alpha=.8, label=data.target_names[j])
        values = np.sort(sample[:,1])
        bx.step(np.r_[1.9,values,4.5], np.r_[np.arange(51)/50,1],
                where="post", color=color, ls=style, lw=1.35, label=data.target_names[j])
    ax.set(xlabel="Petal length (cm)", ylabel="Petal width (cm)", xlim=(.65,7.22), ylim=(0,2.74))
    ax.legend(loc="upper left", borderaxespad=.08, handletextpad=.15, labelspacing=.3)
    bx.legend(loc="lower right", borderaxespad=.14, handlelength=2, labelspacing=.3)
    bx.set(xlabel="Sepal width (cm)", ylabel="Cumulative fraction", xlim=(1.9,4.5),
           ylim=(0,1.04), yticks=[0,.25,.5,.75,1])
    return fig


def segmentation(out):
    # A numerical phantom on a pixel grid, with known labels. No microscopy input.
    rng = np.random.default_rng(1303)
    n = 216
    objects = np.zeros((n,n),bool)
    field = np.zeros((n,n))
    for y,x,a,b,tilt,amplitude in [
        (36,35,21,11,.6,1.1),(51,105,27,14,-.77,.69),(38,176,14,21,.45,.54),
        (102,40,22,30,.34,.93),(119,108,27,14,-.48,.40),(96,172,19,24,.68,.78),
        (168,53,21,13,1.3,.63),(180,126,14,23,.8,1.05),(167,181,26,11,-.3,.88)]:
        idx = ellipse(y,x,a,b,rotation=tilt,shape=objects.shape)
        objects[idx] = True
        field[idx] = amplitude
    signal = gaussian_filter(field, 2.2) + np.linspace(0,.32,n) + rng.normal(0,.065,field.shape)
    smoothed = gaussian_filter(signal, 1.3)
    threshold = threshold_otsu(smoothed)
    mask = smoothed > threshold
    # 0 background, 1 true positive, 2 missed, 3 extra.
    codes = np.select([mask & objects, ~mask & objects, mask & ~objects],[1,2,3],default=0)
    counts = np.bincount(codes.ravel(),minlength=4)
    dice = 2*counts[1]/(2*counts[1]+counts[2]+counts[3])
    assert counts.sum() == n*n and label(objects).max()==9
    np.savez_compressed(out/"phantom.npz",signal=signal,reference=objects,
                        smoothed=smoothed,prediction=mask,error_code=codes)
    table(out,"segmentation", "threshold true_negative true_positive false_negative false_positive dice",
          [[threshold,*counts,dice]])
    fig = spread(73, "Numerical phantom   /   One synthetic field, 216 × 216 pixels. No experimental image. Pixel Dice = "+f"{dice:.3f}.",
                 [(x,l,t) for x,l,t in zip([.015,.262,.509,.756],"abcd",
                 ["Input field","Reference","Otsu mask","Pixel errors"])])
    bg="#102039"
    for i,(img,cmap,lo,hi) in enumerate([(signal,"magma",float(signal.min()),float(signal.max())),
                     (objects,ListedColormap([bg,"#e2efea"]),0,1),
                     (mask,ListedColormap([bg,"#e2efea"]),0,1),
                     (codes,ListedColormap([bg,"#b7cad2","#ffad54","#4ce0c3"]),0,3)]):
        ax=fig.add_axes([.012+i*.247,.284,.235,.58])
        view=ax.imshow(img, cmap=cmap, vmin=lo, vmax=hi, interpolation="nearest")
        if i == 0:
            cax=fig.add_axes([.032,.208,.192,.028])
            fig.colorbar(view, cax=cax, orientation="horizontal", ticks=[0,.5,1])
            cax.tick_params(labelsize=7.2, length=2, pad=2)
        ax.set_axis_off()
    handles=[Patch(facecolor=col,label=txt) for col,txt in
             [(bg,"Background"),("#b7cad2","Matched foreground"),("#ffad54","Missed"),("#4ce0c3","Extra")]]
    fig.legend(handles=handles,loc="center",bbox_to_anchor=(.62,.196),
               ncol=4,handlelength=1.23,columnspacing=1.23,handletextpad=.45)
    return fig


def main():
    panels = [river, optics, validation, iris, segmentation]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="New output directory")
    parser.add_argument("--formats", nargs="+", choices=["png","pdf","svg"], default=["png"])
    args = parser.parse_args()
    if args.out.exists():
        parser.error("Choose a new output directory to preserve previous work.")
    args.out.mkdir(parents=True)
    with mpl.rc_context(STYLE):
        for func in panels:
            fig = func(args.out)
            for ext in args.formats:
                meta = {"Date":None} if ext=="svg" else {"CreationDate":None} if ext=="pdf" else {}
                fig.savefig(args.out/(func.__name__+"."+ext),dpi=240,metadata=meta)
            plt.close(fig)


if __name__ == "__main__":
    main()
