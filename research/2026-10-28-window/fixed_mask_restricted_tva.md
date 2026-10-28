# Classical approximation for a fixed even roughness envelope

Date: 2026-10-28. Author: `/root`.
Status: complete candidate extending SBA; independent audit requested.
The full unrestricted target remains unresolved.

## FMA1. Precise fixed-mask class

Keep the physical normalization and all strip, continuity, interior
cylinder, and classical conventions of SBA1 in
`sparse_annulus_restricted_tva.md` (frozen source
22b7bc61cd4a731a5086e0ad3d592c95e65228fe). Fix a measurable EVEN function
m:R^d\{0}->[0,1], independent of every base variable, and a constant
a0 in [lambda,Lambda]. Define

    l(w)=a0+(lambda-a0)m(w),
    b(w)=a0+(Lambda-a0)m(w),
    g(w)=b(w)-l(w)=(Lambda-lambda)m(w).                  (FMA1.1)

The allowed coefficients are even k(z,w) with l(w)<=k(z,w)<=b(w).
Let M_m^+ and M_m^- be their exact extremals:

    M_m^+u=(1/2)int [b(w)(delta_w u)^+-l(w)(delta_w u)^-]nu,
    M_m^-u=(1/2)int [l(w)(delta_w u)^+-b(w)(delta_w u)^-]nu.

Every bounded continuous viscosity sandwich

    M_m^-u-H<=Tu<=M_m^+u+H                              (FMA1.2)

has the local classical approximation asserted in SBA1, with the exact
source bound |h_n|<=H and realizing kernels in THIS SAME interval
[l(w),b(w)] for every increment. No integrability assumption on m is
needed for this approximation statement. In particular m=1 includes
the inherited unrestricted TVA, while m=1_E gives SBA.

## FMA2. Uniform one-sided smoothing keeps the mask

The concave scalar integrand is F_w(q)=b(w)q-g(w)q^+. Its Jensen defect
is exactly

    F_w(Eq)-E F_w(q)=g(w)[E q^+-(Eq)^+].                (FMA2.1)

Since 0<=g<=Lambda-lambda, every three-scale defect bound in the
inherited JSR proof is unchanged. Kinetic group translations preserve
w and hence m; the time/velocity reflection preserves m because it
is even. The semiconcave a.e. and nonlocal integrability argument uses
the same positive ellipticity and translation invariance. Thus the
two separate smooth inequalities, ordered barrier patch, and tail
payment of TVA2 and SBA2 hold for M_m^+/-.

One must use this masked Jensen identity. It would be invalid to first
approximate an unrestricted sandwich and then merely assert that the
resulting kernels respect m.

## FMA3. The cutoff is only in the nonlinear gap

The fixed additive baseline is L_l, with the full density l(w)nu(dw)
down to zero. For epsilon,eta>0 define

    P^+u=L_l u+(1/2)int_(|w|>epsilon)g(w)p_eta(delta_w u)nu,
    P^-u=L_l u-(1/2)int_(|w|>epsilon)g(w)p_eta(-delta_w u)nu.
                                                               (FMA3.1)

For each fixed smooth bounded barrier a, the difference from the exact
extremal is bounded by

    C||D_v^2 a||_infinity epsilon^(2-sigma)
                                 +C eta epsilon^(-sigma).       (FMA3.2)

Choose epsilon after the barrier jets, then eta. The finite intensity
of g 1_(|w|>epsilon)nu gives the same smooth Lipschitz nonlinear equation
between barriers as TVA4. Its exact selector is

    k(z,w)=l(w)+g(w)1_(|w|>epsilon)
       {theta beta(delta_w u/eta)+(1-theta)beta(-delta_w u/eta)}.
                                                               (FMA3.3)

At most one beta term is nonzero. Therefore l<=k<=b, evenness is
preserved, and no source error remains after realization. Notice that
the small-increment baseline is l(w), not lambda: replacing it by lambda
would generally leave the prescribed interval and invalidate the claim.

## FMA4. Classical existence needs no smoothness of the increment mask

Use the deterministic symmetric Levy process with density l(w)nu(dw)
for the additive baseline. The moving-coordinate convolution evolution
has characteristic exponent integral_s^t psi_l(eta-r xi)dr, exactly as
in SBA4. Positivity, derivative commutation, BUC strong continuity, and
derivative-norm contractions follow from its convolution representation.

