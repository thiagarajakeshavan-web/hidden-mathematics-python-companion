"""Volume 1, pp. 39–41. Rank milk products for three ShopSmart shoppers."""
import numpy as np


def main():
    shoppers = ["Asha (budget first)", "Ben (short on time)", "Chen (quality first)"]
    products = ["Store-brand milk 2 L", "Organic milk 2 L", "Delivered milk 2 L"]
    # Axes: shopper, product, feature (saving, travel, rating).
    X = np.array([
        [[1.20, 0, 3.6], [0, 2, 4.6], [0.40, 0, 4]],
        [[1.00, 3, 3.6], [0.20, 1, 4.6], [0.20, 0, 4]],
        [[0.80, 1, 3.6], [0.10, 1, 4.6], [0.30, 0, 4]],
    ])
    W = np.array([[2, -1, 0.5], [0.5, -2, 1], [0.5, -0.5, 2]])
    print("Asha, store-brand milk:", 1.20 * 2 + 0 * (-1) + 3.6 * 0.5)
    scores = np.einsum("spf,sf->sp", X, W)
    loop = np.array([[product @ weights for product in row]
                     for row, weights in zip(X, W)])
    np.testing.assert_allclose(scores, loop)
    np.testing.assert_allclose(scores, [[4.20, 0.30, 2.80], [-1.90, 2.70, 4.10],
                                        [7.10, 8.75, 8.15]])
    print("Score table (rows shoppers, columns products):")
    print(scores.round(2))
    best = scores.argmax(axis=1)
    np.testing.assert_array_equal(best, [0, 2, 1])
    for s, p in enumerate(best):
        print(f"{shoppers[s]:24s} -> {products[p]} (score {scores[s, p]:.2f})")
    # Exercise 1.T3: Ben becomes less sensitive to travel distance.
    W[1, 1] = -0.5
    ben = X[1] @ W[1]
    np.testing.assert_allclose(ben, [2.60, 4.20, 4.10])
    print("Exercise 1.T3:", ben.round(2), "->", products[ben.argmax()])
    print("All checks passed.")


if __name__ == "__main__":
    main()
