# Cost of creating a predictable drift by a stable jump tilt

Date: 2026-10-28. Author: /root.
Status: complete auxiliary estimate; independent audit requested.
This is a control-cost diagnostic, not a Holder theorem or a proof
that every possible coupling has the same obstruction.

## DTC1. Exact predictable drift construction at supercritical order

Let 1<sigma<2. At each predictable base let K(w) be even and between
lambda |w|^(-d-sigma) and Lambda |w|^(-d-sigma). Start from an existing
pure-jump semimartingale with zero symmetric-truncation drift. For
r<=1 define its predictable covariance matrix

    M_r=integral_(|w|<=r) w tensor w K(w)dw.

Its eigenvalues are between c lambda r^(2-sigma) and
C Lambda r^(2-sigma). Given a predictable desired vector b, put

    eta=M_r^-1 b,
    f(w)=(eta.w) 1_(|w|<=r),
    K'(w)=(1+f(w))K(w).

Choose r=min(1,c0(1+|b|)^(-1/(sigma-1))) with a sufficiently small
structural c0. Then |f|<=1/2, and the changed jump compensator is still
stable-comparable, though no longer increment-even. The actual change
of the drift for truncation w1_(|w|<=1) is EXACTLY

    integral w f(w)K(w)dw=M_r eta=b.

This is a change of law of the original paths, not an assertion that a
spatially shifted path has the same rough coefficient. Standard marked
Poisson exponential change of measure applies on bounded horizons when
the predictable squared-tilt budget has a deterministic integrable
upper bound. Bounded f and that bound give a true uniformly integrable
likelihood martingale, not merely a formal local density. The new law's
compensated velocity drift is b, with kernel K' above.

The per-time squared-tilt budget is

    E=integral f(w)^2 K(w)dw
       =b^T M_r^-1 b <= C |b|^2 r^(sigma-2)
       <=C (1+|b|^(sigma/(sigma-1))).                  (DTC1.1)

For |f|<=1/2 both relative-entropy integrands
(1+f)log(1+f)-f and -log(1+f)+f are comparable to f^2.
Thus this is also the structural entropy/Hellinger cost scale.

## DTC2. The power cannot be improved within bounded small-jump tilts

Conversely let |f|<=1/2, supported on |w|<=1, with finite budget
E=integral f^2 K, and let b=integral w f K. The latter integral is
absolutely convergent by Cauchy--Schwarz and the finite local second
moment. For any 0<r<=1,

    |b| <= C E^(1/2) r^(1-sigma/2)+C r^(1-sigma).

The first term is Cauchy--Schwarz on |w|<=r; the second uses |f|<=1/2
and the stable upper bound on the complementary bounded annulus.
For E>=1 take r=E^(-1/sigma). Then

    |b|<=C E^((sigma-1)/sigma).

For E<1 Cauchy--Schwarz on the whole unit ball gives |b|<=C E^(1/2).
Consequently any sufficiently large b requires

    E>=c |b|^(sigma/(sigma-1)).                        (DTC2.1)

No regularity of the predictable original row is used. This lower bound
applies only to uniformly bounded relative tilts on bounded increments;
it is not a universal lower bound over all changes of measure or controls.

## DTC3. Why the elementary terminal-bridge idea is critical

A proposed velocity correction of deterministic magnitude comparable
to tau^(1/sigma-1), where tau=T-t, has the usual stable fluctuation
over remaining-time magnitude. Within the above class its instantaneous
cost is at least c/tau. Its integrated budget therefore diverges at T.
This calculation rules out paying THIS prescribed critical drift with a
finite uniform entropy budget by DTC1. It does not prove that every
successful coupling needs that magnitude at every time, nor that a
divergent entropy alone implies singularity of all candidate path laws.

More fundamentally, a drift tilt does not synchronize arbitrary rough
rows at two different positions: their ratio can have infinite
small-jump Hellinger cost even when both obey the same stable bounds.
The actual reset/Fourier argument's common-continuation requirement
cannot be replaced by a claim of quasi-invariance under spatial shifts.
The unrestricted fixed-contrast target remains unresolved.
