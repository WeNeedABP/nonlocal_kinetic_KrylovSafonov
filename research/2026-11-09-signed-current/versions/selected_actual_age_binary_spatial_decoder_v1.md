# A selected actual source age has a paid binary spatial decoder

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: SAD.
Status: **written source-cohort and stopping-time consequence; independent audit requested**.

This transfers the ordinary physical spatial-risk estimate to one actual
short source age, with the original physical time retained. It gives a
binary decoder, so its error probability, first absolute error, and mean
square error agree. It does not identify an affine carrier, propagate a
birth density score, or transfer a decoder through an independent kinetic
copy.

## 1. One common law and the ordinary spatial decoder

Fix the unchanged common Hunt family of OPRT/OPS on a strip strictly
larger than `[0,T]`, with immutable initial bit `I`. Assume the structural
even stable upper and lower bounds and the native physical-risk bound

    rho(t)=E|I-B_t|^2 <= C_0 D,       0<=t<=T,       0<D<=1,
                                                        (SAD1)

where `B` is the canonical cadlag ordinary posterior and `b^fine` is
its stopping-time version. Assume the uniform weak-critical initial
velocity tail used in LHV. For a fixed spatial radius `A>=1`, LHV gives

    int_0^T E[1_(|X_t|<=A)|I-c(t,X_t)|^2]dt
       <= C_A D^gamma,
    c(t,x)=P(I=1|X_t=x),
    gamma=(sigma+1)/(2sigma+1).                       (SAD2)

Use a jointly Borel version of `c` in the ordinary `dt mu_t^X(dx)`
class, and define

    chi(t,x)=1_(c(t,x)>=1/2).                         (SAD3)

At every ordinary `(t,x)`, its conditional error is
`min(c,1-c)<=2c(1-c)`. Hence

    int_0^T E[1_(|X_t|<=A)1_(chi(t,X_t)!=I)]dt
       <=2 C_A D^gamma.                              (SAD4)

Because both `chi` and `I` are bits, this integrand is also their
absolute and squared difference. No square-root loss is necessary.

## 2. The actual first source and a no-count age identity

Let `S` be the first genuine product-velocity source event in a fixed
interval `[a,b]`, as in FPC, with `S=infinity` if none occurs. Let
`E={S<=b}`. The path after `S` is its original actual continuation.
The arguments below also allow any event selected at that stopping
time, such as the prebirth alive event in GCN8, provided its retained
mass is tracked separately.

Choose `h>0` with `b+2h<=T`. For every nonnegative measurable path
integrand `F_t`, the pathwise substitution `t=S+u` gives

    E[1_E int_h^(2h) F_(S+u) du]
      =int_(a+h)^(b+2h)
          E[1_E 1_(S+h<=t<=S+2h) F_t]dt
      <=E int_0^T F_t dt.                            (SAD5)

Endpoint conventions have no effect on the Lebesgue integrals. There
is only one selected birth on each path, so no source-count factor or
inverse birth-time fiber mass appears.

Applying SAD5 to the integrand in SAD4 proves

    int_h^(2h)
       P(E, |X_(S+u)|<=A, chi(S+u,X_(S+u))!=I)du
       <=2 C_A D^gamma.                              (SAD6)

Consequently a set of ages of measure at least `h/2` satisfies

    P(E, |X_(S+u)|<=A, chi(S+u,X_(S+u))!=I)
       <=4 C_A D^gamma/h.                            (SAD7)

Choose one deterministic `u_D` in this set. The same age works for
both tags, since their errors are nonnegative summands of the displayed
total error. It is selected after the fixed native law and its decoder
have been fixed. No lower bound for an unrelated copy floor is implied.

### Ordinary versions at this selected stopping time

SAD7 is not an assertion that every prescribed age carries an ordinary
spatial posterior version. If `N` is null for `dt mu_t^X`, SAD5 gives

    int_h^(2h) P(E, (S+u,X_(S+u)) in N)du=0.          (SAD8)

Thus almost every age avoids any specified such null set. The choice of
`u_D` can simultaneously avoid a countable collection of these null
sets. This supplies the required version convention for the selected
age. There is no universal spatial-posterior stopping-time theorem in
SAD8.

## 3. Hidden random age and exact spacetime domination

Equivalently, take `U` uniform on `[h,2h]`, independent of the original
path and initial tag, and put `T_U=S+U` on `E`. One may reveal `U` at
initial time; this independent enlargement preserves the common family
and makes `T_U` a bounded stopping time on the selected event.

The record `(T_U,Z_(T_U),I)` has the exact selected measure

    nu_h(dt,dz,di)
      = h^(-1) E[1_E 1_(S+h<=t<=S+2h)
                         delta_(Z_t,I)(dz,di)]dt.

Therefore, as positive measures,

    nu_h <= h^(-1) dt mu_t(dz,di).                   (SAD9)

Physical time is part of the record. The birth time and random age may
be hidden without changing the validity of the original decoder
`chi(t,x)`, which uses neither of them. SAD9 gives

    P(E, |X_(T_U)|<=A, chi(T_U,X_(T_U))!=I)
       <=2 C_A D^gamma/h.                            (SAD10)

The true posterior for this selected record can only improve its
quadratic risk. Its orthogonal refit to any ordinary comparison score
is paid by that score's actual error under `nu_h`; it is not identified
with the ordinary posterior of the unselected population.

The clock

    A_t=h^(-1) int_0^t
                 1_E 1_(S+h<=r<=S+2h)dr

is continuous, adapted, increasing, and has `A_T=1_E`. Thus the clock
version result in CPR is also compatible with SAD9. The displayed
domination, rather than an arbitrary null-set substitution, is what
transfers the spatial decoder.

