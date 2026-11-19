# Uniform source error for compatible mollification of a nonnegative envelope

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **SCM32**, version 1.
Status: written auxiliary all-order source approximation lemma;
independent audit requested. No common original-contact occupation or
unrestricted Holder conclusion is asserted.

The key new estimate is a UNIFORM positive Jensen defect for the
nonlocal extremal operator. The older SNR source already proves
local Lp convergence of positive mollification residuals. We use
one-sided curvature, nonnegativity, and the compatible envelope's
square-root Lipschitz bound to obtain an explicit stronger bound
without integrating a nonintegrable linear far-tail majorant.

## 1. Exact envelope geometry and averaging

Fix a finite time interval, a focus T_*, delta,b>0, and write

    Q_t(x,v;y,c)=|x-y-(t-T_*)(v-c)|^2/(2delta)+b|v-c|^2,
    A_Q(t)=b+(t-T_*)^2/(2delta)>0.

Let U>=0 be an infimum of nonnegative fields plus this compatible
quadratic cost, as in UGL32; a single field or a union is allowed.
For a=(a_x,a_v) define the compatible translation

    tau_a(t,x,v)=(t,x+a_x+(t-T_*)a_v,v+a_v),
    |a|_Q=[|a_x|^2/(2delta)+b|a_v|^2]^(1/2).                    (SCM1)

The elementary infimum comparison gives, globally in phase,

    |sqrt(U(tau_a z))-sqrt(U(z))|<=|a|_Q,
    delta_w^2 U(z)<=2 A_Q(t)|w|^2.                              (SCM2)

The first follows by testing an almost-minimizing original contact
and applying the triangle inequality for the quadratic norm, then
interchanging the two centers. It remains true when no unique
contact is selected. The second uses the SAME contact for the two
opposite velocity receivers. Both retain all receiving marks.

Let rho_eta be a nonnegative smooth probability density in a,
supported on |a|_Q<=eta, with eta>0. It may be chosen centered and
even, although the estimates below do not require that symmetry.
Set

    V_eta(z)=int U(tau_a z)rho_eta(a)da.                         (SCM3)

Both T=partial_t+v.grad_x and every physical paired velocity
difference commute with this averaging:

    T(U composed with tau_a)=(TU) composed with tau_a,
    delta_w^2(U composed with tau_a)
                       =(delta_w^2U) composed with tau_a.       (SCM4)

The velocity in the translated material derivative is v+a_v.
This is why the time-dependent spatial shift in (SCM1) is retained.

The source region must contain all translated centers in (SCM3)
and their original source contacts. The original full velocity
tails remain in every operator. No equation at a discarded far
receiver is imposed.

## 2. Three simultaneous bounds for the absolute-curvature Jensen gap

At fixed z,w write

    a_a=delta_w^2U(tau_a z),
    g_eta(z,w)=int |a_a|rho_eta da
                         -|delta_w^2 V_eta(z)|>=0.             (SCM5)

There is a numerical C such that

    g_eta(z,w)
       <=min{4 A_Q|w|^2, 4V_eta,
              C eta[sqrt(V_eta)+eta+sqrt(A_Q)|w|]}.             (SCM6)

Here and below A_Q is evaluated at the SAME physical time.

For the first bound, a_a<=2A_Q|w|^2 and the identity
E|a_a|-|Ea_a|=2[E(a_a)_+-(Ea_a)_+] give the result. For the second,
nonnegativity of the ORIGINAL two receivers gives
(a_a)_-<=2U(tau_a z); use the corresponding identity with negative
parts. This proves g_eta<=4V_eta without a far-tail growth constant.

