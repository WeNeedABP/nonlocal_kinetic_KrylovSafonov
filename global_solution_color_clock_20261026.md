# Global actual solution color on the graph-completed clock

Date: 2026-10-26. Authors: `/root` (global seam proposal),
`/root/reset_translation` (martingale and energy reconstruction).
Status: complete auxiliary candidate for the stated actual approximation,
self-checked; independent audit pending. No colored-entropy closure.

The graph color has TWO parts at every original jump: a jump when its
clock size is disclosed, followed by a continuous Brownian martingale.
Their combined quadratic energy is exactly the original outgoing Gamma.
The disclosure's first-order compensator cancels the physical PDE drift.
That cancellation is unconditional in the future clock; conditioning on
the entire clock changes the statement and must not be done silently.

Complete inputs read: TTC frozen `3b6ece9789691c29829dfffcb14e6fb679b1f8b0`,
LTB frozen `7aa3f460d998b45104addb522d2fe085391c19ee`, SCB frozen
`f1644c66d1232169415e58be1322de02b0316580`, and SIC frozen
`957a5aada3964f428f389fce9cee75af0ec5a645`. We use LTB's actual additive
small-clock baseline plus finitely many state-dependent large-clock
updates; no existence theorem for an arbitrary raw measurable process
is inferred.

## GSC1. One disclosed jump has an exact variance decomposition

At physical pre-state H=(t,x,v), let F_q=f(t,x,v+T_(H,q)(B_q)),
f_-=f(H), and define

    m_q=E[F_q|H,q],       J_q=m_q-f_-,
    zeta_s^q=E[F_q|H,q,B_a:0<=a<=s],  0<=s<=q.

Here T_(H,q) is the actual odd uniformly bi-Lipschitz tail map, including
LTB's linear map below its fixed approximation threshold. The clock
measure is nu(dq)=c_alpha q^(-1-alpha)dq. If
d zeta_s^q=b_s^q dB_s, then exactly

    J_q^2+E integral_0^q |b_s^q|^2ds
                   =E|F_q-f_-|^2.                (GSC1.1)

This is conditional variance decomposition about the fixed number f_-.
Consequently the actual marginal tail-map representation gives

    integral nu(dq) [J_q^2+E integral_0^q |b_s^q|^2ds]
                         =Gamma_K(f)(H).          (GSC1.2)

The separate estimates for the disclosure seam and the continuous part
are therefore both bounded by the SAME Gamma, and their sum is Gamma,
not twice Gamma. At the first-moment level,

    integral nu(dq) J_q=L_K f(H).                 (GSC1.3)

For the bounded classical f and actual approximation under discussion,
the integral has the usual symmetric-generator meaning. On compact
admitted source sets, oddness of T and the second-order Taylor bound
give |J_q|<=C_f q for small q; large q has finite clock intensity and
f is bounded. Thus GSC1.3 is absolutely integrable after the standard
localization. There is no need to integrate absolute first differences
of f against the infinite physical jump rate.

## GSC2. The nonanticipating graph filtration

Use the original Poisson clock of jump sizes q. At a physical arrival r,
reveal its q and then reveal its independent Brownian mark progressively
through the inserted interval of operational length q. Future physical
clock arrivals and their sizes remain unrevealed. Let

    U(r)=r+sum_(a<=r) q_a

be the graph clock. On inserted intervals physical time and position are
frozen, while the velocity follows TTC's heat martingale. On the physical
part of operational time use the actual kinetic path. Define the color
C on the graph by the actual f on physical states, and by zeta_s^q on
the inserted interval. At its left endpoint C jumps by J_q; at its right
endpoint zeta_q=F_q equals the next physical f value, so there is no
second color seam.

