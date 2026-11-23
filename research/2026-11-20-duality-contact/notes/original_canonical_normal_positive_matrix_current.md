# NMC35 — A positive matrix current for the canonical normal contact carrier

20 November 2026. Author: `/root/original_law`.
**Written auxiliary theorem; independent review requested.** The exact
unrestricted target remains open.

The canonical normal gradient map need not obey an ordinary kinetic
continuity equation. It does, however, admit a different precise current:
an extra nonnegative matrix term and an explicitly paid normal-cutoff
drift. A convex quadratic test pays the product of the positive dual source
defect with the possibly concentrating normal Hessian. The matrix can be
singular with respect to the contact occupation, so it is not automatically
a diffusion coefficient on that occupation or an ellipticity estimate.

Complete inputs read: DKN35,
`envelope_dual_kinetic_identity_and_normal_receiver_budget.md`;
SRD35, `envelope_signed_raw_height_duality_log_tail_price.md`,
`bb6255911310755104b0321499c154c5bac368fb`; ECR35 v2;
and CST35 `aeca6d86bb315b2e8dc63bea0318bbaf18c72374`.
The derivation below is a general convex-potential argument and does not
differentiate the original rough physical row.

## 1. General local convex-potential hypotheses

Write n=2d, z=(x,v), Bz=(v,0), and use normal coordinates p=(p_x,p_v).
The two kinetic fields are

    Y=partial_t+Bz dot grad_z,
    D=partial_t-(B^T p) dot grad_p
                         =partial_t-p_x dot grad_(p_v).   (C1)

Both have zero phase divergence. Let Phi(t,p) be locally Lipschitz on a
slightly enlarged interior normal/time patch, convex in p at every time,
and assume there are fixed finite constants M0,M1,C such that

    |Phi|<=M0,       |grad_p Phi|<=M1 a.e.,
    S:=D Phi<=C a.e.                                      (C2)

At a fixed classical native stage these properties hold for the DKN or
SRD dual potential on each declared normal compact. For a sequence of
stages they need to hold uniformly on that compact. SRD's constants depend
on its fixed c and the complete contact scale; this note does not make them
uniform as c tends to zero.

Set

    R=C-S>=0.                                             (C3)

Its local L1 norm is controlled by the constants in C2 and the patch
geometry. Indeed the bounded dual drift gives partial_t Phi<=C+C_B M1;
at almost every fixed p, subtracting this linear function of t makes Phi
nonincreasing. Its total variation is bounded by 2M0 plus the linear
allowance. Integrate in p and add the bounded drift term. This is the
one-sided time-variation mechanism used in DKN, now retained as a positive
source measure after mollification.

Fix a nonnegative smooth compact normal density transported by D:

    rho(t,p)=rho_0(exp(t B^T)p),        D rho=0.              (C4)

Its support stays strictly inside the declared patch on the time interval
under discussion. The normal flow has determinant one. We do not assume
rho is constant or drop its gradient.

## 2. Exact identity when the potential is smooth

For a smooth convex Phi let

    Z=grad_p Phi,          H=D_p^2 Phi>=0.

The exact differentiated transport identity is

    D Z=B Z+grad_p S=B Z-grad_p R.                         (C5)

For example D partial_(p_i)Phi=partial_(p_i)(D Phi)
+sum_j B_(ij)partial_(p_j)Phi, which fixes the sign and transpose.

Let varphi(t,z) be a smooth physical test compactly supported in interior
time. All physical derivatives may be restricted to the bounded range of
Z. The chain rule, D rho=0, and integration by parts in normal coordinates
give

    integral rho Y varphi(t,Z) dt dp
     +integral rho R H : D_z^2 varphi(t,Z) dt dp
     +integral R grad_p rho dot grad_z varphi(t,Z) dt dp=0. (C6)

To verify it directly, integrate D[rho varphi(t,Z)]. Its nontrivial chain
term is rho grad_z varphi dot grad_p S. Integration by parts makes this
-S[rho H:D_z^2 varphi+grad_p rho dot grad_z varphi]. Substitute S=C-R.
The C terms cancel EXACTLY, since their sum is the integral of
C div_p[rho grad_z varphi(t,Z)]. No negative matrix term is left over.

