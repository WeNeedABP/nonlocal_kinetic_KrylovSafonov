# Soft causal snapshot diagnostic and the missing native history

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **SCD32**, version 1.
Status: reproducible finite periodic numerical diagnostic and an exact
original-PDE compatibility observation. No continuum counterexample,
native-history construction, or target resolution is asserted.

## 1. Purpose and provenance

ECF32, `receiving_endogenous_exponential_full_curvature_feedback.md`,
blob `3a84d5367bb3d220339101375361627eabb25540`, supplies one actual
population carrying the two linked features

    g_0=exp(-kappa(W+B)),  g_1=exp(-kappa(1-W+B)).

Its unresolved gate is an INTEGRATED native-history inequality for the
original-row convex reserve, the allowed aggregate-current gain, and
the causal endpoint decision regret. The source and true exits are
part of that gate. It is stronger than an arbitrary snapshot question.

The root experiment `../experiments/endogenous_two_feature_static_current.py`
already tested the linked-feature, actual Brier optimizer algebra for
positive periodic proxy kernels. Here the observer is replaced by a
Fourier quadrature of the actual soft causal Levy exponent from STC32,
`alternative_soft_tempered_causal_log_kernel.md`,
blob `b6bc8cd06a7b3428bcdbbf7f2278c0a88e8d29ce`.
The purpose is to test whether its particular causal kernel alone makes
the frozen reserve-plus-gain inequality automatic. It does not appear
to do so in this discretization. The calculations below stop after a
targeted refinement preserves the sign.

## 2. Declared finite calculation

Use d=1, sigma=1.4, soft exponent a=0.65, observer endpoint amplitude
b=0.49, soft scale c=1.4, and auxiliary age one. The actual continuous
observer exponent being quadrature-approximated is

    F(k_x,k_v)=2b int_0^1 ds int_0^infinity
       exp[-(w/(c s^(1/sigma)))^a]
       {1-cos[(k_v+(s-1)k_x)w]} dw/w^(1+sigma).       (SCD1)

The finite phase torus has lengths L_x=8, L_v=16. The 65 by 65 and
129 by 129 grids both have odd sizes. This avoids the unpaired Nyquist
mode. Inverse FFT of exp(-F) gives the finite convolution masses.
They are strictly positive in the executed runs; no negative clipping
was used. This is a numerical Fourier quadrature, not a certified
interval enclosure of the true continuous kernel.

There are two source atoms of mass one half, at x indices floor(N/4)
and floor(3N/4), and one common velocity. Their original values are 0
and 1. A cyclic index relabeling places their velocity at index eight;
this has no effect on the convolution. At both fibers, every sampled
receiving value W lies in [0,1], and BOTH features are evaluated from
this same W. The comparison original row is k_*=1. The widened
current row ranges in [1/2,3/2]. The barrier is zero in the calculation.

For every positive nonzero torus velocity displacement w, the physical
quadrature weight sums the full lattice aliases

    Delta_v sum_{j=-256}^{256}|w+j L_v|^(-1-sigma).

The endpoint weight is the same sum with the multiplier
`b exp[-(|w+j L_v|/c)^a]`. Thus the finite lattice calculation does
not simply delete all outer aliases. It is still a lattice quadrature:
the continuous small-mark core has not been supplied by this step.

The observer quadrature uses 64 Gauss--Legendre ages and 4096 logarithmic
mark nodes between 10^(-7) and 500. The leading omitted small-mark
term is added analytically:

    b w_min^(2-sigma)/(2-sigma)
        [k_v^2-k_v k_x+k_x^2/3].                    (SCD2)

The tempering correction to that small-mark term is higher order.
This is an accuracy device, not an asserted exact error certificate.

At the source law, let P_i=K*(g_i mu), let
`u=P_1/(P_0+P_1)`, and let beta=(u^2,(1-u)^2). This is the REAL
Brier optimum, without an externally chosen output decision. The
reported quantities are

    E = sum_y P_0 P_1/(P_0+P_1),
    Res = sum_(sender,mark,sign,i,y)
          mu K g_i beta_i Phi[(K'/K)(g_i'/g_i)],
    Gain = (1/4)sum_(sender,paired mark)
          |delta_w^2 sum_(i,y) beta_i K g_i| nu,
    E_b = sum_(sender,paired mark,i,y)
          mu b g_i beta_i delta_w^2 K nu,           (SCD3)

with Phi(r)=r-1-log r. Each term uses the declared discrete paired
normalization. The script records the exact implemented formulas.

