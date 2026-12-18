"""Volume 1, pp. 59–60. Coordinate basis in the plane, r > 0."""
import numpy as np


def derivative(r, vector, partial):
    # Rows are vector components a, columns are derivative directions b.
    # Gamma[a,b,c] multiplies V[c]. Index 0 is r and index 1 is theta.
    if r <= 0:
        raise ValueError("Polar coordinates require r > 0 here.")
    gamma = np.zeros((2, 2, 2))
    gamma[0, 1, 1] = -r
    gamma[1, 0, 1] = gamma[1, 1, 0] = 1 / r
    return partial + np.einsum("abc,c->ab", gamma, vector)


def main():
    r, theta = 2.0, np.deg2rad(60)
    s, c = np.sin(theta), np.cos(theta)
    east = np.array([c, -s / r])
    partial = np.array([[0, -s], [s / r**2, -c / r]])
    covariant = derivative(r, east, partial)
    print("East field: rows (r, theta), columns (r, theta)")
    print("Ordinary derivatives:\n", partial.round(4))
    print("Covariant derivatives:\n", covariant.round(4))
    np.testing.assert_allclose(partial, [[0, -0.8660], [0.2165, -0.25]], atol=5e-5)
    np.testing.assert_allclose(covariant, 0, atol=1e-12)
    # Exercise 2.T4: the Cartesian field (x,y) has polar components (r,0).
    radial = derivative(r, [r, 0], np.diag([1., 0.]))
    np.testing.assert_allclose(radial, np.eye(2))
    print("Radial field:\n", radial, "\nDivergence:", np.trace(radial))
    print("All checks passed.")


if __name__ == "__main__":
    main()
