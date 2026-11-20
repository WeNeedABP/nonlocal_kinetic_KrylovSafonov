# GCC35 — Gauge-invariant colour currents and the real signed interface flux

20 November 2026. Author: `/root/original_law`. Version 2.
**Exact scoped identities and a paid commutator; independent audit
requested.** The unrestricted target remains open.

Inputs: PSG35 `d000eb391a68dcee61451c8b890d65a3ed7a6863`,
CFE35 v2 `38e3c64482220bb167a226d5a15e11b014f23846`,
LSS35 `f81280577f876d4b96735fb7abc7ecf2daf0d37e`, and the full-normal
canonical source convention of NMC35. This note distinguishes the actual
native plateau extension from the mixed centre extension used by PMC35.

## 1. A classical native plateau on an exact canonical occupation

Use the paid LSS approximation whenever full phase derivatives are used.
On the fixed legal compact let Gamma be the convex envelope of the native
union obstacle with plateau feature, and write

    H=D_z²Gamma,       m=det H,       A=cofactor H,
    R=C+YGamma>=0,     M=R A,
    Y=partial_t+v dot grad_x.

At this finite smooth-obstacle stage Gamma is locally C1,1 in phase, and
its Monge--Ampere density m is supported on genuine contacts. The exact
canonical current is

    Y m=div_z² M.                                       (G1)

All identities are local, with the real compact boundary terms retained
when integrating. The original plateau label `ell=g_0(W)` is exactly
binary at these contacts and constant in a neighborhood of each one.
Thus

    Yell=0,       grad_z ell=0,       D_z²ell=0
                       at all these actual contacts.   (G2)

The possible matrix on noncontact faces is not omitted. The same formulas
can first be applied with smooth convex regularization and then interpreted
with every resulting face term retained. No assertion that the singular
limiting matrix has an automatic gradient trace is made.

## 2. The exact coloured current and cancellation of a null cofactor gauge

Multiplying G1 by the actual smooth ell and using `m Yell=0` gives

    Y(ell m)
       =div_z²(ell M)-2div_z(M grad_z ell)
                                  +M:D_z²ell.           (G3)

This is an exact distributional product identity. The last two terms are
the actual extension current and its source; they need not vanish merely
because the derivatives in G2 vanish on m.

The combined right side is invariant under

    M -> M+C_1(t,eta) A,                                (G4)

where C_1 is independent of phase. Indeed Piola's identity gives

    div²(ell A)-2div(A grad ell)+A:D²ell
                                  =ell div² A=0.        (G5)

Thus no constant positive cofactor background creates new original
colour dissipation in G3. Dropping either extension term would destroy
this exact cancellation. This is the useful gauge-invariant form of the
coloured current, though its extension terms are not yet small.

## 3. A genuine original-row commutator is small

This section uses a FINITE SOURCE carrier `m`, separately from the local
unweighted density in Sections 1--2. Take the actual canonical image of a
compact normal prior, with compact contact range, or multiply that image
by an explicit compact physical source cutoff. Retain time and any feature
priors. The carrier is supported on genuine plateau contacts. Its physical
cutoff current, normal boundary current, and any other actual boundary
terms are all retained inside the defect below. The argument does not
require the unweighted global Monge--Ampere measure to have integrable
incoming nonlocal tails.

Let k be the SAME original row at each source of this finite carrier.
Every receiver velocity is retained, including receivers outside the
compact contact range. Assume the actual union birth on this carrier obeys

    integral B_alpha dm dt<=C_B,
    B_alpha=alpha^(-1)integral|Delta_w W|² k(w)nu(dw),

and let the total integrated source mass of this m be at most C_m.
PSG's plateau estimate uses every original receiver and gives

    |L_k ell|+Gamma_k(ell)<=C alpha B_alpha.              (G6)

Define the original kinetic defect of the canonical occupation and its
colour restriction by

    D=Y m-L_k^*m,
    D_ell=Y(ell m)-L_k^*(ell m).                         (G7)

These can be distributions, not finite signed measures. For a compact
smooth test phi the exact product formula gives

    <D_ell-ell D,phi>
       =integral m[phi L_k ell+Gamma_k(ell,phi)]dt,       (G8)

where

    Gamma_k(ell,phi)=integral Delta_w ell Delta_w phi
                                                       k(w)nu(dw).

No incoming symmetry is used. One obtains G8 by pairing
`ell L_k^*m-L_k^*(ell m)` with phi; the material product term is zero
by G2. The row at the source remains unchanged throughout.
Both adjoints in G7 are defined by pairing the full original generator
with this finite source measure. Thus no source outside the declared
carrier is silently added, and no receiver tail is deleted. Multiplication
of its entire material current by ell is legitimate at this finite smooth
stage, including the retained cutoff currents.

