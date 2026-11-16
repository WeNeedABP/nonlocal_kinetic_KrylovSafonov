# Exponential anchor weights retain a terminal debit after conjugation

Date: 2026-11-16 UTC. Author: `/root`.
Identifier: **EAW26**, version 1.
Status: exact auxiliary weight calculation; independent review requested.
The native terminal-prior gate is not closed.

## 1. A legal convex anchor profile

Keep the one-dimensional OAH ensemble, its true terminal anchor `T`,
positive shear density `pi(e)=e² chi(e)1_(e>0)`, and its original
ground-weighted paths. Fix `beta>0` and the same final anchor ceiling
`B`. Choose chi with tail exponent `p>4+sigma`, a permitted strengthening
of OAH's fixed profile; this also makes the extra-shear flux integrable.
Replace `B-T` by

    omega(T)=(exp(-beta T)-exp(-beta B))1_(T<B).       (EAW1)

Sources still precede their anchors, and each path exits at its actual
`r=T`. On the old compact late-anchor interval, omega has a strictly
positive lower bound. Thus the old coarse source floor persists with
new fixed constants. The weight is bounded, so the already paid
time-integrated terminal velocity smoothing and the full positive
shear tail remain legitimate. No anchor at a nonzero offset is used.

At a physical time r and offset `xi=(T-r)e>0`, the pulled-back density
is `chi(e)W_r^e psi_(r,xi)(e)`, where

    psi_(r,xi)(e)
       =e [exp(-beta(r+xi/e))-exp(-beta B)]_+, e>0.  (EAW2)

It is zero for `e<=xi/(B-r)`, with zero extension to negative e.
For positive e, `e exp(-b/e)` has second derivative
`b² exp(-b/e)/e³>=0`. Subtracting a linear function and taking the
positive part therefore gives a convex nonnegative hinge-like profile.
At its joining point the right derivative is positive, so the
distributional second derivative has a nonnegative joining atom too.

An alternative exact verification directly expresses the entire anchor
weight as a positive mixture of OAH weights:

    omega(T)=beta exp(-beta B)(B-T)_+
             +int_(-infinity)^B beta² exp(-beta a)(a-T)_+ da.
                                                            (EAW3)

For any fixed T the integral is only over `T<a<B`. Differentiating
twice and matching the value and left derivative at B verifies this
identity. In the actual ensemble T is after its source, so only the
bounded physical anchor strip contributes.

Each term in EAW3 is OAH with a different true upper ceiling a.
The OAH hinge inequality has a constant independent of that ceiling
and of the hinge location. Positive superposition consequently retains
the same same-weight actual collision lower bound for clipped live
entropy. Equivalently one can superpose the positive hinges in EAW2.
All finite-rate integrals are finite by the original ground-convolution
bound and bounded physical horizon. This is a legal change of weight,
not a change of the physical law or an omission of a boundary.

## 2. Exact exit flux and upper-ceiling term

At fixed r, write `L=B-r` and let `N_i^r` be the original path/source
measure for colour i. The live measures are

    G_i = int N_i^r(d path) int pi(e)W(e)
              int_0^L omega(r+a) delta_(x-ae,v+e) da de.

Let `G_i^(1)` denote the same integral with an extra factor e, and set

    A_i = int N_i^r(d path) int pi(e)W(e)
              int_0^L delta_(x-ae,v+e) da de,

    l_i = omega(r) int N_i^r(d path) int pi(e)W(e)
                                      delta_(x,v+e) de.

Integration by parts in a, retaining `omega(B)=0`, gives

    partial_y G_i^(1)=-l_i+beta G_i+beta exp(-beta B)A_i. (EAW4)

This identity holds distributionally. It can first be checked with
bounded shears and then exhausted. The flux's spatial derivative has
finite total variation because every term on the right has finite
mass. The chosen stronger tail makes the flux itself globally
integrable: `e pi(e)` is dominated by a fixed stable density, so the
same Student-convolution bound applies with this extra moment.
There is no running exponential factor: omega depends on the fixed
anchor T, not on elapsed time along that cohort.

Use LBE's clipped perspective entropy Phi_eta and its scores gamma_i,
and put `R_eta=int Phi_eta(G_0,G_1)`. The exact entropy ledger becomes

    R_eta' = BirthScore_eta + Collision_eta - beta R_eta
               + Flux_eta - beta exp(-beta B)AScore_eta,

    Flux_eta=sum_i int gamma_i(p) partial_y G_i^(1),
    AScore_eta=sum_i int A_i gamma_i(p)>=0.             (EAW5)

The flux still uses the e-weighted colour distribution. It vanishes
under a common constant shear, but no such identification is made
for the actual nondegenerate auxiliary shear. The collision estimate
from section 1 does not pay this flux or AScore.

## 3. Why the small terminal coefficient is insufficient

Even if the shear flux were removed, the coefficient `exp(-beta B)`
in EAW5 cannot simply be declared a negligible error before applying
the integrating factor. This is already visible in a single cohort's
exact scalar mass calculation.

For one unit cohort born at s, define

    a(r)=int_r^B omega(T)dT
        =exp(-beta r)/beta
           -exp(-beta B)[1/beta+B-r], s<=r<=B.

It satisfies

    a'(r)=-omega(r),
    omega(r)=beta a(r)+beta exp(-beta B)(B-r),

and hence the exact identity

    exp(beta s)a(s)
       =int_s^B exp(beta r) beta exp(-beta B)(B-r)dr. (EAW6)

The upper-ceiling remainder after conjugation pays the ENTIRE initial
cohort mass. This identity holds for every beta and every s<B. It
also describes a constant colour posterior because Phi_eta is
homogeneous. Introducing a further collision loss in the integrating
factor does not restore a small uniform terminal coefficient.

This scalar check is not a native counterexample: a balanced constant
posterior need not satisfy the native fine-fidelity hypothesis. It
does rigorously refute the proposed algebraic shortcut of keeping the
factor `exp(-beta B)` small while ignoring its subsequent amplification
by the necessary integrating factor. Any use of exponential anchors
must control the actual entropy-weighted AScore, not its coefficient
alone. The remaining information issue is the same genuine upper
anchor term already exposed by the linear hinge and EOF calculations.

## Sources and next obligation

OAH v1: `native_one_sided_anchor_hinge_and_actual_logarithmic_current.md`,
blob **eb2dc051f52601f84d0b8ad0976a5fc6f3d34f87**; LBE v1:
`native_live_bayes_entropy_collision_bound_and_terminal_prior_defect.md`,
blob **be9aeab9a924aa015c31f7709c6ef603f539b709**; EOF v1:
`fourier_exponential_offset_entropy_flux_and_shear_prior_gate.md`,
blob **a9bcac2906cf4ad89a264219455fe46eadf9b477**. EAW changes the
fixed anchor weight; EOF changes a running spatial-offset weight.
Their derivatives and boundary terms are consequently different.

The fixed-anchor calculation and its integrating-factor correction
were discussed with `/root/native_current` before this write-up. The
next substantive obligation remains a quantitative native bound for
the surviving information term or an independent communication proof.
Another choice of scalar anchor weight, by itself, has not supplied it.
