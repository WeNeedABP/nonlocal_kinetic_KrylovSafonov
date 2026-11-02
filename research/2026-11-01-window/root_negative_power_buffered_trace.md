# Negative angular powers give a buffered crossing power below one

Date: 2026-11-02. Author: `/root`, with the weighted-curvature audit
point supplied by `/root/carrier_packing`. Status: complete candidate;
independent exact-source audits requested. This remains a proper-class
trace result, not a resolution of the unrestricted Holder problem.

## NPT1. Statement and source assumptions

Fix 0<sigma<2 and one constant stable amplitude a_0>0. On a sufficiently
small fixed relative perturbation class of AAP1, there exists a structural
q<0, as close to zero as needed, such that on every buffered deterministic
strip and compact set of spatial difference levels,

    sup_delta E integral eta_delta(X-X'-z)|V-V'|^(1+q)dt<=C. (NPT1)

Here -1<q<0, so 0<1+q<1. The two paths are independent actual kinetic
paths with bounded initial phase. Arbitrary predictable even dependence
of the perturbation is retained. The same conclusion holds when the
near-constant condition is imposed only on small full marks, with a
globally stable upper row elsewhere. The chosen q is also required to
satisfy -q/(1+sigma)<beta, where beta is the buffered spatial PTC exponent.

The proof keeps a NONPOSITIVE potential. Its terminal upper bound is
therefore free, while the ordinary buffered initial negative moment is
paid by PTC. This is not a uniform estimate from the joint origin.

## NPT2. The angular inequality extends through q=0

Use the notation and the fixed translated Gaussian profiles of AAP:

    k=1+sigma, E_q(u)=P(|.|^q)(u+1),
    O_q(u)=P(sgn(.)|.|^q)(u+1),
    T_qF=(u/k)(qF-uF'), b=k a_0 kappa C_sigma.

For negative q>-1 these convolutions are finite and smooth. On compact
u sets, (E_q-1)/q converges in C2 to P log|.|(u+1) from BOTH sides.
The same integrable logarithmic majorant used in AAP5 works if q stays
in [-eta,eta], eta<1, with an additional |y|^(-eta) factor near zero.

For q<0 the ordinary cosine-transform formula is

    E_q(u)=c_-(q) integral_0^infinity
             exp(-xi^2/2)cos(xi(u+1))xi^(-1-q)dxi,
    c_-(q)>0, c_-(q)/(-q)->1.

It follows either from the Gaussian-Laplace representation of |y|^q
and its Fourier transform, or from the convergent cosine integral for
exponent -q in (0,1). Hence

    L_sigma E_q(u)/q
      =[-c_-(q)/q] integral_0^infinity
          exp(-xi^2/2)cos(xi(u+1))xi^(sigma-q-1)dxi.

All integrals after Gaussian smoothing are absolute at zero and infinity.
Choose eta<min(1,sigma,2-sigma). The split at 1/|u+1| and one or two
integrations by parts used in AAP5 give the same signed tail bound
C(1+|u|)^(q-sigma). At sigma-q=1 the derivative prefactor cancels the
apparent denominator; equivalently use the two adjacent elementary
bounds. Gaussian Taylor expansion retains its factor q and gives

    T_q E_q(u)/q=(1/k)|u|^q+O(|u|^(q-1))

at both infinities, uniformly for -eta<=q<0. The Dawson/beta inequality
at q=0 and compact continuity therefore imply, after reducing eta,

    [a_0 L_sigma E_q+b T_q E_q]/q
                        >=c(1+|u|)^q, -eta<=q<0.    (NPT2)

The division by the NEGATIVE q is essential; the un-divided even
generator has the opposite sign from its positive-q counterpart.

## NPT3. A weighted absolute-curvature estimate pays row perturbations

For -eta<=q<0, with a smaller fixed eta<1,

    integral |delta_w^2 E_q(u)|j_sigma(w)dw
                    <=C |q|(1+|u|)^(q-sigma),
    integral |delta_w^2 O_q(u)|j_sigma(w)dw
                    <=C (1+|u|)^(q-sigma).           (NPT3)

Here the first factor |q| is uniform as q tends to zero. Bounded u is
paid directly by the Gaussian Fourier formulas and absolute Fubini;
the even transform coefficient is O(|q|), and the odd sine-transform
coefficient stays bounded.

For |u| large split at |w|=|u|/2. The inner integral uses
|E_q''|<=C |q| |u|^(q-2) and |O_q''|<=C |u|^(q-2) on that neighborhood.
These follow by Gaussian Taylor expansion, with its exponentially small
near-origin complement retained. Its contribution has the same bound.

In the outer integral scale w=|u|z, retaining the Gaussian variable
as Z/|u|. For the even expression divide by q and |u|^q BEFORE bounding.
Use

    |(a^q-1)/q| <= |log a| max(1,a^(-eta)), a>0.

The possible singularity at z=1 or z=-1 is bounded by a translate of
|z-1|^(-eta)|log|z-1||, which is integrable because eta<1. The weight
|z|^(-1-sigma) is bounded on the outer region near these points and
pays the logarithmic tail at infinity. The baseline ratio
|u+1+Z|/|u| has a uniformly bounded logarithmic negative moment for
large |u|: on |Z+1|<=|u|/2 it stays away from zero, and the complement
is controlled by its Gaussian density and the same integrable power.
Averaging these bounds gives C |q| |u|^(q-sigma). For the odd expression
the identical split uses the integrable power |z-1|^(-eta) without a
factor |q|. This proves NPT3. Averaging unregularized absolute stable
curvatures over translated singular centers would NOT justify this
step when q-sigma<=-1; the direct smoothed-profile argument is needed.

NPT2--3 absorb a sufficiently small fixed row perturbation after division
by q, uniformly for all q in a sufficiently small negative interval.
Also |L_K O_q+b T_q O_q|<=C(1+|u|)^q by the same tail expansion and
compact bounds. Choose M_*>0 sufficiently large, independent of q,
and define

    F_q=(M_*/q)E_q+O_q.

Then L_K F_q+b T_q F_q>=c'(1+|u|)^q. Since |O_q|<=E_q and
M_*/|q|>1, F_q is NONPOSITIVE everywhere.

## NPT4. Lift and regularize in the correct order

For D!=0 put r=(b|D|)^(1/k), u=sgn(D)Y/r, and U_q=r^q F_q(u).
As in ACB, rescaling and reflection preserve the row class. Away from
D=0,

    (Y partial_D+L_K)U_q
               >=c' r^(-sigma)(r+|Y|)^q>=0.         (NPT4)

Its interface jump is still 2sgn(Y)|Y|^q, and its positive transport
measure is 2delta_0(D)|Y|^(1+q). This is locally integrable in Y since
q>-1. Moreover

    U_q<=0,  |U_q(D,Y)|<=C_q |D|^(q/k),
    |partial_Y U_q(D,Y)|<=C_q r^(q-1).

The last estimate is integrable in D near zero when q>1-k=-sigma.
The jump generator is locally integrable in D when q>-1, since its
worst exponent is (q-sigma)/k>-1. The regular transport remainder is
locally integrable as well, by the large-u expansion and the same
homogeneous estimates. Thus the interface and regular inequalities
are legitimate distributions on the kinetic plane.

Convolve the WHOLE potential first in D by eta_delta. The result is
bounded, nonpositive, and C1 in Y. Its D derivative is globally Lipschitz
in Y for each fixed delta: differentiate the D convolution and use the
integrable bound r^(q-1). Its constant may depend on q,delta.
Now convolve in Y by a centered compact smooth rho_epsilon. Holding
the current admissible row fixed under both test averages gives the
same universal-row passage as AAP. The sole transport commutator has
absolute value at most C_(q,delta)epsilon^2. The fully smooth test obeys

    (Y partial_D+L_K)U_(q,delta,epsilon)
       >=2eta_delta(D)(|.|^(1+q)*rho_epsilon)(Y)
                      -C_(q,delta)epsilon^2-error_tail. (NPT5)

This argument does not translate the coefficient or assume any
continuity of the actual row. The positive regular term can also be
retained through these nonnegative convolutions.

## NPT5. Buffered initial and tail payments

Choose ONE negative q small enough that -q/k<beta. Buffered spatial
PTC then gives, uniformly in bounded shifts c,

    E |D_t-c|^(q/k)<=C,  s<=t<=T.                   (NPT6)

Layer cake proves this directly from P(|D_t-c|<rho)<=C rho^beta;
outside the unit tube the negative power is at most one. Hence the
expected negative initial potential after either mollifier is bounded
uniformly in delta,epsilon. The terminal potential is always <=0.

For a small-mark-only row, extend outside its cutoff to the constant
reference row. The difference is a finite signed jump measure. The
bound |U_q(D,Y)|<=C_q |D|^(q/k), independent of Y, gives

    |delta_w^2 U_q(D,Y)|<=4C_q |D|^(q/k)

for EVERY w. Its averaged cutoff error is therefore bounded by NPT6
times the finite total variation of that row difference. This also
handles finite-activity projected errors whose projected marks can
be arbitrarily small; no false scalar small-mark cutoff is used.

Apply stopped Ito to the smooth nonpositive test. Its upper terminal
expectation is zero, the lower initial expectation is paid by NPT6,
and the averaged tail error is paid on the whole deterministic strip.
Remove localization by Fatou for the nonnegative source integral; no
first velocity moment or positive endpoint moment is needed. Let
epsilon->0 FIRST at fixed q,delta. This proves NPT1. The outgoing
segment argument also gives a finite expected meeting sum with weight
|Y|^q, which is now singular as the meeting speed decreases to zero.

Retaining NPT4 and using Fatou gives the additional JOINT potential

    E integral_s^T (|Y|+|D|^(1/k))^(q-sigma)dt<=C.    (NPT7)

It does NOT give a pure spatial potential of exponent (sigma-q)/k:
the factor (r+|Y|)^q decreases with |Y| when q<0. This distinction is
essential. A fixed negative q can also replace the logarithmic stopped
barrier in LPC to obtain a positive power near-origin hitting bound,
provided its stopping/endpoint regularization is checked separately.
That corollary is not needed for NPT1 or NPT7.

All conclusions keep the small-contrast and buffered-source premises.
Neither a faster crossing-weight estimate nor NPT7 identifies the Borel
graph representative on actual meeting times or proves the original
unrestricted Holder estimate.
