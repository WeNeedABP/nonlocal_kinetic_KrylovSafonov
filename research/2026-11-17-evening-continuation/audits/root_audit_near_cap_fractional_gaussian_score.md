# Independent review of the near-cap fractional score reserve

Date: 2026-11-18 UTC. Reviewer: `/root`.

Candidate: `notes/product_near_cap_fractional_gaussian_score_reserve.md`,
NFS28 v1, exact Git blob `9495f8d5f316ed7a139eb4075090b355b61a8dbe`.
Native input inspected in full: SAC28 v1,
`0a22dbb8a01d3f61706da22733dc219b4af7ee5f`.

Verdict: **NO_GAP_FOUND in the stated sourcewise/full-mark lemma**.
This is a written mathematical review, not formal verification. The full
observed-current theorem and the authoritative target remain unresolved.

## 1. Native convention and scalar minimization

The factor in NFS3 is correct. With `ell=lambda/2`, SAC gives
`b u >= (ell/2) int |delta^2 u| nu`; multiplication by
`n g u^(n-1)` and extraction of `g u^n/2` leaves `ell n |D|`.
The remaining exact product-generator term includes both the power birth
and its sender tangent. No original comparison row replaces the actual q.

At the cap, `D<=0`, so for each fixed q the two receiving minimizations
have effective tangent `n(q+ell)`. The minimizing expensive receiver is
`min(1,[(1+ell/q)exp(-t)]^(1/(n-1)))`; the cheap receiver is 1.
Substitution gives both branches of NFS5, including their matching value
at `t=log(1+ell/q)`. For n>=2 the derivative of the second branch is
nonnegative, and NFS6 follows with the displayed structural t0 and c0.

A useful independent exact check is n=2. Writing `r=1+ell/q`, the value is

    h_(0,q)(t)=2q(cosh(t)-1),             t<=log r,
    h_(0,q)(t)=2ell-ell(2+ell/q)exp(-t), t>=log r.

Both branches increase with q at fixed t, including across the transition.
Thus for n=2 the exact minimum over q in [ell,U] is

    h_0(t)=2ell(cosh(t)-1), t<=log 2,
    h_0(t)=ell(2-3exp(-t)), t>=log 2.

This is strictly positive away from zero and tends to `2ell`. The contrast
U/ell still affects the permitted positive cap slack; it has not vanished
from the full near-cap lemma.

## 2. Stable integration and Gaussian damping

Dropping the nonnegative absolute-curvature term and minimizing on the
larger domain x,y>=0 gives exactly
`-2q(n-1)[cosh(t/(n-1))-1]`. This is a uniform quadratic lower bound
near zero. The cap x,y<=2 gives a uniform constant lower bound away
from zero. The two stated test receivers give the matching absolute
upper bound. These establish NFS7 with an integrable dominating function
against `|t|^(-1-sigma)dt` for every 0<sigma<2.

Compact-domain convergence as eta decreases to zero is sufficient for
NFS8. The selection of eta_* occurs before alpha or a Gaussian floor is
sent to zero. No quantitative derivative of a minimizing receiver is used.

The identity NFS9 is exact. Its second term is bounded below uniformly
on the cap range. Since h_eta is also bounded above, it yields NFS10
for every b>=0, not merely a small-mark Taylor region. Integrating the
orthogonal d-1 directions gives precisely the coefficient in NFS11.
The error `Psi(A)` retains all physical marks and is finite for the
positive definite Gaussian leverage matrix.

## 3. Actual scope of the output integration

At a source with `u>=delta/(1+eta_*)`, every true receiver satisfies
the ratio cap used in the scalar proof. At u=0 the omitted contribution
is nonnegative because n>=2. A nonnegative outer first variation can
therefore be multiplied into the inequality before source/output
integration. Euler's identity bounds only `E_near`, as claimed.

Crucially, NFS15 retains the complete `J_low` from all other positive
senders. Neither small unweighted mass nor the initial native bracket
bound controls that signed entropy-weighted term automatically. Likewise
the proved score moment is restricted to near-cap senders. Replacing it
by the full score moment would be an additional, currently unproved step.

The argument uses SAC's actual outward row and strengthened barrier.
It does not transfer to MBH solely from martingale fidelity. Gaussian
copy derivatives and any actual parent-density derivative also remain
outside NFS15 until separately included. These limitations are explicit
in the candidate and are material to any proposed closure.

Fixed active research deadline: 2026-11-18 04:39:15 UTC.
