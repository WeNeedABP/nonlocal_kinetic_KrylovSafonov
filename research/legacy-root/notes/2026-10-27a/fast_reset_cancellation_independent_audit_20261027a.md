# Independent audit of the fast-reset martingale cancellation

Date: 2026-10-27. Reviewer: `/root/final_actual_law`.
Verdict: **NO_GAP_FOUND in the actual-law coupling and Gaussian-observed
overlap conclusion.** The uniform zero-noise trace under changing laws is
still unproved, and no unrestricted Holder conclusion follows.

Frozen candidate: `fast_reset_martingale_cancellation_20261027a.md`,
7452 bytes, Git blob `71f57304c2bd5378126456a6d89845b277d12535`.
The complete candidate was read and reconstructed. Its FRF input was
independently reviewed by `/root/final_geometry` in
`fast_reset_random_flight_independent_audit_20261027a.md`, blob
`df785ffb8dd21d4732d6e4def01cc1078e00d87c`.

## 1. Exact original-component identity

For 1<sigma<2 and 1<p<sigma, the original jump component M, with the
receiving-reset jumps removed, is a true Lp martingale. The stable upper
bound gives its conditional maximal tail C min(1,T r^(-sigma)); integrating
that tail gives a finite maximal p moment. The large-jump first moment is
finite precisely because sigma>1 here; its conditional compensator vanishes
by increment evenness. No assertion of a raw first-moment martingale at
sigma<=1 is made or needed.

With the same initial velocities and the same receiving marks, Y=V-Vbar
resets to zero and obeys dY=dM-Y_-dN. The exact transport difference is
d(Delta X)=Ydt. Therefore

    Delta X_t+Y_t/q=M_t/q-int_0^t (Y_(s-)/q)d(N_s-qs).

There is no omitted compensator or simultaneous-jump term. Pathwise,
Y_t is M_t minus its value at the most recent reset, so sup|Y|<=2sup|M|.
This argument retains any dependence of future original jumps on the
clock, marks, current position, or the entire predictable past.

## 2. The Lyapunov scale and removal of localization

For phi_1(y)=(1+|y|^2)^(p/2), its Hessian is bounded and its gradient
is globally (p-1)-Holder. The latter can also be verified directly:
for an increment h small relative to |y|, integrate the Hessian bound
C(1+|y|)^(p-2); for the complementary case use the gradient growth
C(1+|y|)^(p-1). Consequently

    |delta_w^2 phi_1(y)|<=C min(|w|^2,|w|^p)

uniformly in y. The stable integral is finite at zero because sigma<2
and at infinity because p<sigma. Scaling epsilon=q^(-1/sigma) gives

    sup_y |L_K(epsilon^2+|y|^2)^(p/2)|
                                  <=C epsilon^(p-sigma).

The receiving-reset contribution is exactly q(phi_q(0)-phi_q(Y)).
After multiplying by exp(qt), the stopped process has generator bounded
above by exp(qt)[q phi_q(0)+Cq^(1-p/sigma)]. Apply its localized
expectation inequality, bound the stopped positive-time integral by the
full integral, and use Fatou on the nonnegative terminal test. On every
fixed horizon the stops exhaust the conservative path. Division by exp(qt)
gives E|Y_t|^p<=Cq^(-p/sigma), with the initial value phi_q(0)=q^(-p/sigma)
correctly retained. This justifies the candidate's integrating-factor
argument without requiring a second moment.

## 3. The reset martingale needs only a p moment

For the localized compensated reset integral, the martingale maximal
inequality uses its OPTIONAL quadratic variation, the sum of its squared
jumps. Since p/2<1,

    (sum |Y_-/q|^2)^(p/2)<=sum |Y_-/q|^p.

Expectation and the actual compensator qdt yield

    E sup |int (Y_-/q)d(N-qt)|^p
        <=C q^(1-p) int_0^T E|Y_s|^p ds
        <=C_T q^(1-p-p/sigma).

Localizing first and passing with this finite bound is legitimate even
if the optional sum of squares has infinite expectation. Independence
between Y and the next reset is not being assumed.

Combining this with the exact identity and sup|Y|<=2sup|M| proves

    E sup |Delta X|^p <=C_T q^(-a_p),
    a_p=p(1+1/sigma)-1.

Here a_p>0 and a_p<p, so the separate q^(-p) terms are indeed smaller.
The estimate needs no initial velocity moment for the DIFFERENCE because
the initial difference is zero. FRF's Gaussian-reference comparison still
requires its separately stated finite initial moment.

## 4. Observation scale and exact remaining obligation

Gaussian L1 translation and the binary-risk integrand's Lipschitz bound
give a risk difference at most C r^(-1) E|Delta X|. Holder then gives
C_T r^(-1)q^(-a_p/p). This first-moment step is correct; replacing
min(1,z) by z^p would have been invalid for p>1, and is not done.

As p increases to sigma, a_p/p increases to one. For every kappa<1,
one can therefore choose p<sigma with a_p/p>kappa. At r=q^(-kappa)
the risk error vanishes. For sigma<=1 the original FRF fractional-moment
estimate has the same limiting ratio as beta increases to sigma. Thus
the candidate correctly proves positive ACTUAL spatial binary risk after
Gaussian observation at every scale q^(-kappa), kappa<1, at every order
0<sigma<2, under FRF's reference-overlap hypotheses.

This is stronger than weak convergence and stronger than the earlier
kappa<1/2 discussion. It still concerns a Gaussian observation. Exact
label visibility at zero noise for each fixed q supplies no uniform
upper bound at this q-dependent scale. Neither the corrected-position
comparison nor the equivalence of the fixed-q laws resolves that missing
uniform trace, and the candidate correctly makes no such claim.
