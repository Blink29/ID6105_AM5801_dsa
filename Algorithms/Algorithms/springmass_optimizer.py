import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# -----------------------------
# 1. Forward model: MSD system
# -----------------------------
def msd_ode(t, y, m, c, k, F):
    x, v = y
    dydt = [v, (F(t) - c*v - k*x)/m]
    return dydt

# External forcing (step input)
def forcing(t):
    return 1.0 if t >= 0 else 0.0

# Generate synthetic data
true_params = [1.5, 0.5, 3.0]  # [m, c, k]
t_eval = np.linspace(0, 20, 400)
sol = solve_ivp(msd_ode, [0, 20], [0, 0], t_eval=t_eval,
                args=(*true_params, forcing))
y_true = sol.y[0]
y_obs = y_true + 0.02*np.random.randn(len(y_true))  # add noise

# ---------------------------------
# 2. Inverse problem (gradient descent)
# ---------------------------------
def simulate(params):
    m, c, k = params
    sol = solve_ivp(msd_ode, [0, 20], [0, 0], t_eval=t_eval,
                    args=(m, c, k, forcing))
    return sol.y[0]

def loss(params):
    y_pred = simulate(params)
    return np.mean((y_obs - y_pred)**2)

def numerical_gradient(params, eps=1e-4):
    grad = np.zeros_like(params)
    base_loss = loss(params)
    for i in range(len(params)):
        p_eps = params.copy()
        p_eps[i] += eps
        grad[i] = (loss(p_eps) - base_loss)/eps
    return grad

# Gradient descent loop
params = np.array([1.0, 1.0, 1.0])  # initial guess
lr = 1e-2
loss_history = []

for it in range(20000):
    grad = numerical_gradient(params)
    params -= lr * grad
    current_loss = loss(params)
    loss_history.append(current_loss)

print("True params:      ", true_params)
print("Estimated params:", params)

# ---------------------------------
# 3. Plot results
# ---------------------------------
y_est = simulate(params)

plt.figure(figsize=(12,5))

# True vs estimated displacement
plt.subplot(1,2,1)
plt.plot(t_eval, y_obs, 'k.', label='Observed (noisy)')
plt.plot(t_eval, y_true, 'b-', label='True system')
plt.plot(t_eval, y_est, 'r--', label='Estimated system')
plt.xlabel("Time")
plt.ylabel("Displacement")
plt.legend()
plt.title("True vs Estimated Response")

# Loss curve
plt.subplot(1,2,2)
plt.semilogy(loss_history, 'g-')
plt.xlabel("Iteration")
plt.ylabel("Loss (MSE)")
plt.title("Loss Curve (Gradient Descent)")

plt.tight_layout()
plt.show()

