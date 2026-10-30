# Why the dominated-source potential equation still needs its exact source

Date: 2026-10-30. Author: /root/fractional_flux.
Status: exact auxiliary counterdiagnostic. It is not an original-law example
and not a counterexample to the target.

The positive potential of flux_dominated_source_positive_potential.md gives
an equation with a scalar positive jump operator and a bounded phase reaction.
For 0<sigma<1, those bounds, even together with the exact potential/current
pair relation and fibrewise zero reaction mass, do not imply spatial density
or communication. The following calculation identifies the lost information.

Set R=1 and use that file's p=(j_(2-sigma)+h_sigma)/2, g_sigma and
kappa_sigma=sigma/(sigma+2). Since 2-sigma>1, the Bessel kernel is bounded
near zero, is positive there, and decreases exponentially at infinity.
Therefore h_sigma and p are globally comparable:

    0<c_sigma<=h_sigma(v)/p(v)<=C_sigma<infinity.

The fixed positive jump operator B in that file is convolution by p''.
Put

    a(v)=h_sigma(v)/p(v),
    c(v)=kappa_sigma-(p*g_sigma)(v)/p(v).

The sub-convolution estimates and g_sigma<=h_sigma prove |c|<=C_sigma.
Moreover integral c(v)p(v)dv=0. Distributionally,

    B(a p)+c p
      =p''*h_sigma+kappa_sigma p-p*g_sigma
      =p*(g_sigma-kappa_sigma delta_0)
                         +kappa_sigma p-p*g_sigma
      =0.                                                   (PRC1)

Now let m be any finite nonnegative spatial measure, including a singular
one, and on an open physical-time interval define

    mu(dt,dx,dv)=dt m(dx)delta_0(dv),
    rho=p*_v mu=dt m(dx)p(v)dv,
    j=p*_v(v mu)=0.

Equation (PRC1) gives

    partial_t rho+partial_x j=B(a rho)+c rho=0.                (PRC2)

It has a uniformly positive bounded scalar collision coefficient, bounded
reaction, exact fibrewise reaction cancellation, the exact pair relation,
and the exact original-current formula. Any Borel partition of m is a
nontrivial conserved spatial color for this auxiliary system.

Nevertheless mu does NOT solve the original stable kinetic forward
equation for any uniformly positive stable row. At a velocity test whose
nonnegative increment vanishes near zero and is positive on a finite
annulus, the original jump generator at velocity zero is strictly positive,
whereas the time-independent mu has zero left-hand derivative. Thus (PRC2)
cannot be used as an admissible target counterexample.

The conclusion is only that a proof using the new potential equation must
retain more than the bounds on a and c and the zero-mass identity. In the
actual representation, c is a specified functional of the SAME original
row and measure that determine a; the artificial coefficient above need
not obey that relation. The actual sharp ancient field provides further
structure as well. Neither of those inputs has been replaced by this
counterdiagnostic.
