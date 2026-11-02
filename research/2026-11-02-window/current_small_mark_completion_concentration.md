# Finite-tail completion preserves actual small-mark concentration bounds

Date: 2026-11-02. Author: /root/signed_current.
Status: exact auxiliary reduction; independently suggested also by
/root, with a formal audit requested. It aligns PTC with bounded-jump
laws having a global-in-state small-mark lower floor.

## FTC1. Hypotheses and independent completion

Let the actual d-dimensional velocity V be cadlag, pure jump, with
zero symmetric-truncation drift and predictable even increment density
K_t(w). Let X'=V. Suppose for fixed M>0 and 0<sigma<2,

    K_t(w)<=Lambda |w|^(-d-sigma) for every w,
    K_t(w)>=lambda |w|^(-d-sigma) for 0<|w|<M.

These bounds are assumed throughout the actual time interval and at
all states/histories reached there. In particular they include a
globally defined bounded-jump row that vanishes for |w|>=M.

On an auxiliary product probability space add an INDEPENDENT compound
Poisson process B, starting from zero, with jump intensity

    lambda 1_(|w|>=M)|w|^(-d-sigma)dw.

Its total rate q_M is finite. Set

    V_bar=V+B,       X_bar=X+integral B_s ds.

In the enlarged filtration the original characteristics are unchanged,
and the completed row is

    K_bar,t=K_t+lambda 1_(|w|>=M)|w|^(-d-sigma).

It has full global stable lower bound lambda and upper bound
Lambda+lambda. It remains increment-even with zero symmetric drift.
No phase Markov property is asserted: this row may read the original
path, a component of the enlarged history. PTC explicitly permits
such predictable rows. Independent finite-rate added jumps do not
occur simultaneously with the original jumps, almost surely.

For sigma<=1 no large-jump first moment is used. The added process
has finitely many jumps on a compact interval and is a well-defined
cadlag compound Poisson process. Any finite annular compensation has
zero drift by symmetry, which is the convention required by PTC.

## FTC2. Multiplicative domination, not an additive error

Let A be any Borel terminal phase event at elapsed time u<=T. On the
event E_u that no added jump occurs before u, the two entire paths
coincide. This event is independent of the original process and has
probability exp(-q_M u). Therefore

    exp(-q_M u) P((X_u,V_u) in A)
      =P((X_bar,u,V_bar,u) in A and E_u)
      <=P((X_bar,u,V_bar,u) in A).                    (FTC1)

Applying PTC5.2 to the completed law gives, for every linear projection
a.X+b.V and radius rho,

 sup_z P(|a.X_u+b.V_u-z|<=rho)
   <=min(1,C exp(q_M T) [rho/A_u^(1/sigma)]^beta),
 A_u=integral_0^u |b+(u-s)a|^sigma ds.               (FTC2)

The power beta and C use the completed structural bounds. In
particular the actual position projection satisfies the pure power
C exp(q_M T)(rho/u^(1+1/sigma))^beta, capped by one.
There is NO additive O(u) error as rho tends to zero.

The argument works after an actual deterministic or stopping base
time, including a selected source birth: condition on its actual
history and attach a fresh independent compound Poisson completion
to the available future interval. All constants are uniform under
that conditioning. Integrating over the original birth disintegration
therefore preserves the actual source and its continuation law.

## FTC3. Scope in the source/current investigation

FTC2 supplies ASI9, and hence ASI10--11, for globally small-mark-lower
bounded-jump laws as well as full stable laws. The added jumps are
only an auxiliary domination proof; none is inserted in the actual
source populations or their entropy/current equations.

A process stopped on leaving a patch can lose its SMALL-mark lower
floor. Finite-tail completion does not repair that loss, so a separate
localization argument is still necessary for such a stopped law.
Nor does FTC2 imply an endpoint density or any exponent at least one.
