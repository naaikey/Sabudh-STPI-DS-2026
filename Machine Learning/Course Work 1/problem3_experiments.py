import numpy as np
import matplotlib.pyplot as plt

from problem1_generate_data import generate_linear_data
from problem2_gradient_descent import gradient_descent_linear_regression


def run_experiments(
    n_values,
    sigma_values,
    m=3,
    k=1000,
    tau=1e-6,
    lam=0.01,
    random_state: int | None = 42
):
    """
    Investigate how different values of n and sigma impact
    the ability of linear regression (via GD) to learn beta.

    For each (n, sigma) pair:
      1. Generate data using Problem 1.
      2. Learn beta using GD (Problem 2).
      3. Compute error between true and learned beta.

    Returns
    -------
    results : list of dict
        Each dict contains:
        {
            "n": int,
            "sigma": float,
            "beta_error_norm": float,
            "final_cost": float
        }
    """
    results = []

    for n in n_values:
        for sigma in sigma_values:
            # For comparability, use a reproducible seed that depends on n, sigma and base random_state
            if random_state is not None:
                seed = random_state + int(n * 1000 + sigma * 100)
            else:
                seed = None

            # Generate synthetic data
            X, y, true_beta = generate_linear_data(
                sigma=sigma,
                n=n,
                m=m,
                random_state=seed
            )

            # Learn beta
            learned_beta, final_cost = gradient_descent_linear_regression(
                X=X,
                y=y,
                k=k,
                tau=tau,
                lam=lam,
                random_state=seed + 1 if seed is not None else None
            )

            # Measure how well we learned beta (L2 norm of difference)
            beta_error = np.linalg.norm(true_beta - learned_beta)

            results.append({
                "n": n,
                "sigma": sigma,
                "beta_error_norm": float(beta_error),
                "final_cost": float(final_cost)
            })

    return results


def plot_side_by_side(results, n_values, sigma_values):
    """
    Left: beta error vs n for each sigma
    Right: beta error vs sigma for each n
    """
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    ax1, ax2 = axes

    # ---- Left plot: error vs n (for each sigma) ----
    for sigma in sigma_values:
        ns = sorted({r["n"] for r in results if r["sigma"] == sigma})
        errors = []
        for n in ns:
            for r in results:
                if r["n"] == n and r["sigma"] == sigma:
                    errors.append(r["beta_error_norm"])
                    break
        ax1.plot(ns, errors, marker="o", label=f"sigma = {sigma}")

    ax1.set_xlabel("n (number of samples)")
    ax1.set_ylabel("||beta_true - beta_learned|| (L2 norm)")
    ax1.set_title("Beta error vs n for different sigma")
    ax1.grid(True)
    ax1.legend()

    # ---- Right plot: error vs sigma (for each n) ----
    for n in n_values:
        sigmas = sorted({r["sigma"] for r in results if r["n"] == n})
        errors = []
        for sigma in sigmas:
            for r in results:
                if r["n"] == n and r["sigma"] == sigma:
                    errors.append(r["beta_error_norm"])
                    break
        ax2.plot(sigmas, errors, marker="o", label=f"n = {n}")

    ax2.set_xlabel("sigma (noise standard deviation)")
    ax2.set_ylabel("||beta_true - beta_learned|| (L2 norm)")
    ax2.set_title("Beta error vs sigma for different n")
    ax2.grid(True)
    ax2.legend()

    fig.tight_layout()
    plt.show()

if __name__ == "__main__":
    # Example configuration for the report
    n_values = [20, 50, 100, 500]
    sigma_values = [0.1, 0.5, 1.0, 2.0]

    results = run_experiments(
        n_values=n_values,
        sigma_values=sigma_values,
        m=3,
        k=2000,
        tau=1e-7,
        lam=0.01,
        random_state=42
    )

    # Print table for the report
    print("n\tsigma\tbeta_error_norm\tfinal_cost")
    for r in results:
        print(
            f"{r['n']}\t{r['sigma']:.2f}\t"
            f"{r['beta_error_norm']:.4f}\t\t{r['final_cost']:.6f}"
        )

    # Conclusions
    print("\n=== Conclusions (Problem 3) ===")
    print("1) For a fixed noise level sigma, increasing n (number of samples) generally reduces the L2 error")
    print("   between the true and learned beta, because more data helps the model estimate parameters better.")
    print("2) For a fixed n, increasing sigma (noise standard deviation) generally increases both the L2 error")
    print("   between true and learned beta and the final cost, since higher noise makes the true relationship")
    print("   harder to recover.")
    print("3) When n is small and sigma is large, the learned coefficients are less accurate and more sensitive")
    print("   to the specific random sample, highlighting the importance of sufficient data and low noise.")

    # Generate plots for the report
    plot_side_by_side(results, n_values, sigma_values)