Thus the matrix in C6 is positive. Its associated first-order correction
is R grad_p rho, with the same original normal scalar R. The sign of this
correction has not been discarded. For a Gaussian normal density it is a
confining drift; positive matrix structure alone does not imply spreading.

## 3. A quadratic test pays the Hessian-weighted positive defect

Let chi>=0 be a smooth compact time cutoff. Choose a physical test equal
to chi(t)|z|^2/2 on the entire bounded range |Z|<=M1; a larger phase cutoff
makes it an ordinary compact test without changing any displayed value.
C6 becomes

    integral chi rho R tr(H)
       =-integral chi' rho |Z|^2/2
        -integral chi rho Z dot BZ
        -integral chi R grad_p rho dot Z.                 (C7)

Every term on the right is already paid:

    integral chi rho R tr(H)
      <= (M1^2/2)||chi'||_L1 integral rho_0
        +||B|| M1^2 ||chi||_L1 integral rho_0
        +M1 ||chi grad_p rho||_infinity
                              integral_(enlarged patch) R. (C8)

This is a bound for the POSITIVE product R H, not a claim that two weakly
convergent factors may simply be multiplied. It is uniform under the
convex regularization described next. The last term is a real normal-
boundary price and cannot be dropped in a communication argument.

## 4. A regularization that preserves the sign and kinetic identity

Use transport coordinates

    pi=exp(t B^T)p,
    Phi_tilde(t,pi)=Phi(t,exp(-t B^T)pi).                  (C9)

Then partial_t Phi_tilde=S(t,exp(-t B^T)pi)<=C. Each normal slice is
convex, since the change in normal variables is linear. Convolve
Phi_tilde with a nonnegative smooth compact space-time kernel of radius
delta, using only the enlarged interior patch. Call the result
Phi_tilde_delta, and transform back:

    Phi_delta(t,p)=Phi_tilde_delta(t,exp(t B^T)p).

It is smooth and convex in p, and EXACTLY

    D Phi_delta<=C,       R_delta:=C-D Phi_delta>=0.        (C10)

There is no uncontrolled transport commutator. The local potential and
normal gradient bounds remain structural (with a fixed geometric change
of constant). Also integral R_delta is uniformly bounded on the smaller
patch by the local L1 budget from section 1, or directly by convolution
in C9. Put Z_delta=grad_p Phi_delta and H_delta=D_p^2 Phi_delta.
C6--8 apply to this regularized potential with these uniform constants.

Ordinary local derivative convergence of a Lipschitz function under this
convolution, followed by the smooth linear coordinate change, gives

    Z_delta -> grad_p Phi     a.e. and in local L1(dt dp).  (C11)

The uniform range bound also gives every finite Lq convergence on smaller
patches. No normal Hessian convergence as an L1 function is asserted.

## 5. Limit current, with the actual canonical occupation retained

On a fixed smaller physical-time interval define measures by pushforward:

    nu_delta=(t,Z_delta(t,p))_#[rho(t,p)dt dp],
    M_delta=(t,Z_delta(t,p))_#[rho R_delta H_delta dt dp],
    b_delta=(t,Z_delta(t,p))_#[R_delta grad_p rho dt dp].    (C12)

The matrix pushforward is interpreted componentwise. It is nonnegative
as a quadratic form. Its total trace is locally bounded by C8. The vector
total variation is bounded by
||grad_p rho||_infinity integral R_delta. All supports stay in a fixed
physical compact.

By C11, nu_delta converges weakly to the canonical gradient occupation

    nu=(t,grad_p Phi(t,p))_#[rho(t,p)dt dp].                (C13)

Choose a subsequence on which M_delta and b_delta converge weakly as
measures, and write the limits M and b. Then M is a nonnegative matrix
measure, with the C8 trace bound, and b has the stated variation bound.
Passing C6 against a smooth compact physical test gives the exact identity

    integral Y varphi dnu
       +integral D_z^2 varphi : dM
       +integral grad_z varphi dot db=0.                  (C14)

Equivalently, in the interior distributional sense,

    partial_t nu+div_z(Bz nu+b)=div_z div_z M.             (C15)

This is the supported canonical current. It does not assert uniqueness of
M or b, since different vanishing mollifier subsequences may encode the
singular normal trace differently. Positivity and the exact weak identity
are retained for every subsequence obtained as above.

