# A stopped contraction during a sufficiently fast inward flight

Written by `/root/uniform_switching`, 2026-10-25.
**Complete auxiliary candidate; author checked, separate review requested.**
This is a local renewal estimate, not a coupling theorem for all starting
angles and not the target Holder estimate. It explains one part of the
feedback experiment without assuming synchronous holding on a phase
manifold.

## IF1 — Actual-process assumptions and conclusion

Work in dimension one, fix `0<sigma<2`, and put `a=1/(1+sigma)`.
Let `(Y_t,W_t)` be the difference of an actual pair of kinetic paths,
so `dY_t=W_t dt`. Assume the difference velocity has no continuous
martingale part or deterministic drift and its predictable jump measure
`N_t(dz)` is even, with

\[
 N_t\{|z|>r\}\le A_\sigma\Lambda r^{-\sigma}
 \qquad(r>0).                                      \tag{IF1.1}
\]

The calculation applies, in particular, to finite-cutoff reset/doubling
couplings with a bounded feedback cap and even unmatched residuals.
Their shared infinite small-jump component cancels from the difference.
All stopping/compensation formulas below are first used for those actual
finite-proposal differences. The estimates are uniform in both cutoffs.
No existence claim for a singular zero-cap limit is made.

Fix

    0<gamma<=min(1/2,sigma/2),
    F(y,w)=(|w|+|y|^a)^gamma.

There is `B>=2`, depending only on sigma and the constant in IF1.1,
including Lambda, such that the following holds. Start at
`Y_0=x>0`, `W_0=-v<0`, and put

    b=v/x^a>=B,           t0=x/(4v),
    tau=t0 wedge inf{t>=0: |W_t+v|>=v/4}.

There is `c_sigma>0` such that

\[
 \mathbb E F(Y_\tau,W_\tau)
       \le (1-c_\sigma\gamma/b)F(x,-v),
 \qquad \mathbb E\tau\ge t_0/2.                  \tag{IF1.2}
\]

The reflected initial configuration `x<0,W_0>0` has the same result.
On any fixed angular band `B<=b<=2B`, IF1.2 is a uniform strictly
contracting stopped block. It does not give a uniform contraction as
b tends to infinity, nor a return from the other angular regions.
The stopping value includes its full velocity-jump overshoot.

## IF2 — Verification of the tail assumption for the proposed couplings

For any joint velocity jump measure with the prescribed marginals,
`|w_1-w_2|>r` implies `|w_1|>r/2` or `|w_2|>r/2`. Since each marginal
has upper density `Lambda |w|^(-1-sigma)`,

    N_t{|z|>r} <= (4 Lambda/sigma)(r/2)^(-sigma).

Thus IF1.1 holds with `A_sigma=2^(sigma+2)/sigma`, irrespective of
common or unmatched allocation. For the symmetric reset/doubling
construction the difference measure is explicitly even: its baseline
atoms are at `+q,-q` with equal masses, and its unmatched density is
even. Turning off the baseline coupling when `|q|` is below a cap
preserves these facts. The same proof works with the common full
baseline and only its large-increment overlap used in the simulation.
No first moment of an individual untruncated stable marginal is used.

Integrating the tail bound also gives

    int_(|z|<=r) z^2 N_t(dz) <= C_sigma Lambda r^(2-sigma).

Splitting at r/2, the large-jump counting bound and Doob's inequality
for the centered smaller-jump martingale yield the uniform maximal
bound

\[
 \mathbb P\{\sup_{s\le t}|W_s-W_0|\ge r\}
                  \le C_\sigma\Lambda t r^{-\sigma}.
 \tag{IF2.1}
\]

Evenness makes the compensator drift of each finite symmetric annulus
zero. The small-jump bracket bound just displayed justifies the
martingale estimate. This proof remains valid with predictable
state-dependent even intensities; no independence from future paths
is asserted.

## IF3 — Collision cost and negative transport

At a fixed nonzero velocity w and fixed `c>=0` with `c<=|w|`, set
`phi(w)=(|w|+c)^gamma`. Concavity on either half-line makes
`phi(w+z)+phi(w-z)-2phi(w)<=0` for `|z|<=|w|/2`. On the complement,