The finite nonlinear remainder in (FMA3.1), after the temporary scalar
cap, is globally Lipschitz on BUC. Its shifts are time-continuous in
application to BUC^k: truncate the finite measure to bounded increments,
use uniform continuity there, and then discard its measure tail. The
coefficient functions from the compactly patched barriers have the
same velocity decay of all nonconstant jets as in TVA5. Indeed, outside
large |v| their nonzero receiver parts have |w| comparable to |v| and
bounded receiving volume; l,g are bounded, and derivatives are taken
on the smooth receiver functions, NEVER on m. The bound is
C_k(1+|v|)^(-d-sigma). This also applies to p_eta of those differences,
with constants depending on eta and derivative order. Thus the same
large-velocity truncation verifies time continuity in moving BUC^k.

Picard construction, order comparison after adding C Id, the inactive
cap, and derivative induction with Gronwall are exactly the arguments
spelled out in TVA5 and SBA4. Their only required properties have just
been checked. The baseline's small-jump classical integral is paid by
two phase derivatives and its tail by boundedness. The resulting
solution is classical. Using (FMA3.3) and the source q of TVA4 yields
|h|<=H on the prescribed cylinder and the same barrier convergence.
This proves FMA1. Neither smoothness of m nor a finite total rate of its
uncut nonlinear part was used.

## FMA5. Uniform EDH and Liouville under a global logarithmic square budget

Assume now

    int_(R^d\{0}) m(w)^2 |w|^(-d)dw<=W<infinity.        (FMA5.1)

Every realizing kernel has k=a0+r with
|r(z,w)|<=(Lambda-lambda)m(w). Thus its small-increment EDH budget is
at most (Lambda-lambda)^2 W, and the scalar Hilbert factor norm is
a0<=Lambda. EDH gives one exponent gamma>0 and constant C depending
only on d,sigma,lambda,Lambda,W, uniformly in the entire mask and a0.
The GLOBAL integral in (FMA5.1) is invariant under w->Rw, so the same
constants hold after arbitrarily large or small kinetic dilations.

FMA1 transfers that estimate to bounded continuous sandwiches for this
mask. The tail clipping and equal-time Liouville argument of SBA6 then
prove that any ancient continuous homogeneous sandwich with sharp
kinetic growth R^alpha, 0<alpha<min(gamma,sigma,1), is constant.
Clipping changes only a source bounded by C R^(alpha-sigma); the mask
and its interval remain fixed. After dilation the mask becomes m(Rw),
still obeying (FMA5.1). The equal-time estimate costs R^(-gamma),
which beats R^alpha; phase constancy and the transport equation give
time constancy, including the terminal cap by continuity.

This is the reference Liouville theorem needed for limits of masks with
a bounded square budget on increasingly long logarithmic windows. It
does not assert that the unrestricted mask m=1 satisfies (FMA5.1).

## FMA6. General deterministic even interval endpoints

The same proof applies, without a mask parametrization, to ANY fixed
measurable even l,b with lambda<=l(w)<=b(w)<=Lambda, independent of all
base variables. In FMA2--4 put g=b-l and keep L_l as the additive
baseline. Those sections used only 0<=g<=Lambda-lambda, evenness and
base independence. The scalar integrands remain b(w)q-g(w)q^+,
the exact selector remains (FMA3.3), and the baseline Levy density is
still l(w)nu. Consequently the exact-source classical approximation
holds for the restricted interval l(w)<=k(z,w)<=b(w).

For a radius-uniform reference Holder/Liouville theorem, suppose that
there is one deterministic measurable even a(w) between l and b, and

    int [(a(w)-l(w))^2+(b(w)-a(w))^2]|w|^(-d)dw<=B.    (FMA6.1)

Write every allowed k as a(w)+r(z,w). The deterministic a(w) is a
one-dimensional Hilbert factor (b_H=1,c_H(w)=a(w)), with factor norm
product at most Lambda. Also

    |r(z,w)|^2<=max((a-l)^2,(b-a)^2)
                       <=(a-l)^2+(b-a)^2.

Thus EDH applies with square budget at most B. All three deterministic
increment functions are simply composed with w->Rw under dilation;
the GLOBAL budget (FMA6.1) is invariant. The same viscosity transfer
and equal-time ancient Liouville argument give constants depending
only on d,sigma,lambda,Lambda,B. No homogeneity or radial symmetry of
a,l,b is needed. In particular, weak limits of different baseline and
endpoint triples can be treated directly; no unsupported assertion
that a weak limit keeps a common scalar mask is required.
