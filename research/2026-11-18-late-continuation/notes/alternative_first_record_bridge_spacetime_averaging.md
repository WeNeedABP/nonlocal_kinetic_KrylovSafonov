# Actual record sources give a compact Sobolev bridge current

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **RBA31**, version 1.
Status: complete proposed auxiliary estimate; independent audit requested.
The bridge remains off the original law. No domination or native history
sign is inferred from its regularity.

RTB31's exact bridge has more than a bounded density. Its transport
derivative consists of true bounded-rate first records. The actual
warmed position concentration of those records gives a quantitative
Sobolev bound for the bridge's spacetime moments, even after the
arbitrary label-dependent retention used to match the two colors.
This note derives that bound and states the precise limit of a direct
mollification comparison with the paid PES material tests.

## 1. Frozen sources and actual endpoint structure

Use scalar RTB31 v1,
`alternative_actual_first_record_material_bridge.md`, blob
`1d6941e6cf4c455ff34e16eb791e6a6266a8f81c`, on a fixed warm stage
`I=[s,s+h]` with `s>0`. Its exact source DRS30 is
`research/2026-11-18-afternoon-continuation/notes/communication_survivor_potentials_and_scalar_retry_rate.md`,
blob `eeb1c8c3e478c25bdba8483f2faed0f543e1c34a`.

The only extra actual-law input is the uniform warmed position bound
from BCP30, blob `bbb9892c9fa91b8730486da840ca9c2b5a4d92d5`:
for a structural `0<kappa<1`, throughout this fixed positive strip,

    sup_x P(|X_t-x|<=r)<=C r^kappa,       0<r<=1.       (RBA1)

It applies to every original predictable even row under consideration.
A conservative extension past the original box, if used for this upper
bound, does not change the live selected source or any true record.
The source assumptions and all stage parameters are fixed before the
native/classical limits.

For exact ancestry, CRS29 v1 was reread completely:
`research/2026-11-18-morning-continuation/notes/reviewer_characteristic_record_sobolev_and_conditional_time_energy.md`,
blob `a56c88127a535d4d32b707e2debaf25eb0fe9466`.
It already proves Sobolev regularity of the FLAT time-erased record
density in `(b,c)`, plus L2 bounds and conditional-time energy for
dominated retained records. Domination there does not transfer their
own Sobolev regularity. The object here is instead RTB's signed
between-record bridge, averaged in c and retaining physical `(t,x)`.

Let `a_i(b,c) in [0,1]` be the actual Radon--Nikodym acceptance
probability retaining RTB's common label minorant from color i. By
true first-point compensation, its retained endpoint measure in
physical variables is exactly

    S_i(dt,dx,dc)
      =j_tag(c) a_i(x-(t-s)c,c) rho_(i,t)(dx) dt dc,       (RBA2)

where `rho_(i,t)` is the original selected, prequiet, no-earlier-tag
position submeasure. In particular `rho_(i,t)<=Law(X_t,I=i)`.
The landing channel is supported in the fixed interval `[C,2C]`.
No regularity in t,x,c of the retention probability is assumed.
The formula uses only real first records and their literal receiving
positions; X does not change at the velocity jump.

## 2. A uniform negative spatial Sobolev norm for the real sources

