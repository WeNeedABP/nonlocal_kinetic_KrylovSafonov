# A native-feature posterior with a paid full-mark signed current

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **NPC35-contact**.
Status: **proved finite-law posterior and current estimates; audit requested**.

The posterior of the ORIGINAL source feature has a smaller uncertainty
than the posterior of an immutable binary tag. A complete reference
segment of duration comparable to the actual Poisson mesh changes that
feature in mean square by O(h alpha). Conditioning at its true observed
receiver therefore leaves only O(h alpha) of feature variance. Relative
derivatives of the constant kinetic kernel turn this variance into full
intrinsic phase-gradient energy. More substantially, the same variance
pays the negative part of the ENTIRE rough-row Brier current, while a
constant row floor retains its nonlocal dissipation. The incoming part
of every large mark is retained with its favorable sign.

This is a current for weights frozen at their original source feature.
When that feature changes along an actual law, its product-rule reaction
must still be included. The note does not replace this posterior by the
immutable-label posterior or identify a new local adjoint equation.

## 1. Actual reference variation, including both occupations

Use the actual IPB35 law, exact
**8de427d5326bea10958946dce12d203798c73ef0**, audited at
**29520e2030ec3b64091fafabbf7681af60e7ffd1**. Its physical generator is

    A_c=Y+L_c,   Y=partial_t+v.grad_x,
    L_c f=c int [f(v+w)-f(v)-symmetric compensation]nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,        0<sigma<2.

Write n,a for the actual physical and residual occupations. The
constant-reference kinetic kernel is

    P_s H(t,x,v)=E H(t+s,x+s v+I_s,v+J_s),
    I_s=int_0^s(s-u)dJ_u,                              (N1)

where J has row c. Use KVO35, exact
**355789096cb05e26b90bc07ee54fcee6a3c48a05**, audited at
**615b4950d8e0332aa8979532d573a08905084d38**. Let 0<=G<=1 be one
ORIGINAL complete feature, with

    D=int [Gamma_c G+2|A_cG|]dn,
    p_p=P(true noncalendar physical termination).      (N2)

Fix tau>0, 2h<tau, and set m_tau=(n+a)|{t<=T-tau}. A finite hidden
mark, such as the held residual-row index, may be retained in m_tau.
The function G depends on the actual phase, not that extra mark. Let
0<=H<=1 be a bounded extension agreeing with G on the live source
region. No source equation for H is assumed beyond that region.

For every h<=s<=2h,

    V_s:=int m_tau(dz) E_z|H(Z_s)-G(z)|^2
                           <=C h(D+p_p).              (N3)

For a_tau this is exactly KVO K14. Here is the physical-occupation
extension, valid for every sigma. At a source sampled inside a physical
piece, the future constant-c motion agrees with the rest of that same
piece until its fresh exponential observation or its true guard exit.
Exponential memorylessness gives a survival weight at least e^(-2) at
every future age <=2h. Stop the original G at the TRUE receiving exit.
Its conditional square identity is bounded by the future integral of
Gamma_c G+2|A_cG|. Summing over physical starting occupation times and
using Fubini counts each such actual nonnegative integrand for a set of
preceding starting times of length at most s. Thus the total is at most
e^2 s D. In the same way, only starting times within s of the unique
physical terminal event can contribute its exit discrepancy, giving
e^2 s p_p. Bounded H costs at most a constant on this discrepancy.
The calendar restriction excludes completion at T from these segments.
This proves N3. The corresponding L1 argument for sigma<1 is SRA35,
`challenge_subcritical_reference_smoothing_and_full_action.md`, exact
**7bb36801d9c3e9dd3dbc42bdb0b8752a20781524**, Section 2; the square
argument here needs no first-increment finite-variation premise.

KVO's legal native exhaustion takes the own-height guard of order
1/alpha below half the two-height separation, and the live velocity
radius of order alpha^(-1/sigma). It gives D+p_p=O(alpha), at the
declared fixed-stage order. The conditional theorem below only needs
N3 with its displayed right side. In particular it also applies to a
pooled law when the SAME G has N2 on each constituent law.

## 2. The same-prior posterior and exact conditional variance

Let mu be any positive submeasure of m_tau, with any retained hidden
source index. Disintegrate it by its actual calendar t. At each such
fiber, write

    k_s(z,y)=p_s(y-Phi_s z),
    Phi_s(x,v)=(x+s v,v),

where y denotes the receiving phase at calendar t+s. Define the THREE
observed moments

    u_s(y)=int k_s(z,y)mu(dz),
    b_s(y)=int G(z)k_s(z,y)mu(dz),
    d_s(y)=int G(z)^2 k_s(z,y)mu(dz),
    pi_s=b_s/u_s,
    v_s=d_s/u_s-pi_s^2.                              (N4)

