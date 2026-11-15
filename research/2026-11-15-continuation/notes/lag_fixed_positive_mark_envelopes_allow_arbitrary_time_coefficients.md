# Fixed positive mark envelopes retain the full-law power estimate

Date: 2026-11-15 UTC.
Authors: `/root/lag_flux` and `/root`.
Abbreviation: **MTE**, version 1.
Status: a direct extension of WPI's actual-law theorem, with the same
positive-word majorant and the same recorded-reference proof. Fresh
review requested. No unrestricted-kernel or infinite-activity limit is
asserted here.

## 1. Precise extended row

Keep the normalized complete stable measure nu_sigma on R^d, global
transport X'=V, a_0>0, and a fixed contrast 0<=epsilon_*<a_0. Fix a
FINITE family of real vectors xi_j,zeta_j. On a spatial torus the xi_j
are integer. Let gamma_j(w)>=0 be deterministic Borel even functions
such that

```
sum_j gamma_j(w)<=1,
B={w:sum_j gamma_j(w)>0},       nu_sigma(B)<infinity.       (MTE1)
```

Let a_j(r,w) be arbitrary complex Borel functions, even in w, satisfying

```
|a_j(r,w)|<=gamma_j(w)                                    (MTE2)
```

for all relevant times and almost every physical mark. No time
continuity, time variation bound, or time-independent complex argument
is required. Define the ONE original row

```
q(r,x,v,w)=a_0+epsilon_* Re sum_j a_j(r,w)
             exp(i[xi_j.x+(zeta_j-r xi_j).v]).             (MTE3)
```

It is Borel, real, original-even, and lies in
`[a_0-epsilon_*,a_0+epsilon_*]`. Every physical mark outside B keeps
the full a_0 stable baseline. The finite family and finite activity in
MTE1 give an actual finite-rate perturbation of that baseline. Its
state dependence is a finite smooth phase sum; arbitrary measurable
time and mark coefficients do not obstruct the interlacing/mild
construction. The finite-activity constants used for that existence
step are allowed to depend on the particular family.

For an initial finite signed phase measure of total variation at most M,
write Phi(t;k) for the spatial Fourier transform of the actual forward
law. WPI's conclusions hold with constants depending only on
`d,sigma,a_0,h,epsilon_*/a_0`:

```
int_h^(2h)|Phi(t;k)|dt   <=C M (1+|k|)^(-gamma),
int_h^(2h)|Phi(t;k)|^2dt <=C M^2 (1+|k|)^(-gamma),          (MTE4)
```

for some structural gamma>0. For a positive initial measure, its
spatial marginal satisfies

```
int_h^(2h) sup_x mu_t^X(B_r(x))^2dt <=C M^2 r^gamma.       (MTE5)
```

The constants are independent of the number of templates, their phase
frequencies, the physical activity nu_sigma(B), and all time or mark
oscillations of the a_j. These are single-frequency and small-ball
power bounds, with exactly WPI's proper-class scope.

## 2. Exact complex Fourier coefficients and their positive majorant

Put

```
A_j(eta)=int gamma_j(w)[1-cos(eta.w)]nu_sigma(dw)>=0.
```

Then

```
sum_j A_j(eta)<=|eta|^sigma.                              (MTE6)
```

For the plus phase the physical perturbation symbol at time r is

```
A_(j,+)(r,eta)=int a_j(r,w)[1-cos(eta.w)]nu_sigma(dw),
```

and the minus phase uses its complex conjugate. Evenness removes the
odd sine term in the full stable generator. In either case

```
|A_(j,+)(r,eta)|, |A_(j,-)(r,eta)| <= A_j(eta).             (MTE7)
```

The real-part decomposition supplies the same factor 1/2 per signed
phase as in DWG. The adjoint physical symbol is evaluated at the
outgoing Fourier frequency, precisely as in DWG's complete word
formula. No input/output symbol exchange is made.

The centers xi_j,zeta_j are fixed. Consequently every word still has
the exact affine frequency geometry

```
S_l=sum_(i<=l) e_i xi_(j_i),
Z_l=sum_(i<=l) e_i zeta_(j_i),
eta_l(u)=u(k+S_l)+Z_l-t S_l.                              (MTE8)
```

Only the scalar complex coefficient at the interaction time `r=t-a_l`
changes. Taking its absolute value by MTE7 yields exactly the positive
order-K weight

```
2^(-K) product_l A_(j_l)(eta_(l-1)(a_l))
       exp(-a_0 J) da_1...da_K,                          (MTE9)
```