## 4. Full-phase stopping fidelity and binary refit

For any bounded actual stopping time `R`, OPS gives

    b^fine(R,Z_R)=B_R,
    E sup_(t<=T)|I-B_t|^2 <=4 rho(T).                 (SAD11)

This applies to every fixed age `S+u` and to the independent random age
above, using an arbitrary fixed terminal value off `E`. In particular,
there is no inverse-age factor for the full-phase error.

There is also a useful binary version. Set

    chi_phase(R)=1_(b^fine(R,Z_R)>=1/2).

The OPS tail bound

    P(sup_(t<=T)|I-B_t|>=a)<=min(1,2rho(T)/a)

implies

    P(chi_phase(R)!=I)<=4rho(T).                     (SAD12)

For the selected age `u_D`, the union bound now gives

    P(E, |X_(S+u_D)|<=A,
          chi(S+u_D,X_(S+u_D))!=chi_phase(S+u_D))
       <=4 C_A D^gamma/h+4rho(T).                   (SAD13)

This is a refit between two binary decoders on the literal selected
physical record, not an evaluation of the ordinary spatial posterior
at an arbitrary stopping graph.

For completeness, integration of the same OPS tail gives the stronger
first-moment stopping bound

    E sup_(t<=T)|I-B_t|
       <=2rho(T)[1+log(1/(2rho(T)))]                 (SAD14)

when `0<2rho(T)<=1`, with value zero at `rho(T)=0`.
Consequently the first absolute refit from the binary spatial decoder
to the unthresholded `B_(S+u_D)` is bounded by

    4 C_A D^gamma/h + C D log(e/D)                   (SAD15)

on the same selected local record. This uses the OPS maximal tail, not
an unproved assertion that `B_R` is the posterior given an arbitrarily
selected stopping phase alone.

## 5. Native ages, mass, and true exits

Take `h=D^theta`, where

    0<theta<gamma/2=(sigma+1)/(4sigma+2).             (SAD16)

For small `D`, the horizon condition is automatic when `[a,b]` has a
fixed positive buffer below `T`. Equations SAD7, SAD10, and SAD13 give
binary spatial or decoder-refit error

    O(D^(gamma-theta)+D)=o(h).                       (SAD17)

The unthresholded refit in SAD15 is also `o(h)`. If one instead used
only a generic square-root conversion from a nonbinary mean-square
bound, the corresponding first-moment condition would be stricter;
SAD3 and SAD14 state explicitly why that loss is absent here.

Under FPC's per-tag source-mass hypotheses, the selected birth has
`P(E,I=i)>=p_i>0` for both tags, with structural `p_i`. Uniform phase
maximal tails, as supplied by compact initial phase support and the
structural even upper row bound, allow a fixed radius `A` so large that

    P(sup_(t<=T)|X_t|>A)<min(p_0,p_1)/2.

Then every age in `[h,2h]` has selected local mass at least `p_i/2`
for tag `i`. Dividing the preceding errors by these fixed masses gives
the same orders for the two normalized local record populations.
This supplies balance and a common approximate decoder; it supplies
separation, not a positive overlap of the two record measures.

For CPB use its conservative un-stopped common family and its native
physical-risk budget, including the stated true-exit error. If births
are selected only while alive, retain the predictable prebirth alive
flag as in GCN8. Removing records that have exited by their sampled
time costs at most `P(zeta_j<=T)` in total probability and mass. No
source clock is silently stopped or replaced by a different law.
The original overshoot remains part of CPB's budget. A native limit
must choose `j` so the displayed exit and approximation terms are
smaller than the desired `o(h)` scale before using SAD17.

## 6. Relation to older age estimates and the remaining obligation

RTC already gave raw-TSC physical decoder error `o(h)` in its stated
range `h=alpha^theta`, `theta<1/3`. The older local moment sources
already gave local decoder exponents above one half. SAD does not
claim the first such qualitative regime. Its inputs are instead the
canonical ordinary posterior on the current FPR/CPB common family,
LHV's critical endpoint exponent, the exact first-source no-count
selection, and the stopping-time control of OPS.

The improvement is not a copied-fidelity theorem. No estimate above
compares `chi(t,X_t)` with a decoder at `X_t+independent noise`, proves
that a diffuse transverse receiver has a different color, identifies
an affine normal or carrier, or propagates a product birth score under
the actual rough coefficient row. Those remain separate obligations
in QPD/QBT/RTC and in the hidden-birth-time resolvent calculation.

Exact inputs:

- LHV, `local_high_velocity_occupation_and_spatial_risk.md`, blob
  `95e55f1f376c6c09b45a84e560550b4e779a189e`, together with its
  `local_velocity_provenance_addendum.md` for the older moment results.
- OPS v3, `ordinary_posterior_stopping_time_version.md`, blob
  `7490f296ef82a89051d6499fedfb818e1a974ef1`.
- FPC, `first_product_source_cohort_native_ledger.md`, blob
  `df7c59b45683c4dee3b570780eceb1469e283adc`.
- GCN v2, `galilean_coarse_noise_native_transport_identity.md`, blob
  `b5ad7ba7e6e713ba0747922c84c97f1e9ae37e78`.
- CPB v2, `classical_prelimit_common_folded_transport_bridge.md`, blob
  `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
- CPR v2, `continuous_clock_trace_and_power_record_purity.md`, blob
  `77a8d530ce20dd10f491b2cd4bc068321d07ee20`.
- RTC, `research/2026-11-08-endpoint-communication/notes/raw_tsc_cohort_decoder_and_copy_current_gate.md`,
  blob `63823e2abd360d50e506a018ab3124928fd72626`, for the older
  distinct-law comparison stated above; its unresolved copied-fidelity
  premise is not imported as a conclusion.
