# ROOT-GAT30-A1 — Independent audit of finite-action occupation transfer

18 November 2026. Reviewer: `/root`. **NO GAP FOUND in the stated proper-class theorem.**

Source: GAT30 v2, `scalar_angular_reference_quadratic_action_transfer.md`,
blob `64f85db4317229fea48bb2b009cd7e4f062144de`. I read the whole v1
proof and checked the v2 scope/notation changes. The original law is
explicitly pure-jump, with no continuous velocity martingale and zero
symmetric-truncation drift. The likelihood is L; the phase point is Z.

## 1. Genuine change of law and inverse moment

The bounded positive ratio Y=bar q/q and the deterministic action bound
give integral (Y-1)^2 q dnu <= A/ell. Both the logarithmic compensated
term and its drift are finite after localization; the exponential
remains strictly positive. The power drifts are

  L^2: (Y-1)^2 q,
  L^(-1): (Y+Y^(-1)-2)q = (q-bar q)^2/bar q.

Stopping, the deterministic action bound and Gronwall give the stated
second and inverse first moments. The second moment supplies uniform
integrability and hence mean one; the same proof is conditional on the
initial history. Thus Q has the same initial phase law. The compensator
under Q is exactly bar q on the same filtered paths. The small-mark
drift correction is absolutely convergent by Cauchy--Schwarz against
integral |w|^2 dnu, and vanishes by evenness. No continuous part or
unrelated reference path is substituted.

## 2. Correct dual exponent and time power

E_Q L_t^(-2)=E_P L_t^(-1) <= exp(CAt). Cauchy--Schwarz in physical
time and Q, followed by the HAO L^gamma estimate, gives a bounded
functional on L^(2 gamma'). Its dual exponent is

  p = 2 gamma/(gamma+1),
  [1+(1-D(gamma-1))/gamma]/2 = [1-D(p-1)]/p.

Raising the functional bound to p therefore gives exactly the claimed
T^[1-D(p-1)] occupation power. The exponential factor is absorbed by
changing C. There is no initial-density or initial-moment assumption.

## 3. Constructible class and comparison interface

Both actual and reference rows are restored to lambda/2 below eta.
The actual approximant is built by finite Poisson interlacing; its
likelihood produces the reference needed by HMC. This avoids assuming
well-posedness of a raw measurable angular martingale problem.

The angular component and envelope-bounded mark error form a product
control class. Its exact minimizer chooses the angular coefficient by
the sign of the COMPLETE radial second-difference integral, and chooses
the error by the sign of the individual paired second difference. The
row stays in the declared ellipticity interval. The small-mark
classical comparison error, true exit/overshoot rules and projected
occupation implication are the same checked HMC/CB7 interface. Under
kinetic scaling the action is r_*^sigma A, so it does not grow during
the local iteration. The large-mark replacement in the power example
is retained as the stated bounded source.

The proof correctly credits AHE/AWH: positive radial power convergence
already had a qualitative Holder theorem there. This result supplies
a stronger actual-law L^p bound for the finite-action subclass. It
does not prove the unrestricted target or a restart estimate from a
merely unconditional, nonuniform action bound.