\[
 (\phi(w\pm z)-\phi(w))_+
 \le\gamma\phi(w)\log(1+|z|/|w|)
                       (1+|z|/|w|)^\gamma.
\]

Split this complement into the dyadic annuli
`2^(j-1)|w|<|z|<=2^j|w|`, `j>=0`. IF1.1 bounds the integral of the
positive part by

    C_sigma gamma Lambda |w|^(gamma-sigma)
        sum_(j>=0) (j+1)2^(-j(sigma-gamma))
    <= C_sigma gamma Lambda |w|^(gamma-sigma),

uniformly in the allowed gamma range. Hence the velocity generator
obeys

\[
 \mathcal L_t F(y,w)
       \le C_\sigma\gamma\Lambda |w|^{\gamma-\sigma}
       \quad\hbox{if }|y|^a\le |w|.               \tag{IF3.1}
\]

Before tau, `-5v/4<W_t<-3v/4`. Also

    11x/16<=Y_t<=x,

because `t<=x/(4v)`. Thus `Y_t^a<=x^a=v/b`, and B>=2 ensures the
hypothesis of IF3.1. The transport derivative satisfies

\[
 W\partial_yF(Y,W)
 =\gamma a W Y^{-\sigma a}(|W|+Y^a)^{\gamma-1}
 \le-{3a\over8}\gamma b^\sigma v^{\gamma-\sigma}.
 \tag{IF3.2}
\]

Indeed `|W|>=3v/4`, `Y<=x`, and `|W|+Y^a<=2v`; since gamma-1<0,
the last power is at least `(2v)^(gamma-1)>=v^(gamma-1)/2`.
IF3.1 is at most `C_sigma gamma Lambda v^(gamma-sigma)` on this
pre-stop region. Increase B so `B^sigma` is sufficiently large
compared with Lambda. Then

\[
 (W\partial_y+\mathcal L_t)F(Y,W)
       \le-c_0\gamma b^\sigma v^{\gamma-\sigma},
 \qquad c_0=3a/16.                                \tag{IF3.3}
\]

All statements concern the actual predictable difference generator.
They require no estimate on derivatives of either marginal kernel.

## IF4 — A genuine stopped block, including unsuccessful paths

Apply IF2.1 with threshold v/4 and time `t0=x/(4v)`. Its upper bound
is at most `C_sigma Lambda b^(-1-sigma)`. Increase B again to make
this at most one half. With probability at least one half the velocity
exit does not precede t0; consequently `E tau>=t0/2`.

The stopped Dynkin formula and IF3.3 give

\[
 \mathbb EF(Y_\tau,W_\tau)
 \le F(x,-v)-c_0\gamma b^\sigma v^{\gamma-\sigma}\mathbb E\tau
 \le F(x,-v)-{c_0\gamma\over8b}v^\gamma.
\]

Since `F(x,-v)=(v+v/b)^gamma<=2v^gamma`, this proves IF1.2 with,
for example, `c_sigma=c0/16`.

To justify this formula without a false smoothness assertion at the
velocity origin, first replace `|w|` in F by `sqrt(w^2+epsilon^2)`.
The pre-stop velocities stay a fixed distance from zero, so their
local derivatives and generator integrands converge with a uniform
small-jump bound. The large-jump gamma moment is finite because
gamma<sigma. The upper tail bound gives an integrable terminal
gamma-moment for the possible exit overshoot. Localization followed
by dominated convergence therefore recovers the displayed stopped
formula. The spatial coordinate stays strictly positive before and
at this stop, so its fractional power has no spatial singularity in
the calculation.

## Scope

This is an actual stopped contraction from a sufficiently fast inward
angular region, uniform over the rough coefficients and finite process
cutoffs. The total stopping cost includes the exit paths; it is not an
estimate conditional only on successful steering. Reaching this region,
controlling the next region after the stop, and constructing a complete
contraction cycle remain open. The result alone does not prove UTA,
same-kernel coalescence, or the target Holder estimate.
