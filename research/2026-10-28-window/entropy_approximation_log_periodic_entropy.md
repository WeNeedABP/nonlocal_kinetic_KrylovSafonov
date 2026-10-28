# Actual entropy for arbitrary measurable log-periodic radial fields

Date: 2026-10-28. Author: `/root/entropy_approximation`.
Status: new theorem candidate; independent audit requested.
This permits persistent full-amplitude radial variance. It is not the
unrestricted stable-kernel theorem. The inherited angular lemma AE4 is
extended to geometric atomic radial measures; the inherited finite/Hilbert
radial-field results do not assert this continuum phase-indexed case.

## LPE1. Statement and conventions

Put sigma in (0,2), nu(dw)=|w|^(-d-sigma)dw, and
`dmu_c(w)=|w|^(-d)dw=dq dtheta`, w=exp(q)theta. Fix P0<infinity.
For one FIXED global period 0<P<=P0, suppose an existing conservative
kinetic law has an even predictable actual multiplier k_t(w), between
fixed positive stable bounds, of the form

    k_t(w)=A_t(theta, log|w| mod P)+d(t,w)+r_t(w).       (LPE1.1)

Here A is jointly measurable, predictable in time/path, antipodally even,
and uniformly bounded; its bound is structural. Its phase variable lies
in [0,P), with no continuity or variation assumption. The function d is
bounded, deterministic in time and increment, and even. It need not be
log-periodic. Only the FULL actual multiplier is assumed elliptic.

For the actual forward law, let

    E_r=int_0^T E int |r_t(w)|^2 min(1,|w|^sigma)nu(dw)dt. (LPE1.2)

Under the same moment/weak-forward conventions as ARE/EAD, finite E_r
implies absolute continuity of the phase occupation and

    int_0^T int (1+rho)log(1+rho) dzdt
                 <=C(d,sigma,stable bounds,||A||,P0)(1+T+E_r). (LPE1.3)

The initial probability can in particular be arbitrary compactly
supported. The proof uses the positive entropy rectangle of scalar_entropy
and does not infer entropy for a different generator. At P=0, interpret
A as radius independent; the same conclusion is inherited AE4--5/ARE.
The constants remain uniform as P decreases to zero.

If the stronger PATHWISE bound

    int |r_t(w)|^2 dmu_c(w)<=B                           (LPE1.4)

holds almost everywhere, this law has no nontrivial initial binary tag
visible in its current position for almost every physical time. This
last conclusion has the exact RCE communication scope, proved in LPE7.

## LPE2. Geometric radial channels disintegrate the stable measure

For a in [0,P), write r_j=exp(a+jP), j in Z. Define

    N_(theta,a,P)(p,b)
       =sum_j r_j^(-sigma) int min(p(z),p(z+(0,r_j theta)))
                          |b(z+(0,r_j theta))-b(z)|^2 dz. (LPE2.1)

All terms are nonnegative. The elementary partition q=a+jP gives

    int_0^P sum_j F(exp(a+jP)) exp(-sigma(a+jP)) da
                      =int_0^infinity F(r) dr/r^(1+sigma). (LPE2.2)

The corresponding symmetric generator is

    A_(theta,a,P)phi
       =(1/2)sum_j r_j^(-sigma)
           [phi(z+(0,r_j theta))+phi(z-(0,r_j theta))-2phi(z)].

Its Levy measure puts half of r_j^(-sigma) at each sign. Integrated over
(theta,a), these generators are exactly the original isotropic stable
generator, with the same polar normalization as AE5. The one-sided
minimum energy (LPE2.1) agrees with its symmetric minimum energy by
translation. Antipodal symmetry of the coefficient ensures the original
increment-even generator is represented correctly.

For any fixed ratio interval [cR,CR], with 0<c<C<infinity,

    #{j:cR<=r_j<=CR}<=1+log(C/c)/P.                    (LPE2.3)

Consequently its weighted mass is at most
`C_(c,C,sigma)(1+1/P) R^(-sigma)`. Also
`sum_j r_j^(-sigma) min(1,r_j^2)` is finite, uniformly in a with bound
C_sigma(1+1/P). Thus the individual channel generators are legitimate
and their L1 smooth-test bounds are integrable in a. No lower bound for
P is imposed.

## LPE3. Integrated posterior estimate for ONE geometric channel

Use exactly AE4's triangular smoothing S_h, for all h>0. Let mu be any
phase probability and b_h=S_h(f mu)/p_h, p_h=S_h mu, for ONE bounded
label f. Its posterior variance R_h=int p_h b_h^2 decreases with h.
Let Delta be an upper bound for its total variance drop, for example
the square of the range of f. Then uniformly in theta and a,

    int_0^1 N_(theta,a,P)(p_h,b_h)dh
                          <=C(1+1/P) Delta.           (LPE3.1)

We prove this rather than replacing a radial integral by point sampling.

For short marks r_j<=h^(1/sigma), use AE2's two-edge randomized path
with intermediate mark q in B(r_j theta/2,r_j/8). The resulting density
in q is bounded by

    C sum_j r_j^(-d-sigma)
               1_{3r_j/8<=|q|<=5r_j/8}
                    <=C(1+1/P)|q|^(-d-sigma),         (LPE3.2)

by (LPE2.3). The same bound applies to the other edge after translation.
Both edge lengths are at most 5h^(1/sigma)/8. AE4's local density ratio
therefore changes ordinary p_h-weighted differences to minimum-weighted
differences with one structural constant. The audited scalar shear-path
comparison then gives

    N_short<=C(1+1/P) F_(B_h)(p_h,b_h).                (LPE3.3)

Its h integral is at most C(1+1/P)Delta by the exact posterior variance
dissipation identity. All channel summations are justified by Tonelli.

