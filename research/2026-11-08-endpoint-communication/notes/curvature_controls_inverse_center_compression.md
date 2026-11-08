# A receiving-curvature bound for compression of the proximal center response

Date: 2026-11-08. Author: `/root`.
Claim status: WRITTEN AUXILIARY PROOF, pending independent reconstruction.
Scope: every dimension at stable order `1 <= sigma < 2`; an explicit obstruction to the same conclusion below order one. This is not endpoint-map absolute continuity or a solution of the target.

## 1. Exact question and ancestry

BMS Section 7 (`research/2026-11-05-native-overlap/notes/native_overlap_brownian_autonomous_monotone_smoothing.md`) rules out a flat scalar proximal interval when the receiving curvature is finite and `sigma >= 1`. The following quantitative, all-dimensional estimate measures compression before a plateau occurs. Its only geometric inputs are two minimizing inequalities at the **same physical fiber**. It can be integrated against the actual NUP/NSE law using the receiving budget at the original selected source; it does not change that law or require a conditional center density.

Let `b>0`, `0<sigma<2`, and let `h:R^d -> [0,infinity]` be lower semicontinuous and finite somewhere. Let `v_i` be an actual minimizer of

    h(v)+b|v-c_i|^2,      i=1,2.

The values of both minima are finite. Put

    delta=|c_2-c_1|>0,   epsilon=|v_2-v_1|,
    P_R(h;v_1)=int_(0<|q|<=R) [delta_q^2 h(v_1)]_+ |q|^(-d-sigma)dq.

Extended receiving values are allowed; if this integral is infinite the conclusions with a finite curvature hypothesis are vacuous. No symmetry between different source rows or regularity in physical position is assumed.

Write `a_d` for the surface measure of the cap `{omega in S^(d-1): omega dot e >= 3/4}`, independent of the unit vector `e`, and put `k_d=a_d/2>0`. In dimension one use counting surface measure, so `a_1=1`.

## 2. The two-contact inequality

With `e=v_2-v_1` and `deltac=c_2-c_1`, the minimizing inequality at `(c_2,v_2)`, followed by the inequality at `(c_1,v_1)` with competitor `v_2`, gives

    h(v_1+q)-h(v_1)
      >= 2b(c_1-v_1) dot q - b|q|^2
                         + 2b deltac dot(q-e).

The minimizing inequality at `(c_1,v_1)` with competitor `v_1-q` gives

    h(v_1-q)-h(v_1)
      >= -2b(c_1-v_1) dot q - b|q|^2.

Adding proves the exact bound

    delta_q^2 h(v_1) >= 2b deltac dot(q-e)-2b|q|^2.       (ICC1)

It is valid for arbitrary minimizer choices, including ties. In particular, no derivative of an envelope has been used.

On the cap aligned with `deltac`, if `4 epsilon <= r=|q| <= delta/4`, then

    deltac dot(q-e) >= (3/4)delta r-delta epsilon
                     >= delta r/2,

and hence

    delta_q^2 h(v_1) >= b delta r-2br^2 >= b delta r/2.

Consequently, whenever `delta <= 4R`,

    P_R(h;v_1) >= k_d b delta
                   int_(4epsilon)^(delta/4) r^(-sigma)dr    (ICC2)

if `epsilon < delta/16`. When `epsilon=0`, interpret the integral as an improper integral. In particular it diverges for `sigma>=1`.

The estimate only integrates a fixed angular cap and a finite receiving annulus. No unproved continuity of distant receivers or a new row is involved.

## 3. Explicit inverse moduli, including the critical order

For `1<sigma<2`, define

    A_(d,sigma)=(sigma-1)4^(1-sigma)/k_d.

If `P=P_R(h;v_1)<infinity` and `delta<=4R`, then

    epsilon >= (delta/16)
       [1+A_(d,sigma) P/(b delta^(2-sigma))]^(-1/(sigma-1)). (ICC3)

Indeed integrate (ICC2), move its negative endpoint term to the other side, and raise to the power `-1/(sigma-1)`. The resulting right side is at most `delta/16`, so (ICC3) also holds in the omitted case `epsilon>=delta/16`.