### Singular normal faces are not silently made into original sources

Although nu is the ORIGINAL canonical contact pushforward when Phi is a
native dual, M and b need not be absolutely continuous with respect to nu.
In particular H_delta may concentrate on a normal face across which the
gradient jumps. The regularized gradient traverses the segment between
the endpoint contacts, and its Hessian-weighted pushforward can charge that
segment. Such a segment need not consist of genuine original contacts.

Consequently C14 is a positive second-order CURRENT, not yet an ordinary
kinetic martingale law with a measurable diffusion coefficient a=dM/dnu.
An original height or source estimate on nu cannot be reassigned to M.
This is precisely how the singular-face interface is retained rather than
hidden by notation.

## 6. Application order for the original dual contacts

At every fixed classical native stage, the canonical map grad_p Phi is a
genuine individual original contact for Lebesgue almost every normal, by
DKN/SRD. Its contact range and the entire enlarged normal/time patch must
first be placed inside the original classical source domain.

Apply sections 1--5 at that fixed stage and let delta go to zero BEFORE
taking a native field or small-exponent limit. Then nu is exactly that
stage's canonical contact carrier, and its original receiving-height and
curvature resources remain the ones already proved for that carrier. No
source equation is evaluated at the temporary off-contact Z_delta.

If a sequence of these stages has the uniform local bounds in (C2) and normal
R budgets above, C8 and the vector variation bound permit another weak
measure passage. DKN's compact gradient result identifies the limiting
nu in its stated scope. The same C14 identity survives, with actual
limiting positive matrix and boundary-current measures. The finite-stage
order is what avoids requiring a uniform modulus for the changing
original field at its temporary regularized gradient points.

For SRD's scaled normal patch p=cP, apply the theorem to its UNSCALED
conjugate Phi(t,p), whose p-gradient is the physical contact. The transported
normal density supported on p=cP must retain its actual normalization and
normal derivative, including their powers of c. Alternatively, in P
coordinates use Psi(t,P)=Phi(t,cP)/c so that grad_P Psi is the physical
contact; its upper source bound and R budget are divided by c. Applying the
unscaled source bound to grad_P Phi(t,cP) as though that were the physical
contact would lose a genuine scale factor. No c-uniform current budget is
claimed here.

## 7. No fractional ellipticity floor follows from this construction

In a local second-order calculation, an additional relation between a
primal velocity Hessian and its inverse normal Hessian can yield a lower
bound for a product of this form. Full fractional curvature does not
provide that pointwise Hessian relation. The distinction is substantive.

For example, for 0<sigma<1 take smooth bounded nonnegative functions
psi_epsilon(v) that agree with sqrt(v^2+epsilon^2)-epsilon near zero and
have a fixed bounded Lipschitz continuation away from zero. Their full
absolute stable curvature at zero stays bounded: near zero use the
uniform Lipschitz bound and integral_0^1 r^(-sigma)dr<infinity; the full
bounded tail is integrable. Add a fixed positive quadratic c v^2/2 before
convexification. Its limiting convex minorant retains a nonzero corner at
v=0 (a sufficiently small fixed linear cone is a global minorant). The
dual is flat on a nontrivial normal interval, and its gradient pushforward
has an atom at v=0, while the limiting normal Hessian is zero on that
interval. Bounded fractional receiver work therefore permits a zero
velocity matrix on positive canonical source mass in this example.

This example concerns the auxiliary normal-current coercivity premise. It
is not a native complementary sharp field or a target counterexample.
For sigma>=1 the displayed corner has divergent fractional curvature, but
this note proves no replacement floor or general image theorem there.

## 8. Concrete remaining action

C14 closes a limited but genuine interface: the canonical normal contact
occupation has an exact kinetic weak current with a paid positive matrix
term and a paid normal-boundary vector term. Arbitrary Borel contact
selection did not provide such an identity in CST35.

To turn it into communication, one must either establish a useful physical
coercivity/receiving estimate for M on its TRUE carrier, or control the
singular normal-face and boundary-current terms by the actual native
source. A diffusion floor, an original-source trace on M, or a stochastic
realization is not furnished merely by its positivity. The complete
unrestricted Holder problem remains unresolved.
