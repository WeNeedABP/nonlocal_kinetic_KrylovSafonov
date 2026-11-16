# Exponential offset averaging leaves a shear-weighted entropy flux

Date: 2026-11-16 UTC. Author: `/root/fourier_extension`.
Identifier: **EOF**, version 1.
Status: exact finite-rate auxiliary identity and tested terminal-prior
probe; independent audit requested. No exit-prior bound or target
resolution is proved.

The probe asks whether an exponential weight in the positive spatial
offset can turn LBE's exit score into a multiple of its live entropy.
It preserves OAH's collision estimate. Its exact spatial-flux identity,
however, contains an e-weighted color distribution and a further
upper-anchor remainder. The resulting priors need not match.

## 1. Literal ensemble and a running offset weight

Keep d=1, the native stage, physical cutoff delta>0, original q,
literal sources B_I, true anchors s<T<B, ground law and auxiliary
pi(e)=e^2 chi(e)1_(e>0) from OAH. Thus chi is positive and smooth,
has bounded relative first two derivatives, and decays with exponent
p>3+sigma. Keep the exact ground pullback

    W_r^e=g(V_r+e)/g(V_r) C_r(e).

Fix a structural kappa>0. Multiply each LIVE anchor contribution by

    exp[-kappa(T-r)e], r<T.                                    (EOF1)

This is a running weight; it is not silently regarded as constant
under physical evolution. Its time derivative at fixed T,e is
`kappa e exp[-kappa(T-r)e]`. At the true terminal r=T it equals one.

At a fixed physical time r let L=B-r, and let dN_I^r denote the
original g-ground path/source measure of all color-I sources s<r,
with no new anchor or shear weight. On such a path write (x,v) for
its current state and W(e) for W_r^e. Define the live observed measure

    G_I(dy,dz)=int dN_I^r int_(e>0) pi(e)W(e)
       int_0^L (L-tau) exp(-kappa tau e)
                 delta_(x-tau e,v+e)(dy,dz) d tau de.            (EOF2)

The observed point is the same Y=(X_r-(T-r)e,V_r+e), with tau=T-r.
Let G_I^(1) be the identical measure with an additional factor e.
The superscript means a shear weight, not a derivative.

The exact true-anchor exit measure is

    l_I(dy,dz)=L int dN_I^r int_(e>0) pi(e)W(e)
                                      delta_(x,v+e)(dy,dz) de.   (EOF3)

It is unchanged by EOF1. The old source floor survives for each
fixed kappa: restrict to the same compact late anchors and positive
compact shears, on which the new factor has a positive structural
lower bound. The native fine face also survives, since EOF1=1 there.

## 2. All weighted masses are legitimate without a new shear moment

Set xi=tau e. The exact transformed kernel is

    G_I=int dN_I^r int_(e>0) chi(e)W(e)
       int_0^(Le) (Le-xi)exp(-kappa xi)
                               delta_(x-xi,v+e) dxi de.         (EOF4)

Define the nonnegative measure

    K_I^(1)=int dN_I^r int_(e>0) e chi(e)W(e)
       int_0^(Le) exp(-kappa xi)
                               delta_(x-xi,v+e) dxi de.         (EOF5)

In the original tau coordinates, K_I^(1) is the live ensemble with
anchor weight one instead of B-T, retaining EOF1. OAH's uniform
bound int pi(e)W(e)de<=C gives, per unit original path/source mass,

    mass(G_I)<=C L^2/2,
    mass(l_I)<=C L,
    mass(K_I^(1))<=C L,
    mass(G_I^(1))<=C L/kappa.                                  (EOF6)

The last estimate uses
`int_0^(Le)(Le-xi)exp(-kappa xi)dxi<=Le/kappa`.
It is essential here: merely deleting the exponential before
estimating the extra factor e would require an additional shear
moment not supplied by the original OAH hypothesis. EOF6 retains
the complete positive shear tail and has no actual velocity moment.

All these measures have phase densities for almost every r, by the
same finite-history Jacobian argument as LBE. For a fixed history
from s<r and anchor T>r, the map (v_s,e) to the observed phase has
determinant T-s. For the exit measure it has determinant r-s.
Nonnegative measurable history weights, including the extra running
weight and factor e, preserve absolute continuity. Their finite
masses justify the integrations.

## 3. Exact spatial-flux identity

The distributional derivative in the observed spatial coordinate y
satisfies

    partial_y G_I^(1)=-l_I+K_I^(1)+kappa G_I^(1).                (EOF7)

To check it, use a smooth compactly supported test phi(y,z) in EOF4
with the additional factor e. Since
`partial_xi phi(x-xi,v+e)=-partial_y phi(x-xi,v+e)`, integration by
parts in xi gives the boundary `-Le phi(x,v+e)`. The upper boundary
vanishes because Le-xi=0 there. The derivative of the kernel adds

    [1+kappa(Le-xi)]exp(-kappa xi)

on 0<xi<Le. After multiplication by e chi W these are exactly the
three terms in EOF7. No physical-state derivative of q or W is
taken; xi only changes the observed spatial shift.

