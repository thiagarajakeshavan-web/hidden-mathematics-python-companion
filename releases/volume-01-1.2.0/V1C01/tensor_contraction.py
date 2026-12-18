"""Volume 1, pp. 38–39. Sum over j, then k, and verify both orders."""
import numpy as np


def main():
    T = np.array([[[1, 0], [2, 1], [0, 3]], [[2, 1], [1, 0], [1, 1]]])
    x = np.array([1, 2, 1])
    v = np.array([1, -1])

    # Only i and k survive the first sum.
    manual = np.zeros((2, 2), dtype=int)
    for i in range(2):
        for k in range(2):
            for j in range(3):
                manual[i, k] += T[i, j, k] * x[j]
    y = np.einsum("ijk,j->ik", T, x)
    z = np.einsum("ik,k->i", y, v)
    reverse = np.einsum("ij,j->i", np.einsum("ijk,k->ij", T, v), x)
    np.testing.assert_array_equal(y, manual)
    np.testing.assert_array_equal(y, [[5, 5], [5, 2]])
    np.testing.assert_array_equal(z, [0, 3])
    np.testing.assert_array_equal(z, reverse)
    print("y =", y.tolist(), "z =", z.tolist())
    # Exercise 1.T1: add one more copy of each slice's last row.
    changed = np.einsum("ijk,j->ik", T, [1, 2, 2])
    np.testing.assert_array_equal(changed, [[5, 8], [6, 3]])
    print("Exercise 1.T1:", changed.tolist())
    print("All checks passed.")


if __name__ == "__main__":
    main()
