# Activity-priced fair trees give quantitative costate regularization

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **APR34**.
Status: exact conditional control/value corollary. The proposed
global activity constraint is reference-feasible and linear; the
estimates below retain its actual multiplier. They do not claim
that truncated activity prevents fast phase operations.

Complete inputs: UCO34
**c4f8463fba3cdaf25e23a1486ad0afadf7c4086a** and audit
**67861dbc2ab043243cf3670ebed2a846a44b3d55**; UVC34
**fcca89154a3e20d23530560847576b2d00263626** and audit
**99104aa79df52cbcaffe8e58f4a3e47c3ea73fc1**; FPO34
**2c3836d0ad624be0b9ef620e2a00d2d6e000b9a0**; DMC34
**cfc4389ba53194cf308f75f9b524cd23f92099f4**. The global
activity resource and the same dyadic cost were independently
proposed/calculated by `/root/kinetic_mollification`.

## 1. A genuine linear reference-feasible resource

Set

    h(w)=min(|w|^2,1),
    A_act=sum_i E int_live int q_i(t,w)h(w)nu(dw)dt.  (A1)

This is the actual jump activity on the original source measure.
It is linear in the occupation/rate pair. The original bounded
reference row has

    A_ref<=Lambda T_* int h(w)nu(dw)<infinity.

Thus choosing a budget B above this bound by a fixed margin is
legitimate. It does not require an unproved second moment of the
un-stopped stable velocity. Near zero the square is integrable
because sigma<2; at infinity the truncated weight is integrable
because sigma>0.

If this resource is added to the full-height global program,
the same convex-union argument in UCO applies with two linear
constraints. A supporting plane to the finite concave value
function gives multipliers tau,s>=0. The strict common reference
gives

    tau(d-C_ref)+s(B-A_ref)<=J_actual+value_gap.       (A2)

For a fixed height allowance and the native fine objective
J_actual=O(alpha), with value_gap=o(alpha), both multipliers
are O(alpha). This is a NEW declared program, not a constraint
retroactively placed on GOC, DCC, or NCB. Only the conditional
value estimates for this program are used below.

## 2. The source gauge leaves a real activity price

For fixed actual tests and multipliers the running reward is

    f-tau chi(L_q-L_k)F-s int qh nu.

After the full-height gauge psi=v-tau chi F, the source reward
becomes f+tau chi A_F-tau F, as in UCO, but the activity price
remains. In particular a fast fair jump with outcomes +/-w
costs s h(w), because it is ONE physical accepted jump. The
single-split dynamic inequality is therefore

    psi(v)>= [psi(v+w)+psi(v-w)]/2-s h(w),
    delta_w^2 psi(v)<=2s h(w).                     (A3)

The factor two in the second line is the generator's paired
normalization. This is an upper midpoint-curvature bound; it
is not an assertion that the activity term vanishes in the gauge.

At a fixed finite box A3 applies to interior receivers, with the
same finite-continuation order and true exceptional exits as UVC.

## 3. Exact expected price of the entire dyadic reset

For a target increment a, DMC's depth-n unfinished branch has
probability 2^(-n) and its next fair increment is 2^n a. Its
total expected activity price through depth N is exactly

    s C_N(|a|),
    C_N(r)=sum_(n=0)^(N-1) 2^(-n)min(4^n r^2,1).  (A4)

For r>=1 the infinite sum is 2. For 0<r<1, let
N_0=ceil(log_2(1/r)). Direct summation gives

    C_infinity(r)=r^2(2^N_0-1)+2^(1-N_0).

Writing u=2^N_0 r in [1,2), this is
r(u+2/u)-r^2. Since u+2/u<=3 on that interval,

    C_infinity(r)<=min(3r,2).                      (A5)

Thus the cost is Lipschitz in a small requested displacement,
and it stays bounded for arbitrarily large requested velocities.
A truncated activity resource does NOT make a large reset
quadratically expensive.

## 4. Quantitative velocity oscillation, with the box price retained

Suppose the gauged value has the uniform sublinear receiving
bound |psi(t,x,v)|<=C(1+|x|^beta+|v|^beta), beta<1.
Run the depth-N fair tree at fixed t,x. Its literal finite
dynamic comparison gives

    psi(v)>=(1-epsilon)psi(v+a)+epsilon psi(v_far)
                                                -s C_N(|a|),
    epsilon=2^(-N),
    v_far=v-(2^N-1)a.                              (A6)

If the fibre contains a ball of radius R and v,v+a lie in a
fixed interior compact, choose the largest depth whose far
node still has size comparable to R. Then epsilon is comparable
to |a|/R. The sublinear last-node term gives

    |psi(v+a)-psi(v)|
       <=s min(3|a|,2)+C |a| R^(beta-1),            (A7)

after also applying the reverse tree. The constants may include
the fixed starting/target compact. Every finite node remains an
actual admissible source; no hard height stop is removed.

In a full-space experiment, or in a justified expanding-box
limit for these fixed data, the last term vanishes. Consequently

    Lip_v psi<=3s,       osc_v psi<=2s.             (A8)

This is a quantitative source/control regularization estimate.
For A2's fixed-allowance fine program it is O(alpha). It is
stronger than a qualitative weak phase-flat limit, while still
retaining the independent common time level in THP34.

## 5. What happens to a fast phase operation

In FPO's full-space two-tree/short-flight scope, each velocity
reset costs at most 2s by A5. The constant-baseline flight has
activity cost s ell h int h(w)nu(dw), which vanishes with its
duration. Its sublinear original-source and height occupation
costs vanish exactly as in FPO. The literal height source still
telescopes before gauging.

Therefore that conditional full-space comparison gives

    psi(t,z)>=psi(t,z')-4s,
    osc_phase psi(t,.)<=4s.                        (A9)

The conclusion is a bounded price for fast phase comparison,
not a prohibition of it. The native box expansion, actual
receiving fields, and fixed-reward hypotheses in FPO remain
necessary. No uniform native upper trace is asserted merely
from A9.

For comparison, replacing the large-mark truncation by a
subcritical weight growing like |w|^beta, beta<1, produces a
dyadic reset price comparable to s|a|^beta at large a. It is
still compatible with rare balancing velocities. A global
quadratic receiving weight would have a different effect but
is not reference-finite for the original stable row; it cannot
be introduced under the present hypotheses as a harmless
auxiliary estimate.

The exact surviving advance is A7--8, with its stated multiplier
and box price. The nonzero common time level and the native
communication obligation are not removed by activity pricing.