For long marks divide them into
`2^k h^(1/sigma)<=r_j<2^(k+1)h^(1/sigma)`, k>=0. AE4's common-observation
inequality and auxiliary overlap apply POINTWISE to every such mark,
with enlarged smoothing ell_k=4*2^(k sigma)h. They bound its minimum
posterior difference by C(R_h-R_(ell_k)), independently of the mark's
phase and direction. The channel mass of this shell is at most
`C(1+1/P)2^(-k sigma)/h`, so

    N_long<=C(1+1/P) sum_(k>=0) 2^(-k sigma)
                           (R_h-R_(4*2^(k sigma)h))/h. (LPE3.4)

For every Q>=1, AE4's exact logarithmic telescoping gives

    int_0^1 (R_h-R_(Qh))dh/h<=Delta log Q.              (LPE3.5)

The summable series `sum_k 2^(-k sigma)(log4+k sigma log2)` proves
(LPE3.1). This uses no false instantaneous directional dissipation
comparison and no smoothness of the coefficient label.

## LPE4. Arbitrarily many phase labels have a finite total payment

At one fixed physical time take the actual phase prior mu. For each
(theta,a) set

    b_(theta,a,h)=S_h[A(.,theta,a)mu]/p_h.

This is one bounded label for ALL geometric radii exp(a+jP). Therefore
(LPE3.1) applies to it, with a uniform range bound. Integrate in a over
[0,P) and in theta. The geometric-channel factor cancels the phase
length exactly at the required scale:

    int_0^1 int_S int_0^P
        N_(theta,a,P)(p_h,b_(theta,a,h)) da dtheta dh
                         <=C P(1+1/P)<=C(1+P0).       (LPE4.1)

This is the new mechanism. The phase label may vary arbitrarily with
a; no finite partition approximation with a diverging number of labels
is used. The common variance for one label is reused at its recurring
geometric radial marks.

## LPE5. Actual entropy with deterministic correction and square remainder

Use the SAME triangular smoother for every part of the actual equation.
After subtracting a fixed small elliptic reference c, the actual posterior
coefficient at w is

    B_(w,h)=b_(theta,a,h)+d(t,w)-c+R_(w,h),
    a=log|w| mod P,
    R_(w,h)=S_h[r(.,w)mu]/p_h.

In posterior spatial/velocity displacement at this fixed mark, the
bounded deterministic term d(t,w)-c has exactly ZERO difference. Thus
its minimum-weight square error is at most twice the periodic part's
error plus twice the remainder part's error. The first, integrated in
h and nu, is bounded by (LPE4.1), using (LPE2.2).

For the remainder, EAD3's same-smoother posterior displacement estimate,
as reconstructed in ARE4, is

    int min(p_h,p_h(.+(0,w))) |Delta R_(w,h)|^2
        <=C min(1,|w|^2 h^(-2/sigma)) E_mu |r(.,w)|^2.

Integrating h from zero to one gives at most
`C min(1,|w|^sigma) E_mu |r(.,w)|^2`. Integrating in nu and physical time
pays precisely E_r. All these quantities use the SAME ACTUAL prior and
coefficient; the generator is never replaced by its periodic reference.

The scalar entropy pair inequality uses only full actual ellipticity.
Its full posterior error has now been paid. The positive entropy
rectangle is exactly ARE5/AE5: the auxiliary h dissipation dominates
minus the h derivative of entropy, the initial smoothed entropy is
integrable in h, the h=1 entropy is bounded, and terminal entropy is
nonnegative. Consequently (LPE1.3) follows uniformly as h tends to zero
by convex lower semicontinuity and the approximate identity. Weak-test
and Fubini justifications follow from LPE2's integrable channel-generator
bounds and EAD's finite remainder payment. The periodic reference need
not itself define an elliptic process.

## LPE6. Conditional averaging and all kinetic scales

For an actual predictable decomposition, condition at a deterministic
restart and then on the current phase. The periodic field is averaged
in the separable L2 space of S times [0,P), retaining its uniform bound
and measurability; its period remains P. The remainder is averaged in
its weighted L2 space and its squared norm decreases by Jensen. This
supplies the actual forward equation, not a false state-only assertion
about the original path compensator. The deterministic correction stays
deterministic. The same argument works after any positive-probability
past event and preserves the event's initial tag.

A kinetic dilation by r sends q to q+log r. Modulo P, this is a
measure-preserving phase rotation. The global period and field bound
are unchanged. The critical logarithmic remainder norm is invariant,
and its square-Dini payment is bounded by that norm. The entropy constant
in (LPE1.3) is therefore uniform at every normalized scale whenever
(LPE1.4) holds. The period-zero angular case is covered by ARE with the
same structural uniformity.

## LPE7. Consequence for immutable spatial labels

Under (LPE1.4), repeat the audited RCE3--5 argument verbatim with LPE5
as its conditional entropy input. At a deterministic restart inside a
fixed normalized compact box, (LPE1.3) gives a uniform small-set occupation
bound, independent of the entrance event's probability. A kinetic
Lebesgue density point of the tag-one set is available from the actual
phase occupation density. Actual tagged full support provides a positive
tag-zero entrance event into its lower quarter box. Uniform stable
confinement gives occupation at least 3tau/4 in the box, while entropy
pays less than tau/4 in the small complement of the tag-one set. This
contradicts an immutable spatial tag. No strong Markov selection is used.

In particular the conclusion survives removal of LSP's fixed finite
testing channel J: put d=-J/nu. This deterministic correction has zero
posterior displacement, irrespective of its logarithmic large-radius
square norm. The full residual multiplier retains its positive lower
bound. LPE is an actual-law entropy and communication theorem for this
specified reference structure, not universal spatial-label rigidity.
