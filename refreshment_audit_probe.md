# A uniform coupling with the free velocity-refreshment flight

Written by `/root/proof_route/refreshment_probe`, 2026-10-24.
**Status: author-checked auxiliary estimate.** This controls a transport
distance to a free random flight while retaining all actual intervening
kernel dependence. It supplies no total-variation or arbitrary-set
occupation estimate. The full target remains unresolved.

## RR1 — Exact scope and construction

Write sigma=2s in (0,2). Assume an actual pure-jump kinetic evolution is
constructed globally, with zero continuous velocity covariance and an
increment-even original kernel

\[
 K(t,x,v,w)\le\Lambda |w|^{-d-\sigma}.
\]

Its original velocity drift is zero in the symmetric compensated
convention. For example, the constant-small-jump, finite-perturbation
processes constructed in CB7 satisfy these premises, after a global
extension. Introduce an independent Poisson clock of rate q>0 and
independent velocity marks with any fixed probability law rho. At each
clock time replace the velocity by its mark, and otherwise retain the
original state-dependent dynamics. Assume this interlaced evolution is
nonexplosive. The original proposal randomness is independent of the
clock and marks; its acceptance decisions still use the actual state.

On the same space construct the free reset flight: use the same initial
position and velocity, clock, and reset marks, but omit the original
velocity noise between resets. Denote its position by X^0 and the actual
refreshed position by X. No regularity of the base dependence of K is
assumed.

These are unrestricted resets. They are not automatically an instance
of FR3's bounded likelihood-ratio comparison. In particular, compact
landing marks do not bound g/K at unbounded incoming velocities. This
estimate is therefore kept separate from that comparison theorem.

## RR2 — Quantitative actual-process comparison

For every T>0 and a>0,

\[
 \mathbb P(|X_T-X_T^0|>a)
 \le \min\{1,C_{d,\sigma}\Lambda a^{-\sigma}J_\sigma(q,T)\},
 \tag{RR2.1}
\]

where

\[
 J_\sigma(q,T)=\int_0^T
       \mathbb E[\min(E_q,T-r)^\sigma]dr
 \le\min\left\{\frac{T^{1+\sigma}}{1+\sigma},
       \Gamma(1+\sigma)Tq^{-\sigma}\right\},
 \tag{RR2.2}
\]

and E_q is an exponential variable of rate q. Consequently, for every
p in (0,sigma),

\[
 \mathbb E|X_T-X_T^0|^p
 \le C_{d,\sigma,p}[\Lambda J_\sigma(q,T)]^{p/\sigma}
 \le C_{d,\sigma,p}(\Lambda T)^{p/\sigma}q^{-p}.
 \tag{RR2.3}
\]

The constants are uniform over the original measurable kernel and the
constant-small-jump cutoff. They do not depend on the reset mark law.

### Proof

Condition on the entire independent clock and its marks. These become
fixed external data, while the original proposal noise retains its
usual compensator. Thus the original jump kernel, evaluated on the
actual refreshed state, remains predictable and obeys the same evenness
and upper bound. This conditioning is justified by the stated explicit
interlacing construction, not by assuming that future reset times are
predictable in the original filtration.

Let L denote the sum of the original velocity-noise increments, excluding
the resets, in the symmetric compensated convention. On any interval
[a_i,b_i) between successive reset times, including the initial and last
intervals, the velocity difference is L_t-L_(a_i). Reset marks cancel
because the same mark is used in both flights. Stochastic integration
by parts on each such interval gives

\[
 X_T-X_T^0=\int_0^T H_r\,dL_r,
 \qquad H_r=\min\{\text{next clock time after }r,T\}-r.
 \tag{RR2.4}
\]

There are finitely many reset intervals almost surely. The identity is
pathwise after localization and needs no first moment of the large
original jumps. After conditioning, H is deterministic in time.

Split the transformed original jumps according to |H_r w|>a. The
expected number of these large jumps, conditionally on the clock and
marks, is bounded by

\[
 C_{d,\sigma}\Lambda a^{-\sigma}
       \int_0^T H_r^\sigma dr.
\]

The remaining compensated martingale has quadratic second moment at
most

\[
 C_{d,\sigma}\Lambda a^{2-\sigma}
       \int_0^T H_r^\sigma dr.
\]

Changing from the usual symmetric truncation to |H_r w|<=a adds no
drift: every finite intervening annulus is symmetric and K is even.
On the event of no transformed large jump, RR2.4 equals this small-jump
martingale. The union bound and the second-moment inequality therefore
give RR2.1 conditionally, with integral H^sigma in place of J_sigma.

For a deterministic r, the next increment of an independent rate-q
clock is exponential of rate q. Tonelli gives

\[
 \mathbb E\int_0^T H_r^\sigma dr=J_\sigma(q,T).
\]

The two elementary upper bounds in RR2.2 follow by using respectively
H_r<=T-r and E E_q^sigma=Gamma(1+sigma)q^(-sigma).
Finally integrate the tail bound min(1,B a^(-sigma)) against
p a^(p-1)da. This integral is finite exactly for p<sigma and equals
sigma/(sigma-p) times B^(p/sigma), up to the fixed constant already
present in B. This proves RR2.3.

## RR3 — What the estimate resolves and what it does not

For fixed T and p<sigma, RR2.3 gives

\[
 \mathbb E|\sqrt q(X_T-X_T^0)|^p
 \le C(\Lambda T)^{p/\sigma}q^{-p/2}\longrightarrow0.
\]

Thus the original full-kernel noise has uniformly vanishing effect in
this coupling at the usual diffusive scale of the reset flight. This
is a quantitative actual-law statement, rather than a deterministic
path-proximity assumption. It still controls only continuous tests
with an appropriate modulus, not the discontinuous terminal posterior
in FR2.2. The reset marks and subsequent actual noise are not independent
after conditioning on the resulting state; RR2 does not replace that
future noise by an independent convolution.

Nor can one repair the gap by asserting fixed-q uniform integrability
of the whole terminal spatial law. The no-reset event has probability
exp(-qT) and retains exactly that multiple of the original law. Applied
to the audited N10 family at its common T_0, this gives shrinking sets
A_N with actual refreshed probability at least exp(-qT_0)/2. Here q is
any fixed finite number. This obstruction concerns terminal uniform
integrability, not a positive common part between two laws, and not
spacetime occupation.

The remaining load-bearing task is a total-variation/label overlap
estimate for the modified evolution, with bounded-base reset and exit
interfaces if FR2 is to be used. Neither RR2 nor the weak diffusive
scaling supplies it.
