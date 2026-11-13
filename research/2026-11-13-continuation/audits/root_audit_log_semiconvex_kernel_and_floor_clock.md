# Root audit: log-semiconvex observation kernel and the explicit floor clock

Date: 2026-11-13 UTC. Reviewer: /root.
Exact source: PRC-G v2 cc02a2fe6fc458a1d5b5522706158a7b62f6b527,
notes/log_semiconvex_observation_kernel_and_floor_dependent_clock.md.
V1 df712fcee52e59d9f852dedba5138381dd46d610 is preserved separately.

**Verdict: NO_GAP_FOUND in the fixed-width auxiliary theorem.**
The v2 warning about changing the Gaussian width was requested by /root. The all-mark kernel estimate and risk implication were independently reconstructed. They do not meet the structural-clock closure criterion.

## Complete kernel calculation

The logarithm of K=g rho phi_epsilon is a sum. Bounded first and second relative derivatives of rho give a uniform lower Hessian bound for log rho. The chosen log g has bounded Hessian. The Gaussian contributes exactly -(tau/epsilon)^2 Id, so PCG1 holds uniformly in output and hidden parent.

Integrating the Hessian lower bound along the two segments v±w gives the two global supporting quadratic inequalities. Exponentiation, addition, and cosh>=1 give PCG2 for EVERY physical mark. No first derivative bound for log K is required.

For the original increment-even row, the symmetric second-difference formula is exact. Multiplying its negative lower bound by 0<=q<=Lambda_0 yields
\[
 L_qK\ge-\Lambda_0 K\int(1-e^{-A|w|^2/2})|w|^{-d-\sigma}dw.
\]
The integrand is O(|w|^2) near zero and bounded at infinity. Because 0<sigma<2, it is integrable, and w=A^{-1/2}z gives exactly C A^{sigma/2}. Taking the fixed baseline C_0 positive gives the displayed C[1+(tau/epsilon)^sigma] upper rate. This proof includes the full large tail and does not use a Gaussian likelihood moment for large shifts.

## Actual colored densities and current

At a fixed output, h(f) is outside the original velocity generator. Integrating the kernel lower bound against either actual colored parent gives A_i>=-k_epsilon p_i. The unrestricted binary-risk gradient has nonnegative components u^2 and (1-u)^2, so
\[
 J=-\int(u^2A_0+(1-u)^2A_1)
       \le k_\epsilon\int(u^2p_0+(1-u)^2p_1)
       =k_\epsilon R.
\]
PRC-L supplies the full integrability and chain rule. Thus the conclusion is for the true current of the actual observed prior, with all receivers, and not for a separately reset population.

The density inequality includes the true nonnegative source. It concerns only the blurred output at fixed T; no assertion about an unblurred transition density follows.

## Integrating factor and limitation

Integration of k_epsilon(tau) gives the factor in PCG7. On the fixed source strip, the lower bound certified for the weighted source is PCG8. Since the fine argument requires epsilon<=e^{-M}, this certified lower bound can be as small as a constant times exp(-C e^{sigma M}). Multiplying by the finite log-range length M does not force a contradiction with a constant fine budget.

This is a limitation of the proved lower bound, not an upper bound on the actual source risk and not an impossibility theorem for a better current estimate.

All calculations keep epsilon fixed along the characteristic. Choosing epsilon proportional to tau changes the observation and adds a derivative of its Gaussian kernel. The existing fixed-noise cancellation does not account for that new term. The v2 scope warning is necessary and correct.

The theorem proves a prior-independent fixed-width current bound. The native structural-clock covariance estimate remains open.
