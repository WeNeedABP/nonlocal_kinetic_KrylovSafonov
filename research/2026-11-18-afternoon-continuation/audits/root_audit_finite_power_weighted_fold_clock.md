# Root audit of the finite-power weighted folded clock

**ROOT-WFC30-A1. 18 November 2026. Auditor: /root.**
Frozen source: WFC30 v1, blob 609928baa2f39b5307d6e4d15a1f5f7ae8c82a90.

**Verdict: NO_GAP_FOUND in the stated native weighted-budget conclusions.**
This audit does not supply the missing observation-dilation comparison.

The exact source was read completely. The following checks reconstruct the argument rather than inferring it from its title.

## 1. Parameter range and true tails

For integer \(N\), the expansion of \((1+2O/\delta)^N\) uses only moments through \(N+2\). Combining \(\binom Nk\le(eN/k)^k\) with \(E O^k\le(C\alpha k)^k\) gives a geometric bound when \(N\alpha/\delta\) is sufficiently small. The extra one and two overshoot factors give respectively a polynomial factor \(k+1\) and \((k+2)^2\), still summable. The condition \((N+2)\alpha\le\beta/2\) pays all required true-box powers. No exponential-moment assertion is needed.

## 2. The sign of the test and both compensators

The displayed \(f_N\) is increasing, concave and \(C^1\). Its derivative is exactly the proposed overshoot weight. It satisfies \(f_N(h)\le h\) and \(f_N(h)\ge-(-h)_+\Theta_N((-h)_+)\). Applying the genuine jump formula to
\(dH=dM-dK+e\,dt\)
therefore gives a negative weighted \(dK\) term and a second negative, nonnegative-in-magnitude concavity compensator. These are distinct terms; the existing fold clock is not counted twice.

At fixed classical index and fixed parameters the required localization is legitimate. Removing it uses the displayed terminal bound and nonnegative compensators. The process has no continuous martingale component; including an additional concavity term would only strengthen the estimate.

## 3. Endpoint and source accounting

The initial upper bound is \(E f_N(H_0)\le E H_0\le C\alpha+o_j(1)\). The true terminal lower bound costs \(E[O_*\Theta_N(O_*)]\le C\alpha\), including a gray or box overshoot. The nonnegative source costs at most
\(H(h_j+C_H\alpha^2)E\Theta_N(O_*)\).
Thus the sum of the weighted original clock and the new concavity compensator is \(O_H(\alpha)\), uniformly in the stated finite-moment regime.

The true-box growth is \(N+1\), and its exponent \((N+1)\alpha-\beta\) is negative before the sharpness limit. All constants depending on the fixed parameters are taken before the classical index tends to infinity. A simultaneous gray/box exit has one terminal value.

## 4. Consequences and limitation

The inherited coercive lower bound for \(dK\) gives the weighted \(A_W\) and folded-remainder budgets. The original pointwise estimates of \(|TW|\) and \(|L_qW|\) then give the claimed weighted absolute transport/generator payments at the actual sender states.

These are first-moment estimates in the genuine occupation. They do not give a weighted second moment of \(A_W\), do not justify a copied receiving law, and do not pay arbitrary active-decision derivatives. The source states each of these restrictions correctly. Its auxiliary conclusions are supported; the original target remains unresolved.
