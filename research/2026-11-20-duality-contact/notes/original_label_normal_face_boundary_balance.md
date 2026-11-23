# LFB35 — Exact label-face and normal-boundary balance

20 November 2026. Author: `/root/original_law`.
**Written auxiliary calculation and scoped diagnostic; review requested.**
It examines the proposed extra label normal in the canonical positive
matrix current NMC35. It does not refute a source-sensitive augmented
construction, and it is not a target PDE counterexample.

Input: NMC35 `original_canonical_normal_positive_matrix_current.md`,
`a184897d6fc9dd7f61f0823978ad869e63374a71`, and the proposed augmented dual
with normal eta whose canonical gradient is the original scalar label.
The source of that proposal is a raw union field such as U(1-U)/alpha;
no global tail or source theorem for that augmented field is assumed here.

## 1. Two pure branches and the exact label interpolation

Let Phi_0(t,p), Phi_1(t,p) be smooth convex normal potentials on a fixed
patch. Use D=partial_t-(B^T p) dot grad_p and assume

    S_i=D Phi_i<=C,       R_i=C-S_i>=0.

The augmented potential is

    Phi(t,p,eta)=max(Phi_0(t,p),eta+Phi_1(t,p)).            (L1)

It is convex jointly in (p,eta). Set

    eta_*(t,p)=Phi_0-Phi_1,
    z_i=grad_p Phi_i.

Off the normal face eta=eta_*, the augmented gradient is respectively
(z_0,0) and (z_1,1). Thus its canonical occupation has an exactly binary
label even when the physical contacts differ.

Convolve L1 ONLY in eta with a nonnegative smooth symmetric probability
kernel of radius delta. This convolution commutes with D and preserves
joint convexity. If h_delta is the smoothed positive part and
theta_delta=h_delta', then exactly

    Phi_delta=Phi_0+h_delta(eta-eta_*),
    u_delta=partial_eta Phi_delta=theta_delta(eta-eta_*),
    z_delta=(1-u_delta)z_0+u_delta z_1,
    R_delta=C-D Phi_delta=(1-u_delta)R_0+u_delta R_1,
    partial_eta_eta Phi_delta=theta_delta'(eta-eta_*).     (L2)

The transition is monotone from u=0 to u=1. No derivative of a selected
original contact is being asserted; this is an exact calculation for the
two-branch potential.

Let the normal density be rho(t,p)chi(eta), with D rho=0 and chi smooth,
nonnegative and compactly supported. The label component of NMC's positive
matrix is the pushforward of

    rho chi R_delta partial_eta_eta Phi_delta dt dp d eta.

Changing variables u=theta_delta(eta-eta_*) in the transition and then
sending delta to zero gives its exact face contribution:

    rho(t,p)chi(eta_*) [(1-u)R_0+u R_1] dt dp du,
    0<u<1,                                                (L3)

on the physical segment ((1-u)z_0+u z_1,u). In particular its total label
matrix mass over u is

    rho chi(eta_*) (R_0+R_1)/2.                            (L4)

This is a genuine singular normal-face trace. It is not the binary
canonical occupation itself.

## 2. The normal-cutoff vector produces the matching endpoint term

The label component of NMC's vector current is the pushforward of

    rho R_delta chi'(eta) dt dp d eta.

In the same limit its integrated eta contribution is

    rho chi(eta_*)[R_0 delta_(u=0)-R_1 delta_(u=1)],        (L5)

at the respective physical contacts z_0,z_1. Indeed R_0 is independent
of eta on eta<eta_* and R_1 is independent on eta>eta_*; integrate chi'
on those two intervals. The transition region has vanishing Lebesgue
eta mass and creates no further vector measure here.

Let H be ANY C2 function on [0,1] satisfying H(0)=H(1)=0. The canonical
occupation makes its time and physical kinetic terms zero. Its matrix
contribution from L3 equals

    rho chi(eta_*) integral_0^1 [(1-u)R_0+u R_1]H''(u)du
      =rho chi(eta_*)[R_1 H'(1)-R_0 H'(0)].               (L6)

Its vector contribution from L5 is exactly the negative of L6. This is
ordinary integration by parts in u; the H endpoint values cancel the
derivative of the affine R interpolation.

For the concave binary test H(u)=u(1-u), this reads

    -2 integral dM_uu + integral (1-2u) db_u=0,
    integral dM_uu=rho chi(eta_*)(R_0+R_1)/2.              (L7)

The positive matrix has NOT been forced to vanish. Its entropy sign is
balanced exactly by the retained normal-cutoff drift. This cancellation
holds for every such entropy H, not only for the quadratic test.

## 3. A broad probability cutoff dilutes both terms equally

For the simplest face Phi=phi(t,p)+eta_+, one has eta_*=0 and R_0=R_1=R.
Take chi_L(eta)=L^(-1)chi(eta/L), with integral chi=1 and chi(0)>0. Then

    integral dM_uu=(chi(0)/L) integral rho R dt dp,
    |b_u|_total=2(chi(0)/L) integral rho R dt dp.           (L8)

Both vanish as L tends to infinity because the interface receives only
O(1/L) of the normalized normal mass. Multiplying by L to retain a
nontrivial interface restores both payments. With the unnormalized cutoff
chi(eta/L), the two displayed quantities instead remain constant in L.

Thus a broad eta cutoff alone does not eliminate fixed-scale label
mixing. The small normalized matrix mass is a dilution statement, not an
absence-of-interface statement. The same conclusion applies to L1 on a
fixed patch where eta_* stays bounded, with the corresponding factor
chi_L(eta_*).

Subtracting eta_+ from the potential cancels the displayed prototype
interface, but also subtracts its nonnegative Hessian measure. The
recentered potential need not remain jointly convex, so the positive
matrix argument cannot be retained unchanged after that subtraction.

## 4. Equivalent endpoint jump form of a single flat face

There is a useful related interpretation. Let A and B be the two augmented
endpoint contacts, Delta=B-A, and F(u)=varphi(A+u Delta). The face's matrix
action has the exact form

    integral_0^1 [(1-u)R_0+u R_1]F''(u)du
      =R_0[varphi(B)-varphi(A)-grad varphi(A) dot Delta]
       +R_1[varphi(A)-varphi(B)+grad varphi(B) dot Delta].  (L9)

Each bracket is a nonnegative compensated-jump remainder for a convex
test. Hence this simple off-contact segment current can be written as
two compensated jumps between the genuine endpoint contacts. It need not
be interpreted by evaluating the test's second derivative at an original
source in the interior of the segment.

For the original physical contacts, those jumps may have a nonzero spatial
component. They therefore do not produce an ordinary original kinetic
path with continuous position. Nor does L9 handle a general singular
continuous normal Hessian without a separate trace argument. The endpoint
interpretation is an exact local face formula, not a general stochastic
realization theorem.

## 5. Exact remaining use of an augmented raw source

The raw union field may provide a favorable original colour-energy term
such as Gamma(U)/alpha. That is additional information about the branch
source R_i and remains a possible route to controlling the right side of
L7. The NMC positivity and a large label-normal interval alone supply no
such improvement: L6--8 are exact identities under the stated two-branch
geometry.

Any continuation through the augmented dual must therefore pay or cancel
the real branch boundary source, retain an undiluted interface mass, and
justify original field traces on any non-endpoint current carrier. No
complete native communication or target regularity theorem is claimed.
