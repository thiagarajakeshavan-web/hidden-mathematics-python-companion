"""Volume 1, p. 58. Install torch for the optional backward() comparison."""
import numpy as np


def check(target):
    X = np.array([[1., 2.], [3., 1.]])
    W = np.array([[1., 0.], [1., 1.]])
    c = np.zeros(2)
    Y = X @ W + c
    G = Y - target
    loss = 0.5 * np.sum(G**2)
    # Sum over the batch b. Each bias is shared by both observations.
    dW = np.einsum("bi,bj->ij", X, G)
    dc = G.sum(axis=0)
    print("Y =", Y.tolist(), " G =", G.tolist(), " L =", loss)
    print("dL/dW by index formula:", dW.tolist())
    print("dL/dc by index formula:", dc.tolist())

    def objective():
        return 0.5 * np.sum((X @ W + c - target)**2)

    step = 1e-5
    for param, grad in [(W, dW), (c, dc)]:
        for idx in np.ndindex(param.shape):
            original = param[idx]
            param[idx] = original + step
            plus = objective()
            param[idx] = original - step
            minus = objective()
            param[idx] = original
            np.testing.assert_allclose((plus - minus) / (2 * step), grad[idx], atol=1e-8)
    print("Finite differences agree.")
    try:
        import torch
    except ModuleNotFoundError as exc:
        if exc.name != "torch":
            raise
        print("Autograd skipped. Install PyTorch with python -m pip install torch")
    else:
        weight = torch.tensor(W, requires_grad=True)
        bias = torch.tensor(c, requires_grad=True)
        error = torch.tensor(X) @ weight + bias - torch.tensor(target)
        (0.5 * error.square().sum()).backward()
        print("dL/dW by autograd:", weight.grad.tolist())
        print("dL/dc by autograd:", bias.grad.tolist())
        np.testing.assert_allclose(weight.grad.numpy(), dW)
        np.testing.assert_allclose(bias.grad.numpy(), dc)
        print("Index formula and autograd agree.")
    return dW, dc, loss


if __name__ == "__main__":
    dW, dc, loss = check(np.array([[2., 2.], [3., 3.]]))
    np.testing.assert_allclose(dW, [[4, -6], [3, -2]])
    np.testing.assert_allclose(dc, [2, -2])
    np.testing.assert_allclose(loss, 3)
    print("Exercise 2.T2:")
    dW, dc, loss = check(np.array([[2., 2.], [3., 1.]]))
    np.testing.assert_allclose(dW, [[4, 0], [3, 0]])
    np.testing.assert_allclose(dc, [2, 0])
    np.testing.assert_allclose(loss, 1)
