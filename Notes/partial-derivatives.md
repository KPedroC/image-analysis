# Derivatives: quick sheet

For gradient descent ([guide 08](guides/08-gradient-descent.md)). The exam cost functions are always simple polynomials, so the first table covers almost everything. `a`, `n` = plain numbers.

## Basic derivatives

| Before | After |
|---|---|
| `a` | `0` |
| `a·x` | `a` |
| `xⁿ` | `n·xⁿ⁻¹` |
| `a·xⁿ` | `a·n·xⁿ⁻¹` |
| `√x` | `1 / (2√x)` |
| `1/x` | `−1 / x²` |
| `eˣ` | `eˣ` |
| `e^(a·x)` | `a·e^(a·x)` |
| `aˣ` | `aˣ · ln a` |
| `ln x` | `1/x` |
| `sin x` | `cos x` |
| `cos x` | `−sin x` |

## Combining rules

`f`, `g` = any two functions of x; `f′`, `g′` = their derivatives.

| Rule | Before | After |
|---|---|---|
| Sum | `f + g` | `f′ + g′` |
| Number in front | `a·f` | `a·f′` |
| Product | `f·g` | `f′·g + f·g′` |
| Quotient | `f / g` | `(f′·g − f·g′) / g²` |
| Chain | `f(g(x))` | `f′(g(x)) · g′(x)` |
| Chain, square | `(x − a)²` | `2·(x − a)` |
| Chain, e | `e^(g(x))` | `e^(g(x)) · g′(x)` |

## Partial derivatives: one extra rule

**∂C/∂x1** = the derivative with respect to x1, where you **pretend every other variable is just a number**. Then use the rules above.

| Rule | Example |
|---|---|
| The other variable counts as a plain number | `x1·x2` w.r.t. x1 is like `5·x1` → `x2` |
| A term without x1 → 0 | `3·x2²` w.r.t. x1 → `0` |
| You get one derivative per variable; together they're the gradient | `(∂C/∂x1, ∂C/∂x2)` |

## Common terms

| Term | ∂/∂x1 | ∂/∂x2 |
|---|---|---|
| `5` | 0 | 0 |
| `3·x1` | 3 | 0 |
| `a·x1²` | 2a·x1 | 0 |
| `b·x2²` | 0 | 2b·x2 |
| `x1³` | 3·x1² | 0 |
| `x1·x2` | x2 | x1 |
| `c·x1·x2` | c·x2 | c·x1 |
| `x1²·x2` | 2·x1·x2 | x1² |
| `(x1 − a)²` | 2·(x1 − a) | 0 |
| `(x1 + x2)²` | 2·(x1 + x2) | 2·(x1 + x2) |

## Recipe: cost → gradient → code

`C = 7·x1² + x1·x2 + 3·x2²`

| Term | ∂/∂x1 | ∂/∂x2 |
|---|---|---|
| 7·x1² | 14·x1 | 0 |
| x1·x2 | x2 | x1 |
| 3·x2² | 0 | 6·x2 |
| **sum** | **14·x1 + x2** | **x1 + 6·x2** |

```python
cost = lambda x: 7 * x[0]**2 + x[0] * x[1] + 3 * x[1]**2
grad = lambda x: np.array([14 * x[0] + x[1],     # ∂C/∂x1 first
                           x[0] + 6 * x[1]])     # ∂C/∂x2 second
```

- `x[0]` = x1, `x[1]` = x2 (Python counts from 0)
- `**` = power: `x[0]**2` = x1²

## Check it (or skip differentiating)

Nudge one variable a tiny bit and measure how much the cost changes. It should match your formula:

```python
def numeric_gradient(cost, x, h=1e-6):
    grad = np.zeros_like(x)
    for i in range(len(x)):
        nudge = np.zeros_like(x)
        nudge[i] = h                                              # nudge only variable i
        grad[i] = (cost(x + nudge) - cost(x - nudge)) / (2 * h)   # slope = change in cost / change in x
    return grad

x = np.array([-5.0, 4.0])          # float! an int array can't hold the tiny nudge
print(grad(x), numeric_gradient(cost, x))   # [-66. 19.] twice → formula is right
```

You can use `numeric_gradient(cost, x)` in place of `grad(x)` in the descent loop. The whole descent in one call: `gradient_descent(cost=..., start=..., step=...)` from `my_functions.py`, see [guide 08 → Shortcut](guides/08-gradient-descent.md#shortcut-gradient_descent-from-my_functionspy).
