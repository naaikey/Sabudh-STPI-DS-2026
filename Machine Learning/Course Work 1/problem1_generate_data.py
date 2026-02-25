import numpy as np

def generate_linear_data(sigma: float, n: int, m: int, random_state: int | None = None):

    """
    Here `m` is the number of *independent variables* (features) as in the assignment.
    We return X with shape (n, m + 1): the first column is all 1s (bias term x_{i0} = 1),
    followed by m columns of continuous feature values. The coefficient vector beta therefore 
    has dimension (m + 1) to match the bias + m features.
    """

    """
    Generate an (m+1)-dimensional data set of size n.

    yi = xi * beta + e
    where:
        e ~ N(0, sigma^2)
        beta is a random vector of length (m + 1)
        x_i0 = 1 for all i

    Parameters
    ----------
    sigma : float
        Standard deviation of Gaussian noise on y.
    n : int
        Number of data points.
    m : int
        Number of independent variables (excluding bias term).
    random_state : int or None
        Seed for reproducibility (optional).

    Returns
    -------
    X : np.ndarray
        n x (m + 1) numpy array of independent variables,
        with 1s in the first column for the bias term.
    y : np.ndarray
        n x 1 numpy array of output values.
    beta : np.ndarray
        (m + 1)-dimensional vector of coefficients used to generate y.
    """
    if random_state is not None:
        np.random.seed(random_state)

    # X: n x (m + 1)
    X = np.random.randn(n, m + 1)
    X[:, 0] = 1.0  # bias term x_i0 = 1

    # beta: (m + 1) x 1
    beta = np.random.randn(m + 1, 1)

    # noise e: n x 1
    noise = np.random.normal(loc=0.0, scale=sigma, size=(n, 1))

    # y = X beta + e
    y = X @ beta + noise

    return X, y, beta


if __name__ == "__main__":
    # quick sanity check / example usage
    sigma = 0.5
    n = 100
    m = 3
    X, y, beta = generate_linear_data(sigma, n, m, random_state=42)
    print("X shape:", X.shape)
    print("y shape:", y.shape)
    print("beta shape:", beta.shape)
