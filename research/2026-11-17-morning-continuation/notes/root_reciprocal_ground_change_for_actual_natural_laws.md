# Reciprocal ground change for an arbitrary actual natural product birth

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **RGL27**, version 2.
Status: complete auxiliary candidate; independent audit requested.

NRS constructs actual natural paths with prescribed forward marginals,
but not necessarily the original particular Doob transform used before
the compactness limit. This note supplies the inverse ground change for
ANY such actual product-born natural law. Consequently the NML moment
and NFT Fourier estimates apply to its actual reset Palm continuations
as well. No martingale-problem uniqueness is required.

## 1. Same full row and product receiver

Let m=D+sigma, 0<sigma<2, and

    g(v)=c <v>^(-m),   r(v)=g(v)/Z1,
    Z1=integral g,     Z2=integral g^2,
    a=Z2/Z1,          eta(v)=g(v)^2/Z2=r(v)g(v)/a.

Consider an EXISTING conservative natural kinetic semimartingale on a
finite horizon [0,H], with X'=V, no continuous velocity martingale, and
the full paired generator

    L_Q F(v)=PV integral [F(v+w)-F(v)]
                     q_t(w)g(v+w)/g(v) nu_D(dw),
    nu_D(dw)=|w|^(-D-sigma)dw,
    lambda<=q_t(w)<=Lambda,    q_t(w)=q_t(-w).            (RGL1)

The multiplier may be predictable, with arbitrary dependence on the
actual physical history. The initial law is the literal product
mu(dX,dI) eta(v)dv, where I is an immutable original label and mu is a
probability. Hidden initial histories may be retained; eta is independent
of their incoming values at the genuine product birth. The position law
requires no moment. Let

    H_t=(L_q g)(t)/g(V_t),     |H_t|<=C.                 (RGL2)

The bound follows from the paired small marks and full receiving-tail
estimate, exactly as for the natural generator in NRS. All formulas use
the same complete future law, including its large marks.

Then

    M_t=[a/g(V_t)] exp(integral_0^t H_s ds)             (RGL3)

is a uniformly integrable positive martingale with E M_t=1. Its initial
value changes eta to r. Under dP=M_H dP^g the initial product law is
mu(dX,dI)r(v)dv and the physical row is the ORIGINAL even q_t(w)nu_D(dw),
with zero symmetric-truncation drift. Conversely,

    dP^g/dP | F_t
      =[g(V_t)/a] exp(-integral_0^t H_s ds).             (RGL4)

The two finite-horizon path laws are mutually absolutely continuous.
The right side of RGL4 is the same product-start expression as NML4.

## 2. A direct natural Lyapunov bound, without an original-law input

For every 0<p<D+2sigma put F_p(v)=<v>^p. Directly from RGL1,

    |L_Q F_p(v)|<=C_p F_p(v).                          (RGL5)

The absolute value here is of the paired generator, not an assertion
that its uncompensated first differences are absolutely integrable.
For |w|<=1, the centered F_p difference and the two ground-ratio defects
are bounded by C_p F_p(v)|w|^2, using uniform relative derivative bounds
of F_p on unit neighborhoods. Integration pays every small mark.

