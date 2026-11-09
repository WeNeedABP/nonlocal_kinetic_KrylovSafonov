# A selected actual source age has a paid binary spatial decoder

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: SAD.
Status: **written source-cohort and stopping-time consequence; independent audit requested**.

This transfers the ordinary physical spatial-risk estimate to one actual
short source age, with the original physical time retained. Section 7
strengthens the estimate for a genuine source with compact receiving
velocities: one common binary decoder has error
`O(D+(D/h)^gamma)` on both the ordinary population and the selected
age record. This is `o(h)` when
`h=D^theta`, `theta<(sigma+1)/(3sigma+2)`.

For a binary decoder, error probability, first absolute error, and mean
square error agree. No statement identifies an affine carrier, propagates
a birth density score, or transfers a decoder through an independent
kinetic copy. The more general argument in Sections 1--6 is retained.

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

## 7. Compact receiving velocities improve the actual-age estimate

Added 2026-11-09 UTC. This section is the substantive strengthening of
v1, preserved at blob `7dc527ad2878160fa81a29d8d5c48322a9ead078`.
It uses the same ordinary receiving trace, but chooses its averaging
radius jointly with the source age instead of first optimizing the
ordinary population alone.

### 7.1. The compact source is genuine and keeps structural mass

Choose a fixed bounded smooth probability density `r_b` supported in
`B_(R_b)` and a fixed incoming threshold `R_0`. Mark actual jumps with
the product-velocity source

    J_z(dv')=kappa 1_(|v|<=R_0) r_b(v')dv'.          (SAD18)

The source lies below the original lower stable floor after one fixed
small structural choice of `kappa`: on its support
`|v'-v|<=R_0+R_b`, and `r_b` is bounded. This is a marking of the
unchanged actual law. The possibly noneven source is not subtracted
and declared to have a separate drift-free residual law.

Equivalently, one can submark FPC's product source by accepting only
receivers in a fixed ball, then take the first accepted event. The
acceptance probability is a positive structural constant. FPC's
first-source mass and per-tag lower bounds use only the bounded source
hazard and the incoming velocity-tail flag; they apply with the new
fixed rate. No relative derivative estimate for the compact density
is asserted or needed here.

Let `S` now be the first event of SAD18 in `[a,b]`, and `E={S<=b}`.
Then `|V_S|<=R_b` on `E` exactly. Both tag masses stay structural
under the same hypotheses as Section 5.

### 7.2. Conditional short-age high-velocity occupation

For `R>=R_*`, where `R_*` is a fixed sufficiently large multiple of
`1+R_b`, and for `0<h<=1` with `S+2h<=T`,

    E[1_E int_0^(2h)
        1_(|X_(S+r)|<=A, |V_(S+r)|>R)dr]
       <= C A h R^(-sigma-1).                       (SAD19)

Here is the conditional proof, including both time faces. On `E`,
condition on the complete actual `F_S`. The stable upper bound and
evenness give

    P(sup_(r<=2h)|V_(S+r)-V_S|>R/4 | F_S)
       <= C Lambda h R^(-sigma).                    (SAD20)

To see this, split future marks at a fixed fraction of `R`. The
conditional expected number of larger marks is `O(h R^(-sigma))`.
The remaining symmetrically compensated martingale has conditional
bracket `O(h R^(2-sigma))`; Doob's inequality gives the same tail.
Evenness removes the compensation drift. All future marks are retained
in the resulting estimate.

Apply LHV's bounded test

    Phi(x,v)=R^(-1) zeta((e.x)/A) chi_0((e.v)/R),

where `chi_0` vanishes below `1/2` and equals one above one. The
initial value `Phi(X_S,V_S)` is zero, since `|V_S|<=R_b` and `R`
is large enough. The true terminal face has conditional absolute
expectation at most `C h R^(-sigma-1)` by SAD20. The complete collision
integral is bounded by `C h R^(-sigma-1)`, as in LHV7. Its transport
derivative is nonnegative everywhere and is bounded below by `c/A`
on the corresponding high-velocity slab. Conditional Dynkin therefore
gives the slab estimate with the factor `h`. Summing over signed
coordinate directions proves SAD19.

For `sigma<=1`, use the same localization as LHV: bounded test values,
a uniformly integrable collision bound, and nonnegative transport
permit bounded and monotone convergence. No first absolute velocity
moment is needed. The receiving position may be arbitrary; no spatial
birth density or compact spatial birth support was used. The extra
factor `h` comes from the zero initial high-velocity face and the
short actual future interval, not from discarding a time boundary.

### 7.3. One ordinary receiving average works on both populations