All integrals below also integrate the source calendar disintegration;
no Lebesgue density of that calendar marginal is required. Fibers of
zero mass contribute zero. The kernel is strictly positive, so u_s>0
on every nonzero fiber. The phase functions are smooth. They are the
conditional mean and variance of the ORIGINAL source value G(z).

The conditional variance decomposition is exact:

    int u_s v_s + int u_s|pi_s-H(receiver)|^2
       =int mu(dz)P_s[|H(receiver)-G(z)|^2].          (N5)

Consequently, with E_s=int u_s v_s,

    E_s<=C h(D+p_p).                                 (N6)

This uncertainty does NOT include the intrinsic Bernoulli ambiguity of
a soft feature. In fact

    int u_s pi_s(1-pi_s)
       =int G(1-G)dmu+E_s.                           (N7)

Replacing E_s by the left side loses precisely the improvement needed
below. No claim that int G(1-G)dmu is O(h alpha) is made.

## 3. Relative scores give a posterior phase energy

The kernel input is already recorded in SKR28 v2,
`../../2026-11-17-evening-continuation/notes/product_stable_kernel_relative_derivatives_and_cell_current.md`,
exact **d6d1362764f835a282ded962c6af64925e17fe31**. The complete source
was read, and the primary theorem was reopened:

H. Hou and X. Zhang, *Heat kernel estimates for nonlocal kinetic
operators*, arXiv:2410.18614v2, Theorem 1.1, equations (1.13)--(1.14)
and Remark 1.3, https://arxiv.org/html/2410.18614v2 .

Its matching lower and derivative-upper profiles give, for every fixed
phase multi-index beta,

    |D^beta p_s|<=C_beta S_s^(-beta) p_s,
    S_s=diag(s^(1+1/sigma)I,s^(1/sigma)I).             (N8)

Only the autonomous constant isotropic reference is used. The primary
source explicitly does not supply an inhomogeneous original-row kernel
theorem. SRA35 also records this exact provenance and applies N8 to
backward smoothing; the receiving posterior is a different object.

If rho_y is the conditional source distribution from N4, then

    D pi_s=E_(rho_y)[(G-pi_s) D log k_s].             (N9)

For example, the term involving D u_s cancels because E(G-pi_s)=0.
N8 and conditional Cauchy--Schwarz imply

    |S_s D pi_s|^2<=C v_s.                           (N10)

Thus, writing r=h^(1/sigma) and h<=s<=2h,

    int u_s [r^(sigma+2)|D_x pi_s|^2
                   +r^(2-sigma)|D_v pi_s|^2]
          <=C E_s/h<=C(D+p_p).                       (N11)

These are RECEIVING derivatives of the posterior on its own observed
carrier u_s. No wider or different carrier has been substituted. The
constant is independent of the source distribution, its small color
masses, and the fixed-stage derivatives of G.

For completeness, differentiating the quotient repeatedly and using
N8 gives, for each nonzero fixed beta,

    |S_s^beta D^beta pi_s|
       <=C_beta E_(rho_y)|G-pi_s|<=C_beta sqrt(v_s).  (N12)

One proof is induction in u_s pi_s=b_s: the top derivative is the
conditional centered derivative of k_s, and every lower quotient term
has a bounded relative derivative of u_s. Under an L1 counterpart to
N3, int u_s E|G-pi_s| is at most twice that L1 discrepancy. This yields
the corresponding all-order intrinsic L1 posterior bounds, while N11
requires only the mean-square premise and is valid for all sigma.

## 4. The exact frozen-feature rough jump current

Retain every original latent source and its bounded even row

    0<=q(z,w)<=Lambda_*,       q(z,w)=q(z,-w).         (N13)

Rows may depend measurably on all retained source information. Set
D_b w=(b w,w), where |b|<=C_0 h. The original velocity jump BEFORE
the observation N1 corresponds to b=s. The case b=0 is a receiving
velocity jump. No interchange of these two directions is made.

For a finite symmetric annulus A, let L_(q,A)^O be the observed
first variation generated by source shifts whose kernel is
k_s(z,y-D_b w). Define J_(q,A) to be the Brier first variation of the
two artificial populations with source weights 1-G and G. Equivalently,

    J_(q,A)=int [pi_s^2 L_(q,A)^O mu
                         -2pi_s L_(q,A)^O(G mu)]dy.  (N14)

