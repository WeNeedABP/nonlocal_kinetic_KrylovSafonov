# Integrability of the full inverse hinge source

Date: 2026-10-28. Author: /root/ihl_audit.
Status: quantitative corollary of IHL for a whole bounded-jump law;
the missing boundary lift is not supplied.

Assume all hypotheses of HHE and IHL, and in addition that the actual
kernel vanishes for |w|>R and obeys the stable upper bound inside R.
Write sigma in (0,2), g=|b-c| and z=|T_y|=1/g on the active inverse
domain. Let beta>0 be the bounded-jump PTC exponent. For every
0<q<beta, IHL gives T_y in L^{2+q} on compact inverse-coordinate
rectangles over a compact positive-time strip.

The exact scalar hinge bracket gives

    ell_c(v) = (1/2) integral (|w|-|v-c|)_+ K(w)dw
             <= Lambda integral_g^R (w-g) w^{-1-sigma}dw,

where the integral is zero if g>=R. Consequently:

* If 0<sigma<1, ell_c<=Lambda R^{1-sigma}/(1-sigma).
* If sigma=1, ell_c<=Lambda log(R/g) on g<R.
* If 1<sigma<2, ell_c<=Lambda g^{1-sigma}/(sigma(sigma-1)).

For the last bound one can extend the integral to infinity and
evaluate it exactly. The first bound follows by discarding the
negative -g term. The middle exact expression is
Lambda[log(R/g)-1+g/R], which is nonnegative and bounded by the
displayed logarithm. These are bounds on the full original hinge
source, not on a selected annulus.

Since qtilde=ell_c/g^2 under the inverse change, this proves:

1. For 0<sigma<1, qtilde belongs to L^{1+q/2} locally.
2. For sigma=1, qtilde belongs to L^{1+epsilon} locally for every
   0<epsilon<q/2. Indeed z^{2(1+epsilon)}log_+(Rz)^{1+epsilon}
   is bounded by a constant times 1+z^{2+q}.
3. For 1<sigma<2, qtilde is bounded above by a constant times
   |T_y|^{1+sigma}. Thus L^{(2+q)/(1+sigma)} follows when
   q>sigma-1; no such inequality is asserted for the structural
   PTC exponent in general.

The finite HHE identity itself supplies integrability of the full
source even in case 3 when the displayed exponent is at most one.
Under the stable lower bound near zero it also gives the familiar
occupation inverse-gap moment of order sigma-1; that fact does not
improve the terminal PTC exponent.

The bounded-jump assumption is essential to the first two conclusions
for the full hinge: for a full stable law with sigma<=1 the large-jump
first moment is infinite. The finite annular IHL conclusion remains
valid in its separately stated setting.

This refinement pays improved source integrability in inverse
coordinates, but no arbitrary inverse-coordinate test is yet admitted
in IHL3.2. In particular an L^{1+epsilon} source does not by itself
justify a boundary disintegration for an L1 physical current.

## Threshold averaging is weaker than the actual-law estimate

For any finite occupation measure rho dt dx and any measurable finite
b, Fubini already gives, for 0<q<1 and M<infinity,

    integral_{-M}^M dc integral rho |b-c|^{-q} dt dx
       <= C(M,q) integral rho dt dx.

The bound follows by maximizing the integral of |b-c|^{-q} over an
interval of fixed length; the maximum occurs when b is in its center.
Thus the inverse tangential derivative is superquadratically integrable
for almost every threshold c under the algebraic IHL hypotheses,
without using an actual jump law. What PTC additionally pays is the
estimate for every prescribed threshold, with structural quantitative
control, including conditionally past-known thresholds. Mere existence
of a generic good threshold is therefore not a substitute for the
missing source-boundary argument.
