# Holder regularity from a uniformly local logarithmic square budget

Date: 2026-10-28. Author: `/root/entropy_approximation`.
Status: new proper-class theorem candidate; independent audit requested.
This strengthens the sparse-annulus theorem SAH. It retains ONE deterministic
increment envelope across all base points and does not resolve the unrestricted
measurable-kernel target.

## SLW1. Statement with the complete extra hypothesis

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, and B>0. Write

    dmu_log(w)=|w|^(-d)dw,       w!=0.

There exist a finite logarithmic window length L_*>0, an exponent gamma_*>0,
and a finite C_*, depending only on d,sigma,lambda,Lambda,B, such that the
exact classical target estimate holds for every kernel satisfying the
following additional condition.

There are deterministic Borel even functions a(w),e(w), independent of
ALL base variables (t,x,v), with

    lambda<=a(w)<=Lambda,       0<=e(w)<=Lambda-lambda,
    |k(t,x,v,w)-a(w)|<=e(w),
    sup_(r>0) int_(r<|w|<exp(L_*)r) e(w)^2 dmu_log(w)<=B. (SLW1.1)

The coefficient retains the original pointwise stable bounds and increment
evenness. The envelope inequality may be imposed for almost every increment
at every admissible base. The baseline a(w) need not be radial or constant,
and the envelope may depend on the increment direction. They are fixed
for each kernel, but may vary throughout the coefficient class.

Under (SLW1.1), with sigma=2s and the exact original domain and conventions,

    ||f||_(C^(gamma_*)((1/2,1) times B_(1/2) times B_(1/2)))
       <=C_*[||f||_(L_infinity(D))+||h||_(L_infinity(Q))]. (SLW1.2)

The exponent and constants are uniform over every permitted a,e,k. The
window length is asserted to EXIST; the proof supplies no numerical
value. A longer-window bound with the same B implies the hypothesis
for L_* by restriction. If lambda=Lambda or B=0, the deterministic
translation-invariant coefficient case is already covered by the saved
rank-one theorem.

The total integral int e^2 dmu_log may be infinite. Thus this is not
a disguised assumption of a finite global square-Dini remainder.

## SLW2. The uniform global-budget reference class

Use the established EDH theorem and its independent audit. Let l(w),b(w),
a(w) be deterministic Borel even functions with

    lambda<=l<=a<=b<=Lambda,
    int [(a-l)^2+(b-a)^2]dmu_log<=D.                     (SLW2.1)

Every actual classical kernel k with l<=k<=b has the decomposition

    k=a+r,
    |r|^2<=max((a-l)^2,(b-a)^2)
                              <=(a-l)^2+(b-a)^2.

The baseline is a rank-one Hilbert factor, b_base(z)=1, c_base(w)=a(w),
with product at most Lambda. Since
min(1,|w|^sigma)|w|^(-d-sigma)<=|w|^(-d),
its uniform critical remainder budget is at most D. Therefore EDH gives
a positive Euclidean exponent gamma and a finite estimate constant
depending only on d,sigma,lambda,Lambda,D. They are independent of the
particular deterministic endpoints and reference.

The constrained approximation and Liouville theorem for these endpoints
is FMA6 in `fixed_mask_restricted_tva.md`, frozen source
`0555f5f3aedb0e39aa44a9bc5773610c102ce375`. It supplies approximation
within the SAME interval l(w)<=k<=b(w), using the translation-invariant
Levy baseline l(w) and finite cutoff nonlinear remainder b(w)-l(w).
It does not select a general unrestricted Pucci kernel. In particular,
with D=2B there is one uniform gamma>0 such that every ancient continuous
restricted sandwich of growth exponent alpha<min(1,sigma,gamma) is
constant in phase. The full phase/top-time conclusion is the same
large-box clipping argument reconstructed in SAH6.

## SLW3. Compactness turns a long sliding window into a global budget

Let L_n->infinity, and let a_n,e_n satisfy (SLW1.1) with L_n in place
of L_*. Allow any kinetic blowup radii r_n>0, and put

    a_n'(w)=a_n(r_n w),       e_n'(w)=e_n(r_n w),
    l_n(w)=max(lambda,a_n'(w)-e_n'(w)),
    b_n(w)=min(Lambda,a_n'(w)+e_n'(w)).                    (SLW3.1)

The logarithmic measure is dilation invariant. Hence the same sliding
window bound holds for e_n', with the SAME B. The deterministic even
functions a_n',l_n,b_n are uniformly bounded. After a diagonal weak-star
subsequence on compact increment annuli,

    a_n' ->a,       l_n->l,       b_n->b

in L_infinity weak-star locally with respect to mu_log. Positivity
tests preserve lambda<=l<=a<=b<=Lambda and evenness. One may equivalently
use weak-star compactness on the sigma-finite logarithmic measure space,
whose L1 predual is separable.

