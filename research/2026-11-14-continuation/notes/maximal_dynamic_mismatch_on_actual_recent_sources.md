# Maximal dynamic mismatch is paid on actual recent source descendants

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **RDI**, version 1.
Status: positive same-law source interface; independent audit requested.
All receiving objects below are future potentials or genuine actual
descendants. No instantaneous receiving mismatch of order D is inferred.

## 1. A single work field resolves the parameter-diagonal issue

Use DGS's unified velocity regularization H_u and

    Ghat_delta=G_(delta,kappa_ref delta),
    E_delta(t,z)=Ghat_delta(t,z)-H_(kappa_ref delta)(t,z),

with fixed kappa_ref>0. Choose a fixed D>0 such that
kappa_ref D<=U_*, and work on the common prereward buffer t<=T_1-D.
Define the NONNEGATIVE Borel field

    B_D(t,z)=1_(t<=T_1-D) sup_(0<delta<=D)|E_delta(t,z)|. (RDI1)

At each fixed native stage, F is continuous. Positive velocity
approximation, stochastic continuity of the unchanged actual law,
and boundedness show E_delta(t,z)->0 as delta decreases to zero.
The parameter derivatives in DGS exist at every positive parameter.
The fundamental theorem of calculus therefore gives pointwise

    sup_(0<delta<=D)|E_delta|
       <=int_0^D [|dGhat_delta/ddelta|
                 +kappa_ref|partial_uH_(kappa_ref delta)|]ddelta. (RDI2)

The integral may initially be read as an extended nonnegative
quantity. Continuity in the positive parameter makes the supremum
measurable through rational delta. No uniform native-index modulus
at delta=0 is assumed in proving this fixed-stage identity.

From EVERY actual starting phase (a,z), DGS14 bounds the future
time integral of the first integrand in RDI2 by C W(a,z), uniformly
for 0<delta<=D and on the common buffer. DGS2 and DGS1 pay the
second by the same potential. Tonelli yields

    W_(B_D)(a,z):=E_Q,(a,z)int_a^H B_D(t,Z_t)dt
          <=C D W(a,z)<=C D Psi(a,z).                   (RDI3)

For a>T_1-D the left side is zero. Thus RDI3 is a pointwise
future-potential estimate on the full needed starting domain.

This is stronger than taking the supremum of DGS10's separate
potential bounds, which would NOT justify a supremum inside the
future integral. RDI2 is the additional argument that pays that
supremum. In particular a diagnostic delta may be selected from
the future current phase inside (0,D] when estimating its VALUE
mismatch, because RDI1 is one fixed work field dominating it.

## 2. Actual normalized receiving kernels

Let N_s be the original natural first-source population, including
its immutable label and all original continuations. For 0<l<=1 use
the exact full-tail Student receiver

    K_l^g(v,dw)=r_l(w-v)g(w)dw/g_l(v),
    g_l=P_lg.

NCT9--10 realize this as the normalized receiver of a genuine
original-even subchannel, of natural rate kappa_l g_l(v)/g(v).
It is not a different kinetic generator and its rate is not replaced
by a constant. Keep the actual Q continuation after that receiver.

The direct maximal receiving estimate NCT15, applied to the raw
potential RDI3, gives

    int E_(N_s) sup_(0<l<=1) K_l^g W_(B_D)(s,Z_s)ds
                         <=C D d_j.                    (RDI4)

The original source expectation of Psi is O(d_j). The same estimate
therefore permits any premark predictable receiver scale l_s in
(0,1], with no lower cutoff. All receiving velocities are retained.
The identical original-g-weighted formulation follows from NLA's
already established bounded-potential conversion, with no new
occupation comparison.

## 3. A genuine recent descendant population

For clarity fix h>0 and a nonnegative deterministic age density
k_h on [0,infinity) with

    int k_h<=1,        k_h(a)<=C_age/h.

The exponential k_h(a)=h^(-1)exp(-a/h) is one example. Form the
actual normalized receiving source

    B_s^l(dx,dw,di)
       =int N_s(dx,dv,di) K_(l_s)^g(v,dw),

and continue it under the SAME full natural transition P^Q:

    C_t^(l,h)=int_(s<=t) k_h(t-s) B_s^l P^Q_(s,t)ds.   (RDI5)

This is a positive source cohort with actual receivers and actual
future paths. Equivalently its receiver is the rate-normalized Palm
receiver of the designated even channel. The time/space position
is unchanged at birth and the original bit stays immutable.
If l_s uses additional parent history, the displayed source formula
means the expectation over that retained history; no unsupported
Markov projection of the scale is intended.

Tonelli, the age-density bound, and the DEFINITION of the baseline
future potential give exactly

    int C_t^(l,h)(B_D(t,.))dt
       =int ds N_s K_(l_s)^g
             [int_0^infinity k_h(a)P^Q_(s,s+a)B_D(s+a)da]
       <=(C_age/h)int ds N_s K_(l_s)^g W_(B_D)(s,.)
       <=C (D/h)d_j.                                   (RDI6)

The work is zero after its displayed time support. No source-age
limit has been interchanged with a native limit. An age rule fixed
from the birth's available history is also allowed when it has the
same deterministic bound C_age/h; a rule based on future path values
is not needed for this cohort formulation.

