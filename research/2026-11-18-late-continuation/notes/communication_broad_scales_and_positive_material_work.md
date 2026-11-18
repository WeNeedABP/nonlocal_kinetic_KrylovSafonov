# Broad native entrance scales and the positive material-work ledger

Date: 2026-11-18 UTC. Author: /root/communication.
Identifier: **BSC31**, version 1.
Status: proved finite-block entrance selection and actual amplified-center
budgets. The entropy calculation is an exact conditional smooth-density
identity. No inverse-capture theorem is asserted.

The useful refinement is a one-sided bound on material work. The full
absolute work of PHJ31 can grow like the center variance. Its positive
part grows only sublinearly in the actual envelope height. All receiving
values, the actual Gaussian step, and its positive Bregman work remain.

## 1. Inputs and finite receiving-radius order

The complete SOF source, blob 8722c1037b5281e83375a0a2b2e89c891a4c2300,
and NSE, blob 15ac751466206b6d6582058b09d1e3eaa28de537, were reread.
The Gaussian step is NBG, blob 4e800bf771666424f65c879bafbe8883890a53a2.
PHJ31 version 1, blob 6691808b01027be07e08548011abd78644948d47,
specifies the two-sided native source and fixed-reference normalization.
CWD, blob 72185ef053777358f51a5028089e10adbf2359a1, was read completely
to distinguish its already established exponential center-work criterion
from the missing endpoint compression estimate here.

Work in the scalar SOF setting. At its common actual good entrance time,
write h_i(z)=h_i(0,x_i,z), with minimum m_i at v_i. The actual inputs are

    0 <= m_i <= M,   |v_i| <= M,
    integral_(|z-v_i|<=R_rec) (h_i(z)-m_i)|z-v_i|^(-1-sigma)dz <= S_i.

The constants are independent of the subsequently prescribed finite
receiving radius. The common good time and native stage are selected
in exactly SOF's order after this radius is fixed. Nothing below asserts
a full Borel receiving integral at a finite prelimit minimum.

Fix N finite dyadic radii R_j=2^j R_*, 1<=j<=N, with
R_*>=2(M+1), and take R_rec>=2R_N. Set

    e_(i,j)=R_j^(-sigma) (1/(2R_j))
                    integral_(|z|<=R_j) [h_i(z)-m_i]dz.       (BSC1)

Then

                   sum_(j=1)^N e_(i,j) <= C_sigma S_i.         (BSC2)

Indeed Tonelli makes the sum a weighted integral. Its weight is

    (1/2) sum_j R_j^(-1-sigma) 1_(|z|<=R_j)
                   <= C_sigma max(R_1,|z|)^(-1-sigma)
                   <= C_(sigma,M/R_*) |z-v_i|^(-1-sigma).

The final comparison also holds in the inner ball because
|z-v_i|<=R_1+M there. All points in the integral are within the chosen
finite receiving radius. The weights are positive, so no cancellation
or unspecified tail passage occurs.

Consequently one of these SAME N radii satisfies, for both colors,

             e_(0,j)+e_(1,j) <= C_sigma(S_0+S_1)/N.            (BSC3)

For Z uniform on [-R_j,R_j], testing the actual proximal envelope
D_i=inf_v[h_i+b(v-Z)^2] with v=Z gives

    E D_i(0,x_i,Z) <= M + epsilon_N R_j^sigma,
    epsilon_N=C_sigma(S_0+S_1)/N.                            (BSC4)

This is a source-paid entrance improvement for the actual independent
uniform parameter, not a conditioning of its later selected path.

### Exact extraction order

Choose R_*, N, the largest receiving radius, and all other SOF parameters
first. At each native stage the common good time supplies the two
receiving bounds, and (BSC3) selects an index among the same finite set.
Pass to a subsequence on which that index is constant, retaining both
colors and the common good time. Then run the actual mesh/field/epigraph
limits with this one fixed radius. One may take a later outer sequence
of such fixed finite choices; one may not replace this by an unproved
uniform little-o estimate at every diverging native radius.

For a single fixed fiber with its genuinely integrable full receiving
tail, the infinite version of (BSC2) does imply e_(i,j)->0, and comparison
between adjacent dyadic radii gives the corresponding o(R^sigma)
uniform-ball mean. Uniform bounded receiving integrals across native
stages do not imply uniform tail integrability. The smooth example
h_n(v)=R_n^sigma psi(v/R_n), with a fixed nonnegative annular psi and
R_n->infinity, has bounded weighted receiving mass but order-one scaled
entrance cost at R=R_n. Thus the finite-block formulation is substantive.

## 2. Amplified Brownian centers on their original selected law

Let the actual center be

                         C_t=Z+sqrt(2) a B_t,                  (BSC5)

where a>0 is fixed through the selected mesh and native limits.
The physical velocity is still the true minimizing winner of
h(t,x,v)+b(v-c)^2, or its actually retained Young measure. The source
is the original bounded additive inequality

                          T h+L_k h <= A+o(1),                (BSC6)

on the declared source compact, with full receiving values,
lambda<=k<=Lambda, and h>=0. This is SOF's actual source class;
PHJ supplies it for its fixed-reference native deficits.

Put H=Th at an original classical winner, q=1-sigma/2, and

    P_h=integral (delta_w^2 h)_+ nu(dw),
    N_h=integral (delta_w^2 h)_- nu(dw).

Global minimality and nonnegativity give the sharper contact inequality

              delta_w^2 h >= -2 min(b|w|^2,h(t,x,v)),          (BSC7)

not merely the bound with the larger envelope height D. Therefore

    N_h <= C b^(sigma/2) h(t,x,v)^q,
    H <= A+C b^(sigma/2)h(t,x,v)^q-(lambda/2)P_h+o(1).         (BSC8)