Fix R>1 and the compact annulus A_R={R^(-1)<|w|<R}. For all sufficiently
large n its log width 2log R is smaller than L_n, so it is contained in
one permitted window. Pointwise,

    (a_n'-l_n)^2+(b_n-a_n')^2<=2(e_n')^2.

Weak-star convergence on this finite-measure annulus implies weak L2
convergence. Lower semicontinuity of the squared L2 norm yields

    int_(A_R)[(a-l)^2+(b-a)^2]dmu_log<=2B.                (SLW3.2)

Let R tend to infinity. Monotone convergence gives the GLOBAL budget
(SLW2.1) with D=2B. This argument deliberately extracts the TWO endpoints
and the reference together. It does not incorrectly commute weak-star
limits with max/min or squaring.

All normalized class properties are preserved by the Galilean base
translations in STF, since a_n',e_n' depend only on increments. Orthogonal
changes of coordinates, if used, preserve the logarithmic measure and
the radial windows as well.

## SLW4. One fixed exponent and the exact failure sequence

Let gamma be the global-budget reference exponent from SLW2 with D=2B,
and fix once

    0<alpha<min(1,sigma,gamma).                          (SLW4.1)

If some finite logarithmic window length L has a uniform weighted
same-time alpha estimate for all kernels in (SLW1.1), STF2 already gives
the desired positive Euclidean Holder estimate. Suppose for contradiction
that EVERY finite L lacks that particular estimate. Choose L_n->infinity
and normalized classical inputs with data norm at most one and weighted
same-time alpha seminorm tending to infinity. This is the precise fixed-
exponent failure quantifier; it avoids compactness with alpha tending
to zero.

Apply the original weighted sharp blowup STF3--STF5, retaining each
input's own coefficient and endpoints. The full stable bounds pay all
temporal-envelope estimates, so the unchanged fixed-alpha Arzela argument
gives an ancient continuous profile u with

    |u(t,x,v)|<=C[|t|^(alpha/sigma)+|v|^alpha
                                      +|x|^(alpha/(1+sigma))],
    |u(t,x,v)-u(t,y,w)|<=rho_0((x,v),(y,w))^alpha,
    u(0,0,0)=0,   u(0,x_*,v_*)=1,
    rho_0((x_*,v_*),(0,0))=1.                            (SLW4.2)

Its intermediate receiving tails have the uniform alpha growth and its
original exterior tail tends to zero exactly as in STF3.3. Pass to the
subsequence of endpoint triples in SLW3 using the same blowup radii.

## SLW5. Restricted operator stability under weak-star endpoints

For a deterministic interval l(w)<=k<=b(w), define the exact physical
extremals

    M_(l,b)^+g=(1/2)int [b(w)(delta_w^2g)^+
                                  -l(w)(delta_w^2g)^-]nu_sigma(dw),
    M_(l,b)^-g=(1/2)int [l(w)(delta_w^2g)^+
                                  -b(w)(delta_w^2g)^-]nu_sigma(dw).

The original normalized equations are sandwiched between the extrema
for their deterministic endpoints l_n,b_n. At a patched viscosity test,
split increments into |w|<epsilon, epsilon<=|w|<=M, and |w|>M.
The patched C2 test pays the small piece by C epsilon^(2-sigma).
The uniform alpha growth and the vanishing original far tail pay the
large piece by C M^(alpha-sigma)+o_n(1).

On the fixed middle annulus, the receiving values converge uniformly.
Taking their positive and negative second-difference parts is Lipschitz
in the scalar difference, so replacing those values by their limits
introduces a uniformly vanishing error. The remaining coefficient
pairings converge by weak-star convergence of l_n,b_n: the limiting
second-difference parts, multiplied by |w|^(-sigma), are fixed L1
functions relative to mu_log on that compact annulus. No pointwise
convergence of coefficients or angular smoothness is needed.

The essential-source convention is paid exactly as in the clarified
fixed-order SAH5 argument. First truncate the ORIGINAL classical
extremal at a large receiving radius M contained in the classical region
for large n. Its continuous base-variable inequality extends from
almost every base with error C M^(alpha-sigma)+o_n(1). Then insert the
small touching test; an arbitrary measurable source representative is
never evaluated at the contact.

First let n tend to infinity with epsilon,M fixed, then epsilon to zero
and M to infinity. The result is

    M_(l,b)^- u<=T u<=M_(l,b)^+ u                        (SLW5.1)

on every negative time and the whole phase space. Its endpoints and
reference satisfy the global budget D=2B by SLW3.

## SLW6. The contradiction and the actual scope

FMA6 and SLW2 now give the uniform classical-to-viscosity estimate for
this fixed restricted interval. Clip u only at remote receiving velocities
on a radius-R backward kinetic box; the source debit is
C R^(alpha-sigma), and the clipped norm is C R^alpha. Dilate by R,
apply the estimate, and send the classical approximation error to zero
at each fixed R. The transformed endpoint budget stays bounded by 2B
because mu_log is dilation invariant.

For two fixed phase points at the same fixed negative time, the normalized
Euclidean separation is O(R^(-1)); hence

    |u(t,z)-u(t,z')|<=C_(z,z') R^(alpha-gamma)->0.         (SLW6.1)

Continuity at time zero contradicts the two distinct values in (SLW4.2).
Thus some finite L_* has a uniform weighted same-time alpha estimate,
and STF2 supplies (SLW1.2), with a positive exponent such as
alpha/(1+sigma) after the usual nested-cylinder localization.

The proof uses EDH only on the GLOBAL-budget limit interval. It does
not assume finite total square budget for the original envelope, replace
a given law by a cutoff-generator law, or pass an infinite Borel
coefficient through an unidentified martingale problem. Everything up
to the final constrained approximation remains at the original classical
equation/viscosity level.

The sparse-band theorem SAH is a special case: put e=(Lambda-lambda)1_S.
For bands of log width W with left endpoints separated by at least L,
any log window of length L contains total occupied log length at most W
(assuming L>=W). Thus its window budget is at most
(Lambda-lambda)^2 |S^(d-1)|W. One may alternatively choose the safer
gap L+W, which plainly has the same bound.

For lambda<Lambda the coefficient class also includes infinite
Rademacher-labelled sparse bands outside every finite bounded-Hilbert
plus-square-Dini representation, by SAH7's fixed-time phase Bessel
argument. This supplies a strict proper-class extension.

The theorem imposes a common deterministic increment envelope with
sufficiently small square mass on every sufficiently LONG logarithmic
window. Arbitrary kernels active at full amplitude on every scale need
not satisfy it. A time- or state-dependent envelope is not covered.
No assertion about the complete unrestricted target follows.