The independent receiver optimization is convex. For a fixed dual
row q in [1/2,3/2], its stationary equation is a quadratic in
exp(-kappa W'). Clipping enforces W' in [0,1]. The derivative of the
resulting scalar dual is the paired current curvature, so an endpoint
or one scalar zero determines the optimum. It is not a nonconvex
multidimensional fit. A second direct generator calculation verifies
the reserve identity and the endpoint identity separately.

## 3. Executed refinement and retained result

The two refined data files are

- `../outputs/receiving_soft_causal_refine65.json`;
- `../outputs/receiving_soft_causal_refine129.json`.

The code is
`../experiments/receiving_soft_causal_endpoint_static_scan.py` and
imports the root convex optimization routine named above. Reproduce
the second run with

```text
python research/2026-11-19-morning-continuation/experiments/receiving_soft_causal_endpoint_static_scan.py --nx 129 --nv 129 --caps 1.4 --exponents 20 100 --ns 64 --nw 4096 --output receiving_soft_causal_refine129.json
```

| Grid | kappa | E | Res | E_b | (Res+Gain-E_b)/E |
| --- | ---: | ---: | ---: | ---: | ---: |
| 65 squared | 20 | 0.0002817367 | 0.0008242755 | 0.0015292835 | -2.5023644 |
| 65 squared | 100 | 0.0002817347 | 0.0008241570 | 0.0015292835 | -2.5028033 |
| 129 squared | 20 | 0.0002813170 | 0.0008543972 | 0.0015394637 | -2.4352117 |
| 129 squared | 100 | 0.0002813150 | 0.0008542775 | 0.0015394637 | -2.4356549 |

The gain is at most 1.9 times 10^(-17) in these runs: the scalar
optimization almost nulls the paired current curvature. The maximum
independent identity discrepancy is below 3.8 times 10^(-15). The
minimum kernel masses are approximately 1.14 times 10^(-8) and
2.92 times 10^(-9), respectively, both positive. The negative sign is
well separated from these algebraic verification errors. These
verification errors are not continuum quadrature error bounds.

The earlier `receiving_soft_causal_trial.json` is retained as a
development record. It used a different outer-mark convention and
less refined observer quadrature; it is not one of the comparisons
in this table.

## 4. What the sharp modulus does and does not reject

Normalize the spatial separation of the two anchors to one by kinetic
scaling, and use

    d((x,v),(x',v'))=
       (|v-v'|^8+|x-x'|^(8/(1+sigma)))^(1/8).

For the two fixed fibers, every cross-fiber distance is at least one.
Since the sampled values lie in [0,1], their cross-fiber unit sharp
modulus holds automatically, including the exact anchor equality.
For alpha=1/kappa, the script also directly checks all sampled
same-fiber pairs after this normalization. The maximum excess is
zero in both grids and at both exponents. The full cross-fiber
constraint is therefore not, by itself, the missing resource in this
particular finite example.

This check does NOT construct a global smooth original field. At a
classical exact pure-spatial sharp pair, the opposite-anchor test has
zero velocity derivative at the anchor. A local smooth extension must
honor that derivative and the correct spatial first jets. In
particular a globally smooth W confined to [0,1] cannot also realize
the nonzero spatial derivative of a nondegenerate sharp pair at its
global minimum. Native fields have priced negative room instead.
Coarse samples alone neither prove nor disprove that such a smooth
extension can be made. An earlier tentative small-mark cusp inference
is NOT used: the maximizing dual row can move when W'=0 or 1 is
active, so cap activation does not automatically create linear
curvature at the sender.

## 5. An exact missing original-time condition

Here is a concrete history test. Suppose a classical field obeys

    (partial_t+v partial_x)W+L_(k_*)W=0,

and a same-velocity pair is exactly sharp with gap one at a time t_0.
Follow the two free characteristics with that common velocity. Their
spatial separation remains fixed. If the same unit modulus holds at
all sufficiently close future times, their gap G(t) satisfies
`G(t)<=1=G(t_0)`, and consequently

    0 >= G'(t_0+)
       = L_(k_*)(t_0,z_0)W-L_(k_*)(t_0,z_1)W.     (SCD4)

With a source f, add `f(z_1)-f(z_0)` on the right. This is an
ordinary one-sided derivative assertion under the explicitly stated
future modulus premise. It is not being imported at a temporal
boundary lacking that premise, nor at an approximate native sharp
pair without its slack and order of limits.

The finite diagnostic violates SCD4 under the corresponding original
constant discrete row. At kappa=100 the values are

| Grid | L W at low anchor | L W at high anchor | kappa times outgoing gap derivative |
| --- | ---: | ---: | ---: |
| 65 squared | 0.03357568 | -0.03357568 | 6.71513566 |
| 129 squared | 0.03472413 | -0.03472413 | 6.94482604 |

The original backward equation would immediately increase the gap.
This calculation is independent of the output decision optimization.
It isolates a piece of the original history that a frozen current
test leaves out. Allowing native O(alpha) negative room does not make
it disappear for free: negative receiving curvature, actual temporal
evolution, and the barrier work must be included with their proper
full-tail weights. A constant added barrier merely rescales both
features; it does not supply the genuine nonnegative quantity
`-(T+L_(k_*))B` appearing in ECF's reserve.

ODP32, `alternative_original_drift_preserving_feedback_history.md`,
retains these resources on a constructed posterior-selected law by
preserving the original W drift. In particular its actual field,
square-work, and exponential-capacity budgets cannot be inferred
from this frozen pair optimization and cannot be discarded when
trying to realize it over a physical time interval.

## 6. Precise conclusion and continuation

The calculation is evidence against an automatic SNAPSHOT inequality
`Res+Gain>=E_b` derived only from linked exponential features, a real
Brier decision, and the soft causal kernel. It is not a certified
continuum disproof of even that snapshot statement: continuous inner
marks, exact periodization/quadrature error, and a global smooth
extension remain to be handled. It does not address the actual
integrated ECF gate with native barrier/source history.

The next mathematical action is to use the original receiving
curvature/time/convex-capacity resource in that integrated gate. A
configuration whose normalized receiving curvature scales as 1/h
cannot simply be repeated at every decreasing observation age without
checking its accumulated physical source and height cost. Whether the
full native history supplies a quantitative endpoint payment remains
open. No generic common-occupation, density, or hidden Markov-law
assumption is introduced by this diagnostic.