For bounded smooth phi, `Gamma_k(phi)` is uniformly bounded by its
velocity Lipschitz norm on small marks and its height on large marks.
Cauchy--Schwarz in the complete mark and source integrals therefore gives

    |<D_ell-ell D,phi>|
       <=C_phi[alpha C_B+sqrt(alpha C_B C_m)].            (G9)

Thus the exact canonical defect is asymptotically colour-multiplicative
against fixed smooth tests. This is a paid original-row statement, not a
claim that the uncoloured defect D itself tends to zero.

There is also a sharper entropy form. Let H_0 be smooth with
`H_0(0)=H_0(1)=0`. Then `H_0(ell)m=0`, and its material test derivative
vanishes at the contact sources. At such a source a receiver contributes
to `H_0(ell_receiver)` only through a plateau change; G6 pays its absolute
rate. Consequently

    |<H_0(ell) D,phi>|<=C_(H_0,phi) alpha C_B.           (G10)

This is consistent with CFE's zero face entropy for the TRUE plateau
extension. It does not identify that extension with `H_0(b)` on a filled
face, where b is the centre mean label.

## 4. Two pure branches expose the real interface transfer

The following local description applies on a normal/parameter patch
where all active obstacle contacts have plateau labels zero or one,
both pure branches are defined and localized in the same legal compact,
and the source identities hold for each branch. It can be used on a
smaller patch where a switch stays away from the eta endpoints. We do
not extend a finite feature interval without checking these hypotheses.

The exact joint dual is

    Phi(t,p,eta)=max(Phi_0(t,p),Phi_1(t,p)-delta eta).

Write

    Z_i=grad_p Phi_i,
    R_i=C-D Phi_i>=0,
    D=partial_t-B^T p dot grad_p,
    a(t,p)=(Phi_1-Phi_0)/delta.

The winning label is one for `eta<a` and zero for `eta>a`. At branch
differentiability points,

    grad_p a=(Z_1-Z_0)/delta,
    D a=(R_0-R_1)/delta.                                (G11)

In particular the material motion of the switch involves the DIFFERENCE
of the two reserves. It is invariant under adding the same constant
cofactor gauge to both branches. The sum `R_0+R_1` in a Brier face-energy
calculation is not this signed mass-transfer rate.

Let chi(eta) be a fixed nonnegative smooth prior and normalize its total
mass to one. Define

    w_1(t,p)=integral_(-infinity)^a chi(eta)deta,
    w_0=1-w_1,
    q(t,p)=chi(a)(R_0-R_1)/delta.                        (G12)

Then

    D w_1=q,              D w_0=-q,
    grad w_1=chi(a)(Z_1-Z_0)/delta,
    grad w_0=-grad w_1.                                 (G13)

Choose a real transported compact normal weight rho, `D rho=0`, and
apply the canonical normal-current integration by parts to each branch
with weight rho w_i. In the smooth case this yields

    Y mu_i=div_z² M_i-div_z b_i+s_i,                     (G14)

with

    mu_i=(Z_i)#(rho w_i dp),
    M_i=(Z_i)#(rho w_i R_i D_p²Phi_i dp),
    b_i=(Z_i)#(R_i grad_p(rho w_i)dp),
    s_1=(Z_1)#(rho q dp),
    s_0=-(Z_0)#(rho q dp).                              (G15)

Time is retained in these formulas. Smooth normal approximation gives
the same measure-current statement with the branch's own face matrices
kept. Each branch has one constant native colour; its internal face
matrix is not declared to be an original velocity diffusion.

The source pair in G15 moves signed mass between the actual two contact
locations at the rate q. It is generally a spatial as well as velocity
transfer. Its absolute size is bounded by the two reserve budgets.
More precisely, if the switch stays at least a distance a_0>0 from
both ends of the original eta interval, each branch wins an eta set of
length at least a_0. Therefore

    integral (R_0+R_1)dt dp
       <=a_0^(-1) integral R(t,p,eta)dt dp deta,           (G16)

on that switch patch. Thus the total variation of s_0 and s_1 is paid
by the actual normal source reserve, with the displayed fixed margin and
the factor `||chi||_infty/delta`. This is a structural O(1) bound, not an
O(alpha) bound. No source is removed by declaring it a boundary term.

## 5. What has and has not been improved

G3--5 remove a misleading dependence on an arbitrary positive cofactor
gauge. G8--10 use the actual plateau's O(alpha) original jump work to
give a genuine small commutator with the original kinetic defect.
G11--16 identify the remaining feature response as a source-paid signed
transfer between pure contact branches; its direction depends on
`R_0-R_1`, and its absolute size is not presently small.

These identities do not erase the uncoloured defect D, bound it as a
Radon measure, or turn a canonical branch into an original kinetic law.
They also do not transfer G9 to PMC's different primal-mollified carrier
without a new comparison. On that carrier the mixed mean label equation
still has its real feature flux. The next concrete requirement is to
control the gauge-invariant branch transfer or defect by the SAME native
birth/receiver resources, rather than absorbing a fictitious constant
cofactor dissipation or identifying two different label extensions.