Use the ORIGINAL canonical ordinary trace from OPRT and put

    g_R(t,x)=|B_R|^(-1) int_(B_R) b^tr(t,x,v')dv',
    chi_R(t,x)=1_(g_R(t,x)>=1/2).                    (SAD21)

This is one deterministic decoder depending on `(D,h,R)` and the
fixed original law, but not on `S`, on the age, or on the tag. The
ordinary null-set convention for the receiver average is LHV11--12.

Let

    e(t,z)=int q(t,z,w)
          |b^tr(t,z+(0,w))-b(t,z)|^2 nu(dw).

For `|v|<=R`, LHV's receiver Jensen inequality gives
`|b(t,x,v)-g_R(t,x)|^2<=C R^sigma e(t,x,v)`.
Thresholding and the squared triangle inequality consequently give,
at ordinary incoming points,

    1_(chi_R(t,x)!=I)
       <= C|I-b(t,x,v)|^2+C R^sigma e(t,x,v)
                                      +1_(|v|>R).  (SAD22)

After multiplication by the local spatial indicator, the last term
is the local high-velocity event. The other nonnegative terms may
be bounded globally.

For the selected postbirth window, OPS's maximal estimate gives

    E[1_E int_h^(2h)|I-b(S+u,Z_(S+u))|^2 du]
       <=h E sup_(t<=T)|I-B_t|^2 <=C hD.            (SAD23)

The ordinary incoming version agrees with `B` in the time integral;
no value at an arbitrary stopping graph has been substituted. Likewise,
the literal no-count window gives

    E[1_E int_h^(2h) e(S+u,Z_(S+u))du]
       <=E int_0^T e(t,Z_t)dt <=C D.                (SAD24)

Every receiver and every physical mark remains in SAD24. The first
inequality holds because the window is a subinterval of the ONE
original path's occupation. It is not an estimate under an independent
inserted-birth law or a rate-multiplied source count.

Combining SAD19 and SAD22--24 proves

    int_h^(2h) P(E, |X_(S+u)|<=A,
                          chi_R(S+u,X_(S+u))!=I)du
       <=C[hD+R^sigma D+A h R^(-sigma-1)].          (SAD25)

For the ordinary population on `[0,T]`, the same SAD22 and the original
LHV tail give, for the SAME `chi_R`,

    int_0^T P(|X_t|<=A, chi_R(t,X_t)!=I)dt
       <=C[D+R^sigma D+A R^(-sigma-1)].             (SAD26)

The selected window measure is bounded by the ordinary occupation
measure, so all incoming and receiving null-set choices used here
are valid. The passage to a deterministic selected age uses SAD8.

### 7.4. The improved common-decoder diagonal

Choose

    R=(A h/D)^(1/(2sigma+1)),
    gamma=(sigma+1)/(2sigma+1),                      (SAD27)

when this exceeds `R_*`, as it does on every diagonal below for small
`D`. Combining SAD25 divided by `h` with SAD26, and keeping `h<=1`,
gives

    int_0^T P(|X_t|<=A, chi_R(t,X_t)!=I)dt
      +P(E, |X_(S+U)|<=A,
                         chi_R(S+U,X_(S+U))!=I)
       <= C_A [D+(D/h)^gamma],                     (SAD28)

where `U` is uniform on `[h,2h]` and independent. The second term
retains the actual physical time `S+U`; revealing or hiding `S,U`
does not change the validity of this comparison decoder. A set of
deterministic ages of measure at least `h/2` satisfies the same
selected bound up to a factor two. Choose a common age outside the
ordinary-version exceptional sets when that form is needed.

With

    h=D^theta,
    0<theta<gamma/(1+gamma)=(sigma+1)/(3sigma+2),     (SAD29)

the complete right side of SAD28 is `o(h)`. The selected full-phase
binary refit in SAD13 has the same order after adding `O(D)`;
the unthresholded first-moment refit adds `O(D log(e/D))`, also `o(h)`.
Since `(sigma+1)/(3sigma+2)>1/3`, this is a larger physical-age
range than the quoted RTC17 range, on the stated current common
Hunt law and for the stated local first-source record.

All original and selected local tag masses can be kept structural by
the fixed radius choice in Section 5. Exit selection and prelimit
errors are paid as stated there. The common decoder in SAD28 is the
ordinary receiving average, not a cohort-dependent fit; this is why
the unknown birth time can remain hidden.

The result is still a PHYSICAL decoder theorem. QBT's ballistic
semiconcavity and envelope-gap premises, an independent copied-prior
comparison, a density score propagated through the actual rough row,
and an affine-carrier identification do not follow from SAD28. The
source-driven hidden-age equation must retain those separate terms.