In particular G_I^(1) has an L1 weak y-derivative, since every term
on the right has an L1 density. This makes EOF7 usable against
bounded measurable entropy scores through its L1 representative;
no posterior spatial derivative is needed.

## 4. The actual collision bound remains valid

At fixed original path, r and xi, the parameter density is the OAH
hinge density multiplied by exp(-kappa xi). This factor is constant
in e. Therefore

    L_a^G(m/G^2)>=-C m/G^2

holds with exactly the same OAH constant for the ACTUAL frozen row
a(w)=q(r,x,v,w). For the live posterior
`p_I=G_I/(G_0+G_1)` and the nonnegative bounded scores gamma_I of
LBE, the same detailed-balance argument gives

    Collision_eta(r)>=-C R_eta(r),
    R_eta(r)=int Phi_eta(G_0,G_1).                              (EOF8)

The finite-rate L1 forward equation now has the extra positive
vector source kappa G^(1), coming from the actual derivative of
EOF1. The mass bound EOF6 makes this term integrable. Thus the
entropy chain is

    R_eta'=BirthScore_eta+Collision_eta
             +kappa sum_I int G_I^(1)gamma_I(p)
             -sum_I int l_I gamma_I(p).                         (EOF9)

Every term is an ordinary finite integral at fixed clipping and
physical cutoff. The true terminal is still r=T; no offset face
has replaced it.

## 5. Cancellation of the exponential term and the remaining priors

Substitute EOF7 into the exit score in EOF9. The kappa G^(1)
contributions cancel exactly, giving

    R_eta'=BirthScore_eta+Collision_eta+F_eta-KScore_eta,
    F_eta=sum_I int gamma_I(p) partial_y G_I^(1),
    KScore_eta=sum_I int K_I^(1) gamma_I(p)>=0.                 (EOF10)

The spatial-flux term involves G^(1), whereas the predictor p is
the posterior of G. Let

    ptilde_I=G_I^(1)/(G_0^(1)+G_1^(1)).

Because G^(1) has an L1 weak y-derivative and Phi_eta is Lipschitz
on the positive cone at fixed eta, its Sobolev chain rule gives

    sum_I int gamma_I(ptilde) partial_y G_I^(1)
       =int partial_y Phi_eta(G_0^(1),G_1^(1))=0.              (EOF11)

The last equality follows by cutoff in y and L1 integrability;
Fubini handles z. At simultaneous zero mass the same zero-set
derivative convention as LBE applies. Consequently the exact flux
can also be written

    F_eta=sum_I int [gamma_I(p)-gamma_I(ptilde)]
                                      partial_y G_I^(1).        (EOF12)

It vanishes if the shear weight preserves the color posterior.
Where G_I>0, write bar e_I=G_I^(1)/G_I. Then

    ptilde_I=p_I bar e_I/(sum_J p_J bar e_J).                    (EOF13)

Thus equality of the two conditional shear means would remove the
flux, but neither the actual law nor OAH's parameter derivative
estimate supplies that equality or a sufficient error bound.
The hidden-color information can change under weighting by e.

There is also the upper-anchor remainder KScore_eta. At a fixed
path, e and xi its kernel divided by the G kernel is

    e/(Le-xi)=1/(L-tau),

which diverges as the true anchor T approaches B. Therefore a
pointwise same-weight estimate K^(1)<=C G does not follow from
these profiles. This calculation by itself does not rule out a
more global/native estimate for KScore_eta.

## 6. What the probe establishes

The running exponential retains the legal source and fine faces,
the OAH actual collision bound and all full tails. It does not
directly turn the exit score into a multiple of the live entropy.
The exact remainder is the prior mismatch in EOF12, together with
the explicit upper-anchor term in EOF10. Treating the shear e as
a common constant would incorrectly remove the first term. Ignoring
the derivative of the running weight would incorrectly retain an
extra kappa term.

This is a tested alternative form of the terminal-prior gate, not
a target-sufficient estimate. A next proof would need a uniform
native bound on the negative part of F_eta-KScore_eta, with the
literal birth and true terminal conventions retained. No such
bound is asserted here.

## Exact sources and provenance

- OAH v1, `native_one_sided_anchor_hinge_and_actual_logarithmic_current.md`,
  **eb2dc051f52601f84d0b8ad0976a5fc6f3d34f87**.
- LBE v1, `native_live_bayes_entropy_collision_bound_and_terminal_prior_defect.md`,
  **be9aeab9a924aa015c31f7709c6ef603f539b709**; independent audit
  `../audits/fourier_audit_live_bayes_entropy_and_terminal_prior_defect.md`,
  **c96ac291013811dfeb7076f14c4ac6759205a18e**.
- The earlier IAA/OAH/HEB audit is
  `../audits/fourier_audit_integrated_anchor_and_one_sided_hinge.md`,
  **d064b57dbfbea177e3cb63b68dd8547887d09671**.

The author proposed the exponential-offset probe after auditing LBE.
`/root/native_current` independently identified the conditional e-weight
obstruction and requested preservation of the exact calculation. The
running-weight cancellation and explicit K remainder were then written
out above. No numerical evidence is used.