For |w|>1, the departure term is bounded by C F_p(v) times the uniform
natural large-mark rate. To bound the receiver term, first take
|v'|<=2|v|+2; then F_p(v')<=C_p F_p(v), so the SAME complete row-rate
bound suffices. On |v'|>2|v|+2, |v'-v| is comparable to <v'> and

    [1/g(v)] integral g(v')F_p(v')|v'-v|^(-D-sigma)dv'
       <=C <v>^m integral_(|v'|>2|v|+2)
                                  <v'>^(p-2D-2sigma)dv'
       <=C_p <v>^(p-sigma)<=C_p F_p(v).               (RGL6)

The integral is finite precisely in the claimed range p<D+2sigma.
In particular it was not replaced by the generally divergent integral
of g(v')F_p(v') alone. This proves RGL5 with full receiving tails.

To justify its use for unbounded tests, use increasing smooth concave
truncations chi_N(F_p), with chi_N(0)=0. The Markov jump chain rule gives

    L_Q chi_N(F_p)<=chi_N'(F_p)L_Q F_p
                     <=C_p chi_N(F_p).               (RGL7)

The canonical drift satisfies the same chain rule. Bounded-test cutoff
arguments first justify Dynkin's formula for these truncations.
Stopping at velocity exits, Gronwall and monotone convergence give

    sup_R sup_(t<=H) E^g F_p(V_(t wedge tau_R))<=C_(p,H),              (RGL8)

where tau_R is the first velocity exit from the radius-R ball, with its
actual overshoot retained. The initial eta moment is finite for exactly
this p range. For Gronwall with a stopped path, bound the active
pre-stop expectation by the full stopped nonnegative expectation; this
keeps the overshoot term in the left side. Further localization handles
the arbitrary spatial/history coordinates without introducing a spatial
moment. Conservativity and cadlag paths remove the localizations.

## 3. Uniform integrability of the reciprocal martingale

For U=1/g the exact conjugation calculation is

    L_Q U=g^(-1)L_q(gU)-U g^(-1)L_qg=-H U.            (RGL9)

Here gU=1, and all paired integrals are legitimate because U grows
as F_m with m=D+sigma<D+2sigma. The jump formula and multiplication by
the bounded finite-horizon exponential in RGL3 show that M is a positive
local martingale. Its initial expectation is

    E^g M_0=integral eta(v)a/g(v)dv=1.                (RGL10)

Choose p with m<p<D+2sigma and set r0=p/m>1. By RGL8,

    sup_R sup_(t<=H) E^g |M_(t wedge tau_R)|^r0
      <=C sup_R sup_(t<=H) E^g <V_(t wedge tau_R)>^p
      <=C_(p,H).                                    (RGL11)

Thus the localized martingales are uniformly integrable, including
their exit receivers. They converge to a true martingale with initial
expectation one. This proves RGL3 without presupposing that the given
natural law arose from an original-row process. The density which
preserves the eta initial law instead is M_t/M_0; dividing by M_0 is
harmless since 1/M_0=g(V_0)/a is bounded. The form RGL3 is chosen to
recover exactly the NML original receiver r.

## 4. Identification after the change of measure

At a physical velocity jump w, the ratio of the density after and
before the jump is g(v)/g(v+w). The predictable jump compensator after
the positive martingale change is therefore

    [g(v)/g(v+w)] Q_t(v,w)nu_D(dw)dt=q_t(w)nu_D(dw)dt. (RGL12)

Take any fixed symmetric truncation radius ell. The natural drift is
the paired integral b_ell=PV integral_(|w|<=ell) wQ nu_D(dw). Its
change under RGL12 is

    integral_(|w|<=ell) w[q-Q]nu_D(dw),

which is absolutely convergent: q-Q=q(1-g(v+w)/g(v)) is O(|w|)
on bounded mark radii. Their sum is the paired integral of wq, hence
zero by original increment evenness. The position drift is unchanged,
and no continuous velocity martingale is introduced. Large marks have
the full original stable tail; none were truncated in this argument.

The initial density a/g(V_0) changes eta to r and leaves the incoming
spatial/color/history measure unchanged because the receiver was a true
product. Positivity and finiteness of RGL3 at every finite time give
mutual absolute continuity and the reciprocal identity RGL4.

## 5. Consequences for the reconstructed graph law

The original stable maximal estimate in NML5--8 uses only the original
upper bound, increment evenness, and receiver r. It therefore applies
to the original law just constructed, including a history-dependent
selection. Its same-path stopping argument with RGL4 now gives

    P^g(sup_(t<=H)|V_t|>R)<=C_H R^(-D-2sigma),
    E^g sup_(t<=H)|V_t|^p<=C_(p,H),    p<D+2sigma.     (RGL13)

Hence the full NML path/count estimates are valid at this product birth
once the actual marked count is present. The count may be correlated
with the path; its finite Poisson moments and Holder's inequality pay
the same fixed counted moments as in NML13.

Likewise NFT27 applies through RGL4 with terminal G=g/a and potential
H. With a fixed positive age buffer, it gives the same natural-law
single-frequency time-averaged bound for this actual product-born law.
Mixing genuine Palm births keeps their original birth measure and uses
Minkowski. Arbitrary future selection or a replacement decoder remains
unjustified.

NRS27 supplies exactly such actual post-reset laws despite possible
nonuniqueness of the forward martingale problem. Here disintegration is
at the reset time, incoming position/color and, if needed, incoming
history, while the fresh eta velocity is RETAINED AND MIXED. Conditioning
also on its realized new velocity would give a delta-velocity initial
law and would not satisfy this product-start theorem. The CWG spatial
graph is a zero path
occupation event. It transfers through this finite-horizon equivalent
change of measure, with the same immutable label and the same Borel
theta. No weak-limit passage of a Borel decoder is used.

This closes a representation/interface issue. It does not pay a full
spatial Fourier shell, show positive colored overlap, or solve the
unrestricted classical target.

Sources read: NML v2, blob `4e3c82f3e99140dcb5623cce6f500514d923e758`,
including its product-start likelihood and same-path stopping proof;
NFT27 v1, `eba4f32ad60b65acebe548f480efabd357f5a9a5`; NRS27 v1,
`583ed9a90d7b500a2c45f8335e213ff59512fdad`. The direct Lyapunov and
reciprocal-law reconstruction above are given here to avoid assuming
an inverse law or martingale uniqueness at the limiting product birth.

Version 2 incorporates the independent reviewer's explicit reminder to
keep the fresh receiver mixed in the Palm application. Version 1 is
preserved with blob `e1fc2dd881ab5f31eda6ac8d970655afa76ab49e`.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
