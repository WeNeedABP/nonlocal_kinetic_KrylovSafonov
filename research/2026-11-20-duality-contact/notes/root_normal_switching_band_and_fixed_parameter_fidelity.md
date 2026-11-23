# NMB35 — Normal switching bands and fixed-parameter canonical label fidelity

20 November 2026. Author: `/root`.
**Auxiliary theorem; independent audit requested.** The exact unrestricted
target remains open. The argument below uses convex duality and the native
separation of ALL retained contacts. It makes no assertion that a normal
label solves the original kinetic equation.

Inputs: PSG35 `d000eb391a68dcee61451c8b890d65a3ed7a6863`, its audit
`f5ec232118336aeb6298461843bd0ff075da31e1`; PMC35
`62ec4115bbf6a9e50a6257fb60ce583418dcdf01`, with audit
`8e510d4ba0c5ca217a0a346df4b6dd079b68ac81`. CFE35 v2
`38e3c64482220bb167a226d5a15e11b014f23846` is retained when identifying
what this estimate does NOT control. The repository tree was searched for
normal switching-band, margin and level-set estimates before this note;
the existing native separation argument is credited to PSG/ZBU, not new.

## 1. An elementary difference-of-convex-functions band estimate

Let f_0,f_1 be convex functions on an open normal domain U in R^m, with
local Lipschitz constants at most R. Put D=f_0-f_1. Let chi be a
nonnegative smooth cutoff compactly supported in U, equal to one on J.
Suppose

    |grad D| >= Delta > 0 at almost every point of supp chi.       (1)

The distributional Laplacians of f_i are positive Radon measures. In
particular grad D is locally BV and

    |Delta D| <= Delta f_0+Delta f_1

as measures, where the symbol Delta before a function denotes the
Laplacian, whereas the positive number in (1) is the separation constant.
For r>0, theta in R, define the scalar truncation

    T_r(s)=max(-r,min(r,s)).

The following integration by parts is valid:

    integral chi 1_(|D-theta|<r) |grad D|^2
      =-integral T_r(D-theta) chi d(Delta D)
       -integral T_r(D-theta) grad chi dot grad D.                  (2)

One rigorous proof first takes smooth scalar approximations to T_r and
spatial mollifications of D on a slightly larger compact. The functions
D converge uniformly under mollification, their gradients converge in
every finite local Lq, and their Laplacian measures have bounded total
variation. Uniform continuity of the fixed scalar composition pays the
measure limit. Equivalently the BV product rule applies directly to the
continuous Lipschitz multiplier T_r(D-theta). At the two exceptional
levels the gradient of the Lipschitz function D is zero almost everywhere
on each level set; hence the stated strict-band version follows from the
usual Sobolev chain rule. No derivative of a measurable kernel is used.

The absolute value of the right side is at most r C_chi, where

    C_chi=integral chi d(Delta f_0+Delta f_1)
                        +2R integral |grad chi|.                 (3)

Convexity bounds the first term by a constant depending only on R and
the chosen nested normal domains: insert a cutoff equal to one on the
support of chi and integrate its gradient against grad f_i. Therefore
C_chi is uniform over any such family of convex branches.

Equations (1)--(3) imply the UNIFORM LEVEL BAND bound

    |{p in J:|D(p)-theta|<r}| <= C_chi r/Delta^2.                  (4)

In particular each level set {D=theta} has Lebesgue measure zero. The
estimate is for every real theta, not merely almost every theta.

There is also a uniform perimeter statement. Approximate
1_(D>theta) by a scalar ramp across |D-theta|<r. Since
|grad D| <= |grad D|^2/Delta almost everywhere, (2) gives a bound
C_chi/Delta for the total variation of these approximations on J.
Their L1 convergence follows from (4). Lower semicontinuity of variation
therefore proves

    |D_p 1_(D>theta)|(J) <= C C_chi/Delta.                         (5)

This is a bound for the actual threshold label in normal variables. It
does not assert that the physical contact-image density is regular.

## 2. Why the native plateau dual has the two required branches

Fix a physical time and every feature parameter except the plateau
parameter eta. Use nested bounded normal domains J compactly contained
in U and a bounded eta interval I with a strictly larger interval I+.
The PSG contact construction is made on all of U x I+ at once. Its
genuine maximizers belong to one fixed phase compact K, have a uniform
own-height bound M, and have exact plateau label I(z) in {0,1}.

Let K_i be the closure, at this SAME physical time and the same other
feature parameters, of the maximizers of label i used anywhere on
U x I+. Compactness and continuity of the finite-stage original field
preserve the plateau label and its height bound under this closure.
Write F(z) for the part of the primal obstacle independent of eta.
Define, whenever K_i is nonempty,

    f_i(p)=sup_(z in K_i) [p dot z-F(z)].                         (6)

The branches are convex, globally R-Lipschitz with R=sup_K |z|.
Every retained full maximizer lies in K_0 union K_1, and restriction to
these sets cannot enlarge the full supremum. Consequently the ORIGINAL
dual satisfies, on U x I+,

    Phi(p,eta)=max(f_0(p), f_1(p)-delta eta).                     (7)

If one K_i is empty, Phi has constant eta slope and the label estimates
below are immediate. Otherwise, at almost every p both branches are
differentiable. Compact attainment of (6) and convex differentiability
imply their unique maximizers z_i=grad f_i are actual points of K_i.
PSG's same-time separation thus gives

    |grad(f_0-f_1)|=|z_0-z_1| >= Delta_M >0.                    (8)

