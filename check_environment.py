import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

packages = ["numpy", "pandas", "scipy", "scikit-learn", "matplotlib", "sourmash", "ipykernel"]
optional_packages = ["openpyxl"]

req_files = {
    "cohort.csv": "kmer_comparison.ipynb",
    "extra_fits.pkl": "lineage_and_auroc.ipynb",
}

files = {
    "results_allele.csv": "curated_amr_models.ipynb",
    "results_curated_asm.csv": "kmer_comparison.ipynb",
    "results_kmer_s100_asm.csv": "kmer_comparison.ipynb",
    "results_h2_s100.csv": "kmer_comparison.ipynb",
    "results_auroc.csv": "lineage_and_auroc.ipynb",
    "results_huinet.csv": "huinet_validation.ipynb",
    "results_huinet_cv.csv": "huinet_threshold_shift.ipynb",
    "results_huinet_recal.csv": "huinet_recalibration.ipynb",
}

err = 0
print(f"Python {sys.version.split()[0]}", "" if sys.version_info >= (3, 9) else " (need 3.9+)")
err += sys.version_info < (3, 9)

for p in packages + optional_packages:
    try:
        print(f"  {p:14s}{version(p)}")
    except PackageNotFoundError:
        msg = "MISSING -> pip install -r requirements.txt" if p in packages else "missing (optional)"
        print(f"  {p:14s}{msg}")
        err += p in packages
try:
    if version("sourmash") != "4.9.4":
        print("  warning: sketches use sourmash 4.9.4")
except PackageNotFoundError:
    pass

for f, nb in req_files.items():
    ok = Path(f).exists()
    print(f"  {f:28s}{'ok' if ok else 'MISSING (run ' + nb + ')'}")
    err += not ok

for f, nb in files.items():
    print(f"  {f:28s}{'ok' if Path(f).exists() else 'missing (from ' + nb + ')'}")
n_sketches = len(list(Path("sketches").glob("*.npy"))) if Path("sketches").exists() else 0
print(f"  {'sketches/':28s}{f'{n_sketches} files' if n_sketches else 'not found (optional)'}")

print("\nReady for live_demo.ipynb" if not err else f"\n{err} missing item(s)")
sys.exit(1 if err else 0)