The omitted linear mass variation int L^O(G mu) is exactly zero.
Likewise int L^O(G^2 mu)=0, SOURCE BY SOURCE. Adding the latter
zero gives the useful exact form

    J_(q,A)=int mu(dz)int_A q(z,w)nu(dw)int
       [k_s(z,y-D_b w)-k_s(z,y)](G(z)-pi_s(y))^2dy.   (N15)

This is also the first variation of the conditional-feature variance
int[d_s-b_s^2/u_s] when all three source moments move with the SAME
row and frozen value G(z). The extra G(1-G) in N7 has canceled before
any estimate. It is not discarded by a sign argument.

For |w|<=r, N8 and its local logarithmic translation bound imply

    |delta_(D_b w)^2 k_s(z,y)|
                      <=C (|w|/r)^2 k_s(z,y).        (N16)

Indeed every intermediate translation has intrinsic length at most
a structural multiple of |w|/r. Its kernel is therefore comparable to
the unshifted one, and its second derivative obeys N8. Evenness of q
allows N15 to be written with one half this paired increment. Hence

    |J_(q,|w|<=r)|<=C Lambda_* r^(-sigma) E_s.        (N17)

On the entire complementary tail, the receiving part of N15 is
NONNEGATIVE. Its outgoing part is bounded by
Lambda_* nu(|w|>r)E_s. Therefore the full current exists and satisfies

    J_q>=-C Lambda_* E_s/h.                          (N18)

The tail's incoming integral is finite, since (G-pi_s)^2<=1, mu is
finite, the kernel has mass one and the tail rate is finite. The inner
integral is absolutely convergent by N16. Thus no difference of two
infinite positive full-mark terms is used. Every receiving mark in
N15 has been retained.

## 5. A row floor retains its complete posterior dissipation

If q>=c_*>=0, split q=c_*+(q-c_*). For the constant floor, output
translation, the product rule and N14 give the exact identity

    J_(c_*)=c_* int u_s(y)int
          |pi_s(y+D_b w)-pi_s(y)|^2 nu(dw)dy.         (N19)

There is no factor one half: the convention for Gamma is the full
first-increment square integral. The quantity is finite from the
bounded posterior and the first derivative consequence of N8.
The remaining row is still even and nonnegative. Apply N18 to it:

    J_q>=c_* int u_s Gamma_(D_b)^1(pi_s)
                            -C(Lambda_*-c_*)E_s/h.  (N20)

Here Gamma^1 has unit row. Combining N6 and N20 proves the central
native conclusion

    J_q>=c_* int u_s Gamma_(D_b)^1(pi_s)
                            -C(Lambda_*-c_*)(D+p_p). (N21)

Under the legal native law this last loss is O(alpha), at its actual
fine mesh, with no alpha/h term. Constants do not depend on the number
of held row labels, and a source-dependent row is never refitted after
forgetting those labels. In the constant-row calibration q=c_*, the
loss is exactly zero.

For sigma<1 the same conclusion holds for a possibly non-even row
with the literal uncompensated convention: replace N16 by the first
increment bound C min(|w|/r,1)k_s in the inner region. Its nu integral
is finite precisely because sigma<1. The full receiving tail argument
is unchanged. This covers the SBV/SRA residual convention without
introducing an unrecorded compensation drift.

## 6. The true moving feature has a retained reaction

N14--N21 concern weights frozen at their original source value. They
do not by themselves state the evolution equation of the native
weighted occupation G mu. For an actual generator A with jump row q,
the exact product rule is

    A(G phi)=G A phi+phi A G+Gamma_q(G,phi).           (N22)

Thus, after observing a genuinely evolving law, the drift of G and
its jump cross-current must be added. For a fixed observation and its
backprojected posterior B(z)=P_s pi_s(z), the extra first variation of
the conditional-feature variance has the formal test expression

    int [2(G-B)A G+Gamma_q G-2Gamma_q(G,B)]dmu,       (N23)

whenever the corresponding time-dependent weak identity is justified.
The first two terms are bounded by the actual absolute drift and
native energy. The cross term remains its literal original source/mark
pairing; it is NOT deleted or replaced by a favorable covariance.
N23 follows directly by expanding A(G^2)=2G A G+Gamma_q G and
the product rule for the observed first moment. Moving observer ages,
actual stopping records and time variation of the posterior retain
their separate weak terms. No new evolution theorem is asserted here.

Likewise an immutable bit I can be close to G in ordinary occupation
without having an O(h alpha) error. Replacing pi_s by E[I|receiver]
would generally reintroduce an alpha/h loss in N20. The present result
instead supplies an exact same-prior native-feature current and its
own receiving gradient energy. Combining these with a SINGLE actual
carrier evolution or an exactly paid two-mode identity is the next
mathematical obligation; spatial communication remains open.