For the last bound, put u=U(z). The square-root bound in (SCM2)
gives

    |U(tau_a z')-U(z')|<=2eta sqrt(U(z'))+eta^2

for z'=z,z+(0,w),z-(0,w). Also
sqrt(U(z+(0,w))) and sqrt(U(z-(0,w))) are at most
sqrt(u)+sqrt(A_Q)|w|. Consequently

    |a_a-a_0|<=8eta sqrt(u)+4eta sqrt(A_Q)|w|+4eta^2.

Jensen's inequality and the triangle inequality bound (SCM5) by
2E|a_a-a_0|. Finally, V_eta>=(sqrt(u)-eta)_+^2 gives
sqrt(u)<=sqrt(V_eta)+eta. This proves (SCM6).

Every bound in (SCM6) is needed. Using only its last term would
incorrectly integrate eta|w| on the full tail when sigma<=1.

## 3. An explicit all-order integrated estimate

Let nu(dw)=|w|^(-d-sigma)dw, with ANY fixed 0<sigma<2. Define

    beta=min{sigma,1-sigma/2}>0,
    theta=(2-sigma-beta)/2 in (0,1).                            (SCM7)

Then

    G_eta(z):=int g_eta(z,w)nu(dw)
       <=C_(d,sigma) A_Q(t)^(sigma/2)
                      eta^beta (V_eta(z)+eta^2)^theta.         (SCM8)

### Full radial proof

If V_eta=0, (SCM6) makes g_eta zero. Suppose V=V_eta>0 and first
eta<=sqrt(V). Change the radial variable to
|w|=sqrt(V/A_Q)s and put q=eta/sqrt(V)<=1. Up to numerical
constants, (SCM6) gives

    G_eta<=C A_Q^(sigma/2)V^(1-sigma/2)
       int_0^infinity min{s^2,1,q(1+s)}s^(-1-sigma)ds.          (SCM9)

The discarded q^2 term is at most q. On 0<s<1 split at sqrt(q).
The two integrals are bounded by C_sigma q^(1-sigma/2).
On s>=1 use min{1,2qs}. This contributes at most

    C_sigma q^sigma,                         0<sigma<1,
    C q[1+log(1/q)],                         sigma=1,
    C_sigma q,                              1<sigma<2.

All are at most C_sigma q^beta with beta in (SCM7); at sigma=1,
q log(1/q)<=C sqrt(q). Substitution proves (SCM8) in this case.
If eta>sqrt(V), the first two bounds in (SCM6) alone give
G_eta<=C A_Q^(sigma/2)V^(1-sigma/2)
<=C A_Q^(sigma/2)eta^(2-sigma).
Since beta+2theta=2-sigma, this is bounded by the right side of
(SCM8). The entire stable tail has been included in both cases.

For reference, theta=1-sigma for sigma<=2/3 and
theta=(2-sigma)/4 for sigma>=2/3. Thus the height factor is always
sublinear. Constants are permitted to depend on the fixed sigma;
no uniform sigma-to-two approximation is claimed.

## 4. Uniform source inequality after smoothing

Fix m>r>0 and define the translation-invariant extremal

    P^- U=(1/2)int[m delta_w^2U-r|delta_w^2U|]nu(dw).            (SCM10)

The UGL interval uses m=(Lambda+lambda)/2 and r=Lambda/2.
Assume at the fixed classical envelope stage that

    TU+P^-U+Res<=A, Res>=0,                                   (SCM11)

almost everywhere in the valid source region, with A>=0. Res may
contain the full original-contact curvature and a nonnegative
multiple of A_U=int|delta_w^2U|nu. These are literal residues of
the original source proof; they are not invented after smoothing.

The exact source regularity hypotheses are those needed for this
convolution: U is locally Lipschitz in time at the fixed classical
stage, phase semiconcave as above, and has sub-sigma receiving growth
locally uniformly in the source strip. In particular TU and P^-U
are locally L1. The latter assertion follows from the Hessian-
measure second-difference estimate, as in SNR4: phase semiconcavity
gives a locally finite Hessian measure, and
||delta_w^2 U||_(L1(K))<=C_K |w|^2 for small marks. Full subcritical
tails justify Fubini at large marks. Singular cusp points with an
infinite negative pointwise operator do not invalidate this local
L1 statement and need not be evaluated by the averaged equation.

Average (SCM11), use (SCM4), and retain the Jensen defect exactly:

    TV_eta+P^-V_eta+overline(Res)
        <=A+(r/2)G_eta
        <=A+C r A_Q^(sigma/2)eta^beta(V_eta+eta^2)^theta.        (SCM12)

Here overline(Res)(z)=int Res(tau_a z)rho_eta(a)da, on the SAME
translated original contacts. In particular it is NOT the
unaveraged original work at the center z.

The inequality is first distributional and almost everywhere. At
almost every physical time, convolution makes its phase terms
continuous, including the averaged locally integrable residue.
The inequality consequently holds at EVERY phase point of the
buffered source region at those times. Exceptional physical times
have zero dt occupation on every actual kinetic law. Thus (SCM12)
is a source inequality usable on a new actual law; it is not an
Lp error that still requires an unproved occupation bound.

If U(z_0)=0 at a genuine initial anchor, (SCM2) gives the exact
birth bound

                         V_eta(z_0)<=eta^2.                    (SCM13)

## 5. A smooth selector and its OWN source budget

Choose sigma<kappa<2 and epsilon>0. The smooth-in-phase row

    q_(eta,epsilon)(z,w)=m-r delta_w^2V_eta(z)
       /sqrt[(delta_w^2V_eta(z))^2
                         +epsilon^2 min(|w|^kappa,1)^2]        (SCM14)

is common and increment even, with m-r<=q<=m+r. Its deviation
from the exact extremal contributes at most

    C epsilon=(r epsilon/2)int min(|w|^kappa,1)nu(dw)<infinity.

Therefore the SAME pointwise source certificate becomes

    TV_eta+L_q V_eta+overline(Res)
       <=A+C epsilon+C_eta(V_eta+eta^2)^theta,
    C_eta=C_(d,sigma)r sup_t A_Q(t)^(sigma/2)eta^beta.            (SCM15)

This statement is algebraic and does not assert arbitrary Borel
feedback-law uniqueness. At the fixed classical stage its row is
continuous in phase for every nonzero mark and has the usual
bounded even stable interval. An actual finite-annulus construction
and its legitimate full-law limit may be used as in UGL. The
original valid-region stop, original receiving tails, source
contact buffer and subcritical true-exit uniform integrability
must be checked in that application. The source is evaluated on
that newly constructed law, not on an old extremal law.

For any such actual stopped law for which the source passage is
legitimate, let y(t)=E V_eta(t wedge tau,Z_(t wedge tau)).
By concavity and nonnegativity,

    y(t)+E int_0^(t wedge tau)overline(Res)ds
       <=y(0)+(A+C epsilon)t
                     +C_eta int_0^t[y(s)+eta^2]^theta ds.       (SCM16)

A completely explicit finite bound for t<=T is

    y(t)+eta^2 <=B_T,
    B_T=[(y(0)+eta^2+(A+C epsilon)T)^(1-theta)
                            +(1-theta)C_eta T]^(1/(1-theta)). (SCM17)

This follows by replacing the increasing affine term in (SCM16)
by its value at T and applying the elementary scalar integral
comparison; the zero initial case follows by a positive limiting
regularization. The total averaged residue is then at most
y(0)+(A+C epsilon)T+C_eta T B_T^theta. Thus the smoothing source
requires no height cutoff. Dependence on the fixed metric and
smoothing parameters is explicit and has not disappeared.

## 6. Relation to the older approximation and remaining obligations

SNR, `../../legacy-root/notes/2026-10-26b/semiconcave_nonlocal_positive_residual_20261026b.md`,
blob `594a4db14327feba93ed9ff74de82388c22f8c84`, was read completely.
Its a.e. interpretation and local L1 Hessian-measure passage are
valid inputs. Its recorded positive-residual conclusion is only
finite Lp convergence, followed by an unresolved occupation gate.
The displayed gap estimate (SCM6) is additional information: on
bounded-height compact sets, (SCM8) makes the positive commutator
uniformly small. This note does not obtain that stronger conclusion
by quoting SNR or its old audit.

Even a fixed bounded globally Lipschitz semiconcave field admits
the simpler estimate

    E|a_a|-|Ea_a|<=min{C|w|^2,C Lip(U)eta}

on bounded marks, yielding O(eta^(1-sigma/2)); bounded or controlled
tails then finish the uniform source approximation. (SCM6)--(SCM8)
strengthen this by giving a global sublinear height majorant for
the unbounded nonnegative compatible envelopes used here.

The new law pays AVERAGED original contacts. It has not yet given
a common original-contact spatial component, a quantitative
immutable-color retention comparison, or a native Brier signed
history estimate. A smoothing parameter chosen after classical
derivatives is not automatically compatible with a communication
or fine-face constant. The estimate itself uses only the declared
metric and height, so those remaining dependencies can now be
tested without an unknown original Hessian bound.

A concrete next step is the expected critical square-Dini norm of
(SCM14), using its genuine smooth curvature and the OWN-law height
bound (SCM16), followed by the exact EAD occupation theorem within
its stated scope. The native contact/receiving comparison remains
a separate, essential obligation.

Other exact inputs: UGL32 at
`5c721217102b734b832735f360707121a55f0c78`; SXF32 at
`52c3503d3eecd72e8671396618aa92694e887f23` for the different
sigma<1 spatial-freezing route. Neither is asserted to have
already proved (SCM8) or this all-order smoothing source.

Fixed deadline: 2026-11-19 13:15:45 UTC.