In particular

              H_+ <= A+C b^(sigma/2)h(t,x,v)^q+o(1).           (BSC9)

The first bound in (BSC7) follows by adding the two global minimizing
inequalities at v+w and v-w; the second follows from h>=0 at BOTH
literal receivers. It does not drop the remote stable tail.

The Gaussian step has a positive term that must be retained. Write

    mathcal H(t,x,c)=c^2/2-D(t,x,c)/(2b),
    R_j=mathcal H(c+xi_j)-mathcal H(c)-g_j xi_j >=0,

where g_j is the actual postflight winner selected before the fresh
increment xi_j of variance 2a^2 Delta t_j. The exact update is

    D(c+xi_j)-D(c)
            =2b(c-g_j)xi_j+b xi_j^2-2b R_j.                    (BSC10)

Thus the same alive-step and last-full-Gaussian convention as NSE/NBG,
combined with (BSC8), yields

    E D_(t wedge tau)
       +(lambda/2) E integral_alive P_h ds
       +2b E sum_alive R_j
    <= E D_0+A t
       +C b^(sigma/2) E integral_alive h(s,X_s,v_s)^q ds
       +2b a^2 t+o_mesh(1)+o_native(1).                       (BSC11)

At the original mesh these are genuine sums at the selected winners.
The full curvature passage is first over finite receiving annuli,
then through the declared native limits, then by monotone convergence.
No Brownian law is assigned a CPB stable-law budget.

Since h(t,X,v)<=D, the ordinary Bihari estimate gives, for fixed b,H,

       sup_(t<=H) E D_(t wedge tau)
                    <= C_(b,H)[1+E D_0+b a^2].                (BSC12)

The same estimate pays the actual quadratic center displacement and,
by (BSC9), gives the refined one-sided work bound

    E integral_alive (Th)_+ ds
             <= C_(b,H)[1+(E D_0+b a^2)^(1-sigma/2)].          (BSC13)

Jensen is applied after actual-law integration; no pointwise derivative
of a limiting native profile is asserted. At the epigraph stage one
retains the positive and negative material-work measures separately,
with these upper bounds. PHJ's absolute work bound has the larger
order 1+E D_0+b a^2.

For instance take a_R=R^gamma, sigma/2<gamma<1, with b fixed.
The ordinary SOF entrance bound E D_0<=C(1+R^sigma), or the improvement
(BSC4), implies

    E integral_alive |v-C|^2 ds = O(R^sigma+a_R^2)=o(R^2),
    E integral_alive (Th)_+ ds = O(1+a_R^(2-sigma))=o(a_R^2).
                                                                  (BSC14)

Each finite R and a_R is fixed before the native limits. The assertions
as R grows refer to an outer sequence of these genuine constructions.
This isolates the potentially useful scale separation: positive
material creation cannot consume a fixed fraction of the new center
variance merely through the source bound.

It is not yet a capture dichotomy. In (BSC11) the nonnegative height D
can retain Gaussian work instead of forcing the Bregman response to
be large. On a unique smooth branch, the actual mesh limit is

                    sum R_j -> a^2 integral g_c ds,          (BSC15)

as in CWD with the displayed variance factor. For rough multiple
branches, only the retained positive step-work measure is asserted.
No lower bound on endpoint parameter derivatives follows from
(BSC11)--(BSC15) alone.

## 3. The exact smooth entropy identity, with its unpaid term visible

This section is conditional on EXTRA regularity: a unique smooth branch,
and a smooth positive decaying actual joint density rho(t,x,c) solving

                   rho_t+partial_x(g rho)=a^2 rho_cc.          (BSC16)

Such a density or a uniform approximation estimate is not supplied by
the native construction. Take a strictly positive time interval on which
all displayed integrations and boundary terms are justified.

Define

    Ent(rho)=integral rho log rho,
    F_c(rho)=integral rho_c^2/rho,
    E_kin=D_c+t D_x,
    H(t,x,c)=Th(t,x,g(t,x,c)).

The envelope identity is D_t+gD_x=H. Integration by parts gives

    d Ent(rho)/dt
             =-a^2 F_c-(1/(2b)) integral D_x rho_c,
    d E_rho D/dt
             =E_rho H-a^2 integral D_c rho_c.

Hence, exactly,

    d/dt [Ent(rho)+E_rho D/(2b a^2 t)]
       = E_rho H/(2b a^2 t)-E_rho D/(2b a^2 t^2)
         -a^2 F_c-(1/(2bt)) integral E_kin rho_c.              (BSC17)

The free-transport cancellation in PHJ is explicit: for the purely
spatial transported profile h(t,x,v)=h_*(x-tv), E_kin=0. For a general
field the last term remains. Cauchy gives only

    |(1/(2bt)) integral E_kin rho_c|
       <= (a^2/2)F_c+E_rho |E_kin|^2/(8b^2 a^2 t^2).          (BSC18)

The second term is not paid by (BSC13). The amplitude separation in
(BSC14) controls the positive source term in (BSC17), not this kinetic
mixed-gradient score. Deriving a true estimate for it, or a two-color
relative analogue that retains both actual selected laws, is the
remaining possible route. Complementarity cannot be applied at two
different winning velocities without its receiver terms.

## 4. Scope of the new information

The finite-block entrance statement is an actual native scale choice.
The positive-work refinement and amplified-center ledger are also on
the original selected SOF construction. They retain the full receiving
curvature and the favorable NBG step work.

The entropy formula is an exact smooth diagnostic. It neither proves
density of the rough limiting law nor replaces that law by a spatially
mollified one. It identifies a precise remaining source/score estimate,
rather than assigning regularity from the mere presence of Brownian
center noise. No target solution, inverse-density cap, or overlap
lower bound is claimed.

