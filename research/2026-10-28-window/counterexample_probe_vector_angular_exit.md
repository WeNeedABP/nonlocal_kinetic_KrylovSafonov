# Actual vector Riccati angular exit and its limits

Date: 2026-10-28. Author: `/root/counterexample_probe`.
Status: pathwise derivation and actual-law support construction;
independent reconstruction requested. No scattering-density claim.

This accompanies VPI's two-halfspace interface calculation. Its purpose
is to identify the additional variable that distinguishes d>=2 from
the scalar Riccati problem, without mistaking an angular exit law for
a kinetic counterexample.

## VAE1. Actual-law assumptions and first-coordinate explosion

Let M be a d-dimensional semimartingale with no Brownian part, zero
symmetric-truncation drift, and predictable even jump density

       k_t(w)|w|^(-d-sigma),       lambda<=k_t(w)<=Lambda.

Consider its maximal pathwise vector Riccati equation

       Z_t=z+M_t+integral_0^t a(Z_s)_1 Z_s ds,       a>0.       (VAE1.1)

The first component is exactly the scalar Riccati equation. Its
projected jump density is even and lies between

       c_(d,sigma) lambda |u|^(-1-sigma)
       and c_(d,sigma) Lambda |u|^(-1-sigma),

where c_(d,sigma)=integral_(R^(d-1))
(1+|eta|^2)^[-(d+sigma)/2]deta. Projection changes the truncation
only by an integrable even-annular term whose first moment is zero.
Thus REX applies to Z_1: it explodes to +infinity in finite time
zeta almost surely, with the same type of uniform mean-lifetime bound.

On a finite physical interval the stable-upper noise has a finite
left limit after the usual bounded predictable coefficient extension:
small jumps are square integrable, and large jumps have finite count.
Fix a path outside this null set and write m(t)=M_1(t), Y=Z_1-m.
Then Y is absolutely continuous, nondecreasing, and

       Y'=a(Y+m)^2.

Near zeta, Y goes to +infinity and m remains bounded. Hence

       d(1/Y)/dt=-a(1+m/Y)^2 ->-a,
       Y(t)~1/[a(zeta-t)].                                  (VAE1.2)

The other coordinates cannot explode earlier while Z_1 stays finite:
they solve linear equations with coefficient aZ_1 and bounded noise.
Thus the vector and first-coordinate lifetimes agree.

## VAE2. Finite angular limit, pathwise

Put A(t)=integral_0^t aZ_1(s)ds and q(t)=exp(-A(t)). On a final
interval where Y>0,

       (A-log Y)'=-a m-a m^2/Y.

The right-hand side is integrable up to the finite zeta. Therefore

       A(t)-log Y(t)->ell in R,
       q(t)->0,       q(t)Z_1(t)->C_1=exp(-ell)>0.           (VAE2.1)

Before that final interval q is bounded and has finite variation;
on the final interval Z_1>0 and q decreases to zero. Thus q has
finite total variation on the whole finite lifetime. Variation of
constants and integration by parts give, for each coordinate j,

       q(t)Z_j(t)=z_j+integral_0^t q(s)dM_j(s),
       integral_0^t q(s)dM_j(s)
          =q(t)M_j(t)-integral_0^t M_j(s)dq(s),              (VAE2.2)

where M(0)=0 and q is continuous. The last integral has a finite
limit since M is bounded and q has finite variation. Consequently

       q(t)Z_j(t)->C_j in R,
       Z'(t)/Z_1(t)->W=(C_2,...,C_d)/C_1 in R^(d-1).        (VAE2.3)

The limiting velocity direction is
(1,W)/(1+|W|^2)^(1/2), strictly inside the positive hemisphere.
No regularity, Markov property, uniqueness, or deterministic nature
of the multiplier was used. In contrast to d=1, this limiting
direction is a genuine possible boundary variable.

## VAE3. Uniform topological support on compact starting sets

For every compact set of starting states K and every nonempty
open ball B in R^(d-1), there is a p(K,B)>0, depending also on the
fixed structural data, such that every actual law in VAE1 satisfies

       inf_(z in K) P_z(W in B)>=p(K,B).                    (VAE3.1)

