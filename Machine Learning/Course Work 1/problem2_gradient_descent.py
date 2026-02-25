import numpy as np

def compute_cost(X: np.ndarray, y: np.ndarray, beta: np.ndarray) -> float:
    """
    Compute the mean squared error cost function:

        J(beta) = (1 / (2n)) * ||X beta - y||^2
    """
    n = X.shape[0]
    predictions = X @ beta
    errors = predictions - y
    cost = (1.0 / (2 * n)) * np.sum(errors ** 2)
    return cost


def gradient_descent_linear_regression(
    X: np.ndarray,
    y: np.ndarray,
    k: int,
    tau: float,
    lam: float,
    random_state: int | None = None
):
    """
    Learn parameters of a linear regression line using Gradient Descent.

    Parameters
    ----------
    X : np.ndarray
        n x (m + 1) numpy array of independent variables.
        First column should be 1s for the bias term.
    y : np.ndarray
        n x 1 numpy array of output values.
    k : int
        Maximum number of iterations (epochs).
    tau : float
        Threshold on change in cost function value for early stopping.
    lam : float
        Learning rate (lambda) for Gradient Descent.
    random_state : int or None
        Seed for reproducibility (optional).

    Returns
    -------
    beta : np.ndarray
        (m + 1) x 1 vector of learned coefficients.
    final_cost : float
        Cost function value at the final iteration.
    """
    if random_state is not None:
        np.random.seed(random_state)

    n, num_features = X.shape  # num_features = m + 1

    # Initialize beta randomly: (m + 1) x 1
    beta = np.random.randn(num_features, 1)

    # Compute initial cost
    prev_cost = compute_cost(X, y, beta)

    # Single loop over iterations
    for _ in range(k):
        # Gradient of J wrt beta:
        # grad = (1/n) * X^T (X beta - y)
        predictions = X @ beta
        errors = predictions - y
        gradient = (1.0 / n) * (X.T @ errors)

        # Update rule: beta := beta - lam * gradient
        beta = beta - lam * gradient

        # Compute new cost
        curr_cost = compute_cost(X, y, beta)

        # Check change in cost for early stopping
        if abs(prev_cost - curr_cost) < tau:
            prev_cost = curr_cost
            break

        prev_cost = curr_cost

    final_cost = prev_cost
    return beta, final_cost


if __name__ == "__main__":
    # small test using problem 1 generator
    from problem1_generate_data import generate_linear_data

    sigma = 0.5
    n = 100
    m = 3
    X, y, true_beta = generate_linear_data(sigma, n, m, random_state=42)

    learned_beta, final_cost = gradient_descent_linear_regression(
        X=X,
        y=y,
        k=1000,
        tau=1e-6,
        lam=0.01,
        random_state=0
    )

    print("True beta:\n", true_beta.flatten())
    print("Learned beta:\n", learned_beta.flatten())
    print("Final cost:", final_cost)