Fix `0<kappa'<kappa` and put

    beta=(1-kappa')/2,       gamma=(1-beta)/2
                                      =(1+kappa')/4.     (RBA3)

Thus `0<beta<1/2` and `gamma>1/4`. A positive submeasure of the
warmed position law, multiplied by any bounded spatial weight, has
uniform Riesz energy of order kappa'. Indeed the ball bound RBA1,
layer cake and its bounded total mass give

    integral integral |x-y|^(-kappa') d|rho|(x)d|rho|(y)
                                                     <=C. (RBA4)

The one-dimensional Riesz Fourier identity then gives a uniform
`H^(-beta)(R_x)` norm. At low frequencies its inhomogeneous weight
is bounded by a constant times `|xi|^(kappa'-1)` as well. These
arguments remain valid for signed or complex weights by domination
of the absolute measure; no density of rho is required.

Write `S_i^c(dt,dx)=S_i(dt,dx,dc)/dc`. Equation RBA2 and Plancherel
in physical time imply

    integral_C^(2C) ||S_i^c||_(L2_t H^(-beta)_x)^2 dc
                         <=C integral_C^(2C) j_tag(c)^2 dc<infinity.
                                                               (RBA5)

All constants are independent of the classical and native indices
and of their actual acceptance probabilities. The estimate is for
the original source submeasures, not for a separately conditioned
process. No positive or negative velocity band is needed for RBA5.

## 3. The exact transport equation and elementary averaging

Use RTB's signed density k(t,b,c), and write it in physical variables

    k_tilde(t,x,c)=k(t,x-(t-s)c,c).

Extend it by zero outside the fixed stage. It is bounded, supported
in a fixed compact set in `(t,x,c)`, and belongs to L2. Its EXACT
distributional equation is

    (partial_t+c partial_x) k_tilde=S_0-S_1.             (RBA6)

This sign follows directly from RTB8: the integral of k_tilde against
a material derivative is the color-1 endpoint minus color-0 endpoint.
There are no omitted time-boundary terms after the zero extension;
the derivative of each oriented interval is its two true endpoints.

Here is a self-contained averaging estimate. Let f belong to
`L2(dt dx dc)`, with c in a fixed compact interval, and suppose

    (partial_t+c partial_x)f=S,
    S in L2_c L2_t H^(-beta)_x,           0<=beta<1.

For any bounded compactly supported velocity weight psi, set
`A_psi(t,x)=integral psi(c)f(t,x,c)dc`. Then

    ||A_psi||_(H^((1-beta)/2)_(t,x))^2
       <=C [||f||_L2^2+||S||_(L2_c L2_t H^(-beta)_x)^2]. (RBA7)

To prove this, take the Fourier transform in `(t,x)` and work on a
dyadic frequency annulus `|(omega,xi)| approximately N`, `N>=2`.
On the cone where xi has size comparable to N, put `D=N^beta` and
split the c integral at `|omega+c xi|<=D`. Its near portion obeys

    |A_hat_near|^2
       <=C(D/N) integral |f_hat(omega,xi,c)|^2 dc.       (RBA8)

For the far portion use
`f_hat=S_hat/[i(omega+c xi)]`. Since

    integral_(|omega+c xi|>D)
           |psi(c)|^2 |omega+c xi|^(-2)dc<=C/(N D),

Cauchy gives the same bound with factor `1/(ND)` and `|S_hat|^2`.
On this annulus the latter unweighted source norm is at most
`C N^(2 beta)` times its spatial `H^(-beta)` norm. Both contributions
are therefore bounded by `C N^(beta-1)` times the corresponding
dyadic squared input norms.

On the complementary cone, enlarge its fixed angular constant so
that `|omega+c xi|>=c_0 N` throughout the receiving interval. The
direct source estimate gives factor `N^(2 beta-2)`, which is no
worse after multiplication by `N^(1-beta)`. Low frequencies follow
from L2 and the finite c interval. Sum the dyadic annuli with finite
overlap. This proves RBA7, including its displayed Sobolev exponent.
One may first smooth the distributions; the weighted Fourier bounds
then pass by L2 convergence. No derivative of psi or of the original
row or retention function is used.

Apply RBA7 with RBA5--6, first for psi=1 and then psi=c on the
receiving interval. RTB's spacetime current satisfies

    ||B_0||_(H^gamma(R2))+||B_1||_(H^gamma(R2))<=C_(kappa'),
    gamma=(1+kappa')/4,           0<kappa'<kappa.         (RBA9)

Its support stays in the same fixed stage and position compact as
RTB. In particular these actual-record bridge currents form a
precompact family in `L2(dt dx)` and have uniformly controlled L2
translation moduli of order gamma. This compactness concerns B,
not its singular endpoint divergence or the original occupation.

## 4. Why this does not yet compare with the paid actual material test

The exact lower work remains

    integral [B_0 partial_t g_j+B_1 partial_x g_j]
                                      >=m-C alpha-o_j(1). (RBA10)

PES's paid common material test is integrated against the original
phase occupation and its posterior backprojection. RBA9 gives no
domination of B by that measure. Even after an independent proof of
a suitable comparison, one must still pay the derivative/limit step:
`H^gamma` regularity of B pairs directly with a derivative of g only
at substantially more regularity of g than its exponent tending to
zero provides.

The elementary mollifier calculation makes one scale conflict precise.
Let phi_epsilon be a fixed positive smooth spacetime mollifier and
let `B_epsilon=B*phi_epsilon`. Since
`div B=nu_0-nu_1` and the total endpoint mass is `2m`,

    |integral (B-B_epsilon) dot grad g_j|
       <=2m sup |g_j-g_j*check(phi_epsilon)|
       <=C m epsilon^(alpha/(1+sigma))+C_H epsilon.      (RBA11)

The last line is the exact RSD31 compact spacetime modulus; the
fixed compact velocity averaging changes only its bounded constants.
For this upper bound to tend to zero, one needs
`alpha log(1/epsilon)->infinity`. A proof paying the resulting smooth
test merely by an estimate `C alpha epsilon^(-N)` for some fixed
N>0 cannot make both errors tend to zero: vanishing of that latter
bound forces `alpha log(1/epsilon)->0`. This is a limitation of that
specific two-bound comparison, not a lower bound on its actual
commutator or a prohibition on a new signed cancellation.

Thus the new estimate supplies genuine compactness of the exact
off-law bridge, uniformly over its rough retained actual sources.
It does not authorize its use as an original occupation, remove the
RSD derivative issue, or establish the PES/NLA integrated history
sign. A source-sensitive cancellation or an actual-law comparison
with a stronger commutator estimate remains required.