with the SAME full affine action J as WPI4. The initial Fourier factor
is bounded by M. The bounded finite-activity perturbation permits the
usual time-ordered mild expansion for measurable time coefficients;
one can equivalently first take time-simple coefficients and pass in
the integrated finite-row operator. No derivative of a_j in time is
used. The separate positive-row recursion using MTE6 gives
`W_K<=a_0^(-K)`, so the expansion weighted by epsilon_*^K is absolutely
summable with a bound independent of the finite activity. Its sum is
the same actual conservative law supplied by the finite perturbation
construction.

## 3. Overlapping envelopes are an exact probability routing

Choose `epsilon_*<c<a_0` and use WPI's complete affine c-clock. Given
its sampled physical mark w, select a label j with probability
gamma_j(w). With the remaining probability `1-sum_j gamma_j(w)`, kill
the auxiliary word. Give a selected label an independent fair sign.

This realizes the positive symbol A_j in MTE9 exactly: it is ordinary
continuous-mark data processing with subprobability routing. It does
not require the supports of the gamma_j to be disjoint. Splitting or
combining identical templates leaves the positive routing invariant.
Killing an expansion word does not kill a physical trajectory; the
actual row retains its entire stable baseline outside the perturbed
physical support.

Apply the identical routing to WPI's product reference Q_r. The gamma_j
depend only on the physical mark, so recording the selected label and
its sign adds NO external-time weight inside a recorded Whitney cell.
The true-horizon condition still leaves a uniform reference posterior
on `cell intersect (new_age,infinity)`. Thus WPI13's negative-width
budget and WPI14's likelihood bound are unchanged. In particular an
actual time-dependent a_j is NOT made part of the reference selection
rule; its absolute contribution was already bounded in MTE7.

The long-free-interval extraction, older-suffix row bound, one-frequency
localization and geometric summation now apply verbatim to MTE9.
They prove MTE4. The same positive sinc/Fejer calculation proves MTE5.

## 4. Concrete covered cases and exact restrictions

The original disjoint-band class is recovered by
`gamma_j=1_(B_j)` and constant unit-modulus a_j on B_j. More generally,
one may use

```
a_j(r,w)=1_(B_j)(w) b_j(r,w) exp(i theta_j(r,w)),
|b_j(r,w)|<=1,
```

with arbitrary even measurable time/mark amplitudes and scalar phases.
In particular arbitrary switching of amplitudes among a FIXED library
of centers and envelopes is covered. The complex phase may absorb
constant phase offsets as well.

The common deterministic envelope in MTE1--2 is essential to this
proof. A timewise bound `sum_j|a_j(r,w)|<=1` by itself need not admit
envelopes gamma_j with `sum_j gamma_j<=1`: templates can occupy the
same mark at disjoint times. Taking separate time suprema can enlarge
their sum arbitrarily. Assigning a physical mark to a label as a
function of the unknown external time would destroy the claimed
uniform reference-interval posterior. Such a reassignment is not
silently covered here.

Time-dependent centers xi_j or zeta_j are also not included: they
change MTE8's affine dependence on external observation time. Finally,
this note does not pass to an infinitely active perturbation or an
infinite template library. Such a passage requires its own actual-law
stability and exact envelope statement. Uniform constants alone are
not identified with a law-convergence theorem.

## 5. Kinetic rescaling and remaining target scope

Under QFR's kinetic/Galilean change with physical scale r_0 and restart
(t_0,x_0,v_0), the new deterministic envelope is
`gamma'_j(w)=gamma_j(r_0 w)`. Its sum remains at most one and its
physical support has finite stable intensity. The new coefficient is
`a_j(t_0+r_0^sigma s,r_0 w)` times the constant unit phase produced by
the restart, and the new centers are exactly QFR's transformed centers.
Thus MTE1--3 are closed under the same rescaling and have WPI20's
restarted small-ball estimate. No initial velocity moment is needed.

This extension does not provide a common output-frequency-block norm,
absolute continuity, colored-law overlap, or bounded-data Holder
regularization. It does not approximate every merely bounded measurable
row by a uniformly controlled envelope family. The unrestricted target
in `docs/research/TARGET.md` remains unresolved.

## Exact inputs and provenance

- WPI v1, `alternate_whitney_reference_intervals_give_full_law_spatial_power_nonconcentration.md`,
  **2973016110a34394105d2222f94bbc72d4601e3b**.
- DWG v1, `alternate_dense_interaction_words_retain_time_integrated_frequency_localization.md`,
  **b3c885b1c7139248ccd5c09a50dadd30cf8cbd82**.
- QFR v1, `lag_real_space_nonconcentration_and_kinetic_rescaling_closure.md`,
  **ab4f2535159c194c7d61fa66488c0eb59b669efc**.

`/root/lag_flux` observed the arbitrary time-amplitude/scalar-phase
extension on fixed bands. `/root` supplied the more general overlapping
positive-envelope routing. The present exact-symbol and reference-law
verification was written by `/root/lag_flux`; this is joint development,
not an independent audit. Fixed window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