Here is a direct original-channel construction. Choose a center
w_0 in B and epsilon>0 so small that

       |(x'+e')/(x_1+e_1)-w_0|<radius(B)

whenever |x-R(1,w_0)|<=epsilon R, |e|<=epsilon R, and R>0.
After decreasing epsilon, the same conditions ensure x_1>=R/2.

Take R large, and use the fixed even lower-kernel channel supported
on two balls of radius epsilon R/10 around +/-R(1,w_0). Its
intensity is finite, positive and comparable to R^(-sigma), with
constants depending on B and epsilon. Mark the positive ball.

Choose a short deterministic first interval delta>0. If the residual
noise stays in a fixed unit ball and no selected mark has occurred,
the vector ODE stays in one fixed compact set K_1, uniformly over
starting points in K. Such a delta and K_1 follow from ordinary
local ODE bounds, with the noise subtracted before differentiation.
Choose R so large that K_1 is contained in the ball of radius
epsilon R/10. The stable-upper stopped-noise estimate makes the
bounded-residual event have conditional probability at least 3/4
after reducing delta if necessary.

As in REX3, remove the ENTIRE even selected channel when calculating
the pre-mark event. The no-mark likelihood and first-positive-mark
compensation formula give a strictly positive lower bound for:
a positive selected mark occurs before delta while the residual
path has stayed in that compact set. This uses neither independence
from an adaptive remainder nor subtraction of a rare-jump probability
from a larger error. At the selected mark, the new position x obeys
|x-R(1,w_0)|<=epsilon R after harmless enlargement of R.

Restart the noise at this mark. On the event

       sup_(0<=t<=C/R)|M_(mark+t)-M_mark|<=epsilon R,

the scalar comparison in REX forces explosion by time C/R, where
C is a fixed constant depending on a and epsilon. The conditional
probability of this event is at least

       1-C_0 epsilon^(-sigma) R^(-1-sigma),

so it is at least 3/4 for sufficiently large R. On this event Z_1
stays positive; hence the restarted q decreases from 1 to 0.
Formula (VAE2.2) at the lifetime gives

       |C-x|=|integral M dq|<=epsilon R.

The ratio condition selected above puts W in B. Multiplication of
the pre-mark lower bound and the uniform conditional post-mark
bound proves (VAE3.1).

This is support in open angular balls. It does NOT prove domination
of Lebesgue measure, total-variation overlap of two angular laws,
or contraction on arbitrary Borel angular partitions. Full support
alone is compatible with mutually singular probability measures.

## VAE4. Conditional profile representation and gluing obligation

For a bounded C2 vector profile satisfying

       M^-F<=-a z_1 z.dot.grad F<=M^+F,

the RRM selector, source-variable mollification, finite jump cutoff,
and relaxed-control construction extend dimension by dimension.
One can use the same global clock c(z)=1/(1+|z|^2), because
|c(z)a z_1 z|<=a. The finite-dimensional stable second-moment and
tail bounds used there are unchanged in form. This produces an
actual VAE1 realization with F(Z) a bounded local martingale.

If, in addition, F(r theta) has a continuous radial trace G(theta)
locally uniformly on the open positive hemisphere, (VAE2.3) and
bounded optional stopping give

       F(z)=E_z G((1,W)/(1+|W|^2)^(1/2)).                   (VAE4.1)

The almost-sure limiting direction is strictly interior to that
hemisphere, so local uniformity suffices; no uniform estimate near
grazing is silently assumed.

For the minus halfspace, reflect Z to -Z and obtain the analogous
negative-hemisphere exit representation. A whole-space planar
profile would need both representations to produce the SAME full
radial trace g on both hemispheres and at grazing, and then satisfy
the kinetic equation at q=0. Without a proved incoming angular-law
limit and a fixed choice of generator/law, these identities should
not be compressed into an asserted common linear scattering operator.

VPI proves that continuous punctured gluing with the interface
inequality already forces constancy. The present support statement
does not remove its continuity hypothesis. An actual fixed-contrast
counterexample has not been produced.