The clock has finite accumulated small-jump operational length on each
bounded physical interval because integral_0^1 q nu(dq)<infinity. Large
clock jumps are finite in number there. Construct the interpolation on
the EXISTING actual LTB path and its marked Poisson realization. To check
convergence of the inserted-segment series, retain finitely many clock
marks, always using each mark's map frozen at its EXISTING actual
pre-state. Do not solve a new cutoff dynamics or recompute the later
state-dependent maps from a changed path: measurability alone would not
justify convergence of that different construction.

Conditionally on the clock, the omitted velocity heat segments are
orthogonal martingale increments with volatility at most L. Doob's
inequality bounds their maximal squared sum by

    4 L^2 sum_(omitted marks) q,

which tends to zero as the omitted small-clock threshold tends to zero.
The retained maps remain frozen at the actual pre-states throughout.
For the color, the disclosure series converges in L1 using the localized
absolute bound |J_q|<=C_f q. Its omitted continuous martingale segments
converge in L2 by GSC1.2 and the actual small-clock Gamma integral;
equivalently the local classical estimate gives a C_f q bound for each
small mark before the stated domain stop. All these are convergence
checks for series on the fixed existing actual realization. No continuity
of the measurable state-dependent update maps under path perturbations
is being asserted.

## GSC3. Physical PDE drift cancels precisely the seam compensator

Use backward physical age r, so S_r=t_star-r and dX_r=-V_rdr. Suppose

    (partial_t+v partial_x)f=L_K f+h.

On the physical portion of the graph the finite-variation derivative
of C is therefore -L_K f-h. The uncompensated disclosure sum has
predictable physical-time compensator

    integral dr integral nu(dq) J_q
                          =integral L_K f dr.

By GSC1.3 the L_K f terms cancel. Thus

    C_u=C_0+M_u^disc+M_u^cont
                     -integral_0^(physical age at u) h(S_r,Z_r)dr,
                                                           (GSC3.1)

where the disclosure martingale is the compensated J_q sum and the
continuous martingale is the sum of the Brownian b_s^q integrals over
inserted intervals. These two martingales are orthogonal: one has only
the disclosure jumps, while the other is continuous on the graph.

At a bounded physical stopping horizon tau, complete its triggering
jump according to the established exterior-value convention. The
predictable energy accounting and GSC1.2 give

    E [M^disc+M^cont]_(U(tau))
         =E integral_0^tau Gamma_K(f)(S_r,Z_(r-))dr. (GSC3.2)

For a graph stop inside an inserted interval, the Brownian contribution
is only partial; the corresponding upper bound follows by including
the whole current original jump. All local/exterior requirements are
the original solution-energy requirements, not an energy budget for a
changed physical generator.

In particular, for h=0 this graph color is a bounded martingale. More
generally C plus the accumulated source is a martingale, and its
quadratic energy is paid by the same near-extremal original Gamma
budget. The graph interpolation introduces no new solution-energy
obligation beyond the original one.

## GSC4. Why freezing the entire clock changes the compensation argument

In GSC2's filtration, q is revealed only when its physical jump arrives.
If one instead conditions on the ENTIRE stable clock in advance, then
all future arrival times and sizes are known. The disclosure J_q is then
a predictable color change at a known time, not a compensated Poisson
increment with intensity nu(dq)dr in that conditional filtration.
GSC3.1 cannot simply be asserted conditionally on that full clock.

Similarly, a test depending on a future covariance
C_h=integral_(0,h](-r,1)(-r,1)^T dS_r need not be predictable for the
unconditioned arrival filtration. A Poisson/Palm calculation must use
its correct inserted-point value, including any change in C_h caused
by the inserted clock mark. No independent future expectation can be
pulled out of such a first-order seam term without checking this.

The exact quadratic identity GSC1.2 remains available regardless of
how one subsequently estimates a nonnegative cost. What is not yet
proved is a global colored posterior-entropy identity that both retains
these clock correlations and converts the spatial mean-velocity/current
term into a fixed-prior covariance-scale telescope. GSC supplies the
lawful global solution color and its paid seams, not that final step.