This remains true even if a branch at this particular p loses the
competition in (7): its candidate points already belong to the uniformly
bounded-height retained set K_i. We are not claiming an original PDE at
such a losing maximizer. Only its height, location and native label are
used in (8).

The sets K_i can depend on the fixed base variables. All constants in
(3)--(8) are nevertheless uniform over the declared compact family,
because the all-contact radius and height bounds are uniform. No
measurable choice of a maximizing point is needed for the bounds; the
convex branch functions can also be defined from their compact argmax
graphs, if their base measurability is needed.

Apply (4) with theta=-delta eta. The original label on full normal
measure is

    I(p,eta)=1_(f_1(p)-delta eta>f_0(p)).                         (9)

It is unique almost everywhere at EACH fixed eta, with a uniform normal
BV bound (5). This removes the need to discard exceptional eta merely
to separate the two native colours in ordinary normal measure.

## 3. Fidelity of an approximate dual at a fixed parameter

Let Psi(p,eta) be convex in eta with slopes in [-delta,0], and suppose

    |Psi-Phi| <= epsilon on U x I+.                              (10)

Let b_Psi=-Psi_eta/delta, which belongs to [0,1] wherever the eta
derivative exists. At any fixed eta in I at which this derivative is
defined for almost every p, put

    a(p)=|f_0(p)-f_1(p)+delta eta|.

Let L>0 be smaller than delta times the distance from I to the boundary
of I+. If a(p)>0, the old function Phi(p,.) is affine with slope either
0 or -delta on the eta interval extending distance
min(a(p)/(2delta),L/(2delta)) from eta in the direction of its switching
point. The convex secant inequalities and (10) then yield

    |b_Psi(p,eta)-I(p,eta)|
         <=min(1,C epsilon/min(a(p),L)).                       (11)

For example, if the old slope is zero, use the left secant between eta
and eta-min(a/(2delta),L/(2delta)); the old increment is zero and the
two approximation errors cost at most 2epsilon. The new derivative is
nonpositive. The old slope -delta case uses the right secant. Thus no
derivative closeness is assumed in (11).

For 0<epsilon<min(L/4,1/4), partition 0<a<L into dyadic shells
epsilon 2^j <= a < epsilon 2^(j+1). Equation (4) bounds their measure
by C epsilon 2^j/Delta_M^2, and (11) bounds their contribution by
C epsilon/Delta_M^2 on each shell. The innermost band costs Cepsilon
and the set a>=L costs Cepsilon |J|/L. Summing gives

    integral_J |b_Psi-I| dp
          <= C epsilon [1+log(L/epsilon)].                       (12)

The constant includes R, the normal margins, Delta_M, L, and delta;
none depends on the native stage. Since I is binary,

    integral_J b_Psi(1-b_Psi) dp
          <= C epsilon [1+log(L/epsilon)].                       (13)

These are FIXED-PARAMETER estimates. No eta integration or eta-boundary
cancellation is used. For the smooth eta regularization in PMC the
derivative exists at every eta; otherwise the ordinary almost-everywhere
eta qualification for Psi is retained explicitly.

## 4. Application to the new primal-mollified canonical carrier

PMC constructs a phase-smooth, strictly convex Gamma_e, with
Phi_e=Gamma_e^*, eta slopes in [-delta,0], and
|Phi_e-Phi|<=C e on nested legal normal compacts. It optionally smooths
eta inside I+, so the fixed-parameter derivative in Section 3 exists.
Taking Psi=Phi_e in (12)--(13), and integrating the finite time and
other-feature base measure, gives

    integral da integral_J b_e(a,Z_e(p),eta)
                           [1-b_e(a,Z_e(p),eta)] dp
                      <=C e [1+|log e|]                         (14)

for EVERY eta in the chosen smaller interval I. Here
Z_e=grad_p Phi_e and b_e=Gamma_(e,eta)/delta. The constant is uniform
in eta and the native stage. This is the same mean label and the same
new canonical carrier as PMC, not the Gaussian observation of the old
carrier.

If a physical compact has all its normal preimages in J, the smooth
change of variables dp=m_e dz proves the corresponding same-carrier
bound there:

    integral da integral_K b_e(1-b_e) m_e dz
                      <=C e [1+|log e|].                         (15)

The PMC bound averaged over eta is O(e), slightly sharper as a rate.
The gain of (14)--(15) is that they hold at each fixed eta. Neither rate
is a Hölder exponent for the original target.

## 5. What remains unpaid

The normal switching-band and perimeter estimates control the location
of the label interface. They do NOT control a source weight concentrated
on that interface. In particular an L1(dt dp) bound for a nonnegative
reserve R does not imply a bound for its trace on
{f_0-f_1+delta eta=0} at a prescribed eta.

PMC's exact coloured current still contains

    delta^(-1) partial_eta(R_e m_e),

and its entropy contains the corresponding eta flux. CFE's null
constant-cofactor gauge and off-contact face discrepancy are unchanged.
A band of normal volume O(epsilon) can carry an order-one limiting
face current if its coefficient grows like epsilon^(-1). The perimeter
bound alone does not make that coefficient small.

The useful additional resource is now precise: native separated
contacts give uniformly bounded normal switching perimeters and
fixed-parameter fidelity for the SAME regularized canonical carrier.
A closing argument must still estimate its genuine weighted face
source, or replace that current by a source-preserving one.