At `sigma=1` the corresponding formula is

    epsilon >= (delta/16) exp[-P/(k_d b delta)].             (ICC4)

Thus finite positive receiving curvature at one endpoint excludes compression of a positive center separation to zero, in every dimension. At critical order the inverse modulus is exponential, not a power. Neither formula gives an upper modulus for the winner, which can still jump.

## 4. A paid integrated response test on the actual native law

Fix a native selected scheme, its source/center localization, a finite receiving radius `R`, and a horizon. Let `(t,X_t,C_t,V_t)` denote its actual selected source, with

    V_t in argmin_v [h_j(t,X_t,v)+b|v-C_t|^2],
    E int_alive P_R(h_j;t,X_t,V_t) dt <= M.                 (ICC5)

The fixed-field/mesh/native order is the one of NSE or NUP; for a mesh statement replace the integrals by the corresponding sums. Fix a unit vector `e_0` and `0<delta<=4R`. At the **same** `(t,X_t)` choose any actual minimizer `V_t^delta` at center `C_t+delta e_0`, on an enlarged fixed compact where the comparison is legitimate. It is a comparison variable, not a newly evolved path.

For `0<epsilon<delta/16`, (ICC2) and Markov's inequality give

    E int_alive 1_(|V_t^delta-V_t|<=epsilon) dt
      <= M / [k_d b delta
                     int_(4epsilon)^(delta/4) r^(-sigma)dr]. (ICC6)

This estimate holds for every measurable choice of the comparison minimizer. It charges curvature only at the actual source in (ICC5); no estimate under the comparison variable's law is imported.

For `sigma>1`, the right side tends to zero at rate `O(epsilon^(sigma-1))` for fixed `delta,b,R,M`. At `sigma=1` it tends to zero logarithmically. Hence the existing receiving ledger rules out ordinary-time collapse of a fixed center perturbation even with physical-position feedback. This is a response-at-one-fiber statement and retains the original time measure. It is not a trace estimate on a singular switching set.

To apply it to locally native profiles, the enlarged compact and receiving radius are chosen before the native index. The original winner's bounded height bounds its velocity. Its use as a competitor at the shifted center bounds the comparison height by

    D(C+delta e_0) <= D(C)+2sqrt(bD(C))delta+b delta^2,

so fixed native localization provides the required compact. The full original source is still used only where the original scheme is alive.

## 5. Sharp threshold: a finite-curvature plateau below order one

In dimension one, fix `0<sigma<1`, `a>0`, set `delta=a/b`, and let

    h(v)=a min(|v|,delta).

This nonnegative, continuous, bounded profile is finite everywhere. For every `|c|<=delta/2`, `v=0` is a global minimizer of `h(v)+b(v-c)^2`. On `|v|<=delta`, subtracting the value at zero gives

    a|v|+bv^2-2bcv >= bv^2 >=0.

Outside that interval the objective is at least `a delta`, whereas its value at zero is at most `a delta/4`. Thus the center interval has a genuine plateau of width `delta`.

At zero the full positive receiving curvature is finite and exactly

    P_infinity(h;0)
       =4a [delta^(1-sigma)/(1-sigma)+delta^(1-sigma)/sigma]
       =4b delta^(2-sigma) [1/(1-sigma)+1/sigma].             (ICC7)

This matches the finite scale of (ICC2) below order one. It disproves any extension of plateau exclusion based solely on finite receiving curvature to `sigma<1`. It is an auxiliary one-fiber example, not a native solution or a counterexample to the mathematical target.

## 6. Consequences and the exact remaining step

The source-paid receiving budget now supplies an explicit anti-compression estimate for the instantaneous center response in all dimensions at `sigma>=1`. It does **not** control expansion of the spatial endpoint map in its initial parameter. Physical position changes along that map, and (ICC1) compares only one fixed fiber. In particular neither absolute continuity of SOF's limiting endpoint map, a probability of reaching a spatial set, nor preservation of the initial NUP color follows from (ICC6).

A useful next test is to combine this ordinary-time response noncollapse with an independently justified source-sensitive bound on spatial feedback. Replacing ordinary-time response by a singular endpoint or local-time trace is not justified by this note.