Therefore any value mismatch selected at the descendant state with
0<delta(t,z)<=D is paid by the same right side. This does not assert
that the dynamically selected field has a corresponding generator:
its chain rule and jump dependence on the parameter are separate.

## 4. Strong all-scale fidelity and scaled jets on recent descendants

Let H_0^maj=F and H_1^maj=F^c be DGW's two positive upper Bellman
majorants, with F^c built from the complementary original reward.
They are nonnegative supermartingales before T_1. DAF/DGW give
pointwise, uniformly for the whole parameter family,

    sup_(0<delta<=D)|Ghat_delta-i|<=C H_i^maj.

VSC's centered positive convolution identity gives at a true parent

    K_l^g H_i^maj<=H_i^maj+C l^sigma A_gH_i^maj.

The unchanged source near-bit estimate and NGB's full curvature
work pay the ordinary-time integral of this receiving expression
by C d_j, uniformly over l<=1 and its predictable selections.
Supermartingality after the actual receiver and int k_h<=1 then give

    int C_t^(l,h)(sup_(delta<=D)|Ghat_delta-I|)dt<=C d_j.

Combine this with RDI1 and RDI6 to obtain the STRONG first-moment
bound

    int C_t^(l,h)(sup_(0<delta<=D)
                     |H_(kappa_ref delta)-I|)dt
                       <=C(1+D/h)d_j.                  (RDI7)

The supremum concerns the common buffered time support; outside it
the assertion is not extended. Thus D<=h gives linear native strong
L1 fidelity simultaneously for all these arbitrarily small velocity
scales on the actual recent descendant population. This stronger
conclusion uses the dynamic comparison and its maximal future-work
bound; it is not inferred from ASM's generic event weak(1,1) estimate.

The relative velocity derivative inequalities of VSR/SVS and PSW's
pointwise smoothed work bound consequently pay each fixed finite
collection of naturally scaled velocity jets on the same population.
For example, in the Student parameter u=l_dyn^sigma,

    l_dyn^k |D_v^k H_u| <=C_k|H_u-I|,
    l_dyn^sigma[A_(g_(l_dyn))H_u
                +|L_QH_u|+Gamma_QH_u] <=C|H_u-I|.

The constants use the fixed upper scale. Suprema over the permitted
delta family are allowed in these displayed scaled inequalities.
No corresponding source transport derivative is included.

## 5. One inverse horizon age can be paid on a fixed band

Let an artificial horizon T be observed and write tau=T-t. On a
fixed band r<=tau<=2r, use a D satisfying the common buffer above.
RDI6 immediately gives

    int 1_(r<=T-t<=2r)
       C_t^(l,h)( |E_(delta(t,.))|/(T-t) )dt
                   <=C D/(h r) d_j,
                   0<delta(t,.)<=D.                    (RDI8)

Choosing D<=c h r therefore yields a linear O(d_j) error for this
single inverse-age factor. The same bound may be integrated over
the fixed bounded horizon interval, with its length absorbed in C.
If the source scale depends predictably on the horizon, NCT's
uniform receiving bound still applies at each horizon before that
integration.

This band formulation is deliberate. A separate fixed-delta future
potential cannot be evaluated on an arbitrary moving diagonal without
an argument such as RDI1--3. Nor is a supremum of |E_delta|/delta
claimed: the fundamental-theorem proof pays the UNNORMALIZED maximum
with a factor D, and that is the quantity used in RDI6 and RDI8.

## 6. What is now available and what is still missing

The stopping-faithful dynamic field and the velocity-smooth field
have a rate-compatible mismatch on the actual recent receiving
population, even when the diagnostic averaging scale is selected
from the descendant's present state. The price is explicit D/h,
and a single 1/tau factor can be paid using D<=c h r on a horizon
band. This is a real source/descendant statement, not a fixed-law
Borel-decoder transfer.

There is still no bound |E_delta|<=CdeltaPsi at an instantaneous
receiver. There is no reference/free-flight future, no receiving
trace of unweighted A_gG, and no automatic regularity of a selected
parameter field. To use RDI8 in the complete risk current, its
remaining terms, physical/copy weights, and all source/time faces
must fit this same population and this exact averaging. No complete
covariance or terminal-ground reaction estimate is claimed.

## Exact dependencies

- DGS v1, `a83e01c97a39d8a8b9fe012d2f33c076008c6418`.
- DAF v1, `5ab9e7347759e0ceb81538c13a290a2d068fc5f6`.
- NCT revised source,
  `9b23fb066a3b466bf412bba2e0d57dbf05e37aef`, especially NCT15;
  independent audit `ea455aaf3a7cb083c3b5b2cdabb905796adaa719`.
- NCG v1, `6ab5fe9211e61239379e37d3895fc1ce0b2e60d1`.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.
- DGW v1, `0e483b4b2d69e95a7c42f7e25258e30154634779`, for the
  complementary majorant and its actual-channel receiving identity.
- PSW v1, `92364577a92b7b8071714e253fb1ef6ed742b162`, VSR v1,
  `287c446373a1c18052956a1c3f581ec515f55706`, and SVS v1,
  `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`, for the optional scaled
  jet corollaries, not for RDI1--6.

