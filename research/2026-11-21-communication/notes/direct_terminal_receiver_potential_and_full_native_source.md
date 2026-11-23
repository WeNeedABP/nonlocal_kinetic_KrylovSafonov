# TRP36 — Terminal receiving-height potentials and the full native source

21 November 2026. Author: `/root/direct_proof`.
The future-potential proposal is due to `/root/contact_current`; the conditional
reservoir bound and the precise scale faces below were derived here.
**Actual-law auxiliary result, version 2; independent audit requested.**
Version 2 makes the fixed receiving bump's boundedness explicit in T14.
The exact first version is preserved under `../versions/` with suffix
`bb6df3f0`.
The unrestricted Hölder target is not resolved by this note.

## 1. Actual-law input and the receiving rate

Fix one actual HSP35 augmented law on a conservative legal strip `[a,b]`.
Its physical process has `X'=V`, the complete predictable even stable row
`lambda<=k<=Lambda`, and a nonnegative finite càdlàg height `H` with source
at most `A>=0`. We use the actual optional/supermartingale interpretation,
including its decreasing compensator, all vertical jumps, and possible
continuous vertical martingale part. The native all-time lower trace is an
additional input on precisely this law. No future physical law is changed.

Choose a genuine finite physical subchannel

    j_t(V_-) rho_t(u)du <= k_t(u-V_-) |u-V_-|^(-d-sigma)du,
    0<=j_t<=c0,       int rho_t(u)du=1.                         (T1)

For the common-receiver comparison in Section 4 the SAME `rho_t` is used
for both colours. It may depend predictably on time and a declared external
parameter, but not on the receiving height. Every receiver in T1 must be
legal for the declared native comparison. An interior compact channel does
not silently authorize an exterior comparison.

Let `phi(0)=0` be increasing, concave, `0<phi'=w<=1`, and bounded by `L`.
Use the actual physical jump compensator, disintegrated with respect to the
true receiving velocity `u`, to define the predictable nonnegative rate

    B_t = j_t(V_(t-)) w(H_(t-))
                 int rho_t(u) E[H_t | F_(t-), physical receiver u]du. (T2)

This notation denotes a disintegration of the actual joint receiving mark;
it is not a conditional expectation on an event of positive probability.
Additional latent receiving coordinates and simultaneous height changes
are retained. Equivalently `int B_t dt` is the compensator of the sum of
the ORIGINAL post-jump height over the channel further thinned by `w(H_-)`.

GRC36's exact identity

    w(h)h' = D_phi(h,h')+h w(h)-phi(h)+phi(h')
           <=D_phi(h,h')+L

and its actual concavity debit give, for every honest `S in [a,b]`,

    E[int_S^b B_t dt | F_S]
       <=phi(H_S)+(A+c0 L)(b-S).                            (T3)

The jump convention excludes a jump already observed at `S`; the integral
has no atom there. T3 includes every subsequent selected receiver. It is
proved first by localization on the actual finite-mean initial components
and then by the bounded-coordinate/Fatou argument of GRC. No moment of
`H_a` is needed because `phi<=L`. In particular `int_a^b B_t dt` is in `L1`.

## 2. The terminal potential is bounded and has an exact source

Set

    P_t = E[int_t^b B_s ds | F_t],        a<=t<=b.            (T4)

Under the usual completed right-continuous filtration, take the càdlàg
version

    P_t=M_t-int_a^t B_s ds,
    M_t=E[int_a^b B_s ds | F_t].                            (T5)

Here `M` is a uniformly integrable martingale. Positivity of conditional
expectation and T3, first at deterministic times and then by càdlàg
extension, give the simultaneous all-time bounds

    0<=P_t<=phi(H_t)+(A+c0 L)(b-t)
            <=L+(A+c0 L)(b-a),       P_b=0.                (T6)

The upper process in T6 is càdlàg. Thus a countable dense set suffices for
the extension, including the actual right limits and the terminal value.

For fixed `eta>=0`, define on this same probability space

    Hbar_t=H_t+eta P_t.                                    (T7)

Then `Hbar` is nonnegative and finite, has the same native own-height lower
trace as `H`, and agrees with `H` at the terminal face `b`. Its complete
height source satisfies

    d Hbar <= (A-eta B_t)dt + d(local martingale),          (T8)

with the ORIGINAL decreasing height compensator still present. More
precisely `Hbar_t-At+eta int_a^t B_s ds` is a local supermartingale, and
has the honest supermartingale/optional version on each integrable
initial component. T8 is the sum of the original height decomposition
and T5, not a newly solved controlled martingale problem.

The true post-jump potential `P_t` at every physical receiver is retained.
It can depend on the entire receiving history. There is no assertion that
its receiving conditional law factors, or that `B_t` bounds the receiving
value of `Hbar`. Neither assertion is needed below: `B_t` pays the original
receiving height, which already obeys the native geometric constraint.

The new continuous martingale part remains vertical because the physical
phase has no continuous martingale part. Cross variation between the old
height martingale and `M` is included in `[Hbar]^c`; for a convex transform
its complete quadratic term is nonnegative. Extra jumps of `P` with no
physical jump are likewise true vertical jumps and are not discarded
before applying the convex height remainder.

## 3. The transformed current retains a positive source term

Let `g>0` be decreasing and convex, and let `K>=0` be a legal smooth
physical test. Work on a localization where the following generators and
products are integrable; bounded `g'` and a bounded test suffice for the
new source term because T3 is finite. The DHC36 weight is an example.

The complete product formula for `g(Hbar)K`, after its height tangent is
substituted, contains

    A g'(Hbar)K + eta[-g'(Hbar)]K B_t                       (T9)

in addition to transport, the original full-row receiving remainder, and
nonnegative vertical/decreasing-compensator terms. At a physical jump the
remainder is exactly

    g(Hbar')K' - g(Hbar)K - g'(Hbar)K(Hbar'-Hbar).          (T10)

Any valid full-row scalar conjugate may be applied to T10 at its TRUE
augmented receiver `Hbar'=H'+eta P'`. The original even row is kept intact.
The subchannel T1 is used only to identify the positive source in T9;
no even-row theorem is applied to the generally non-even remainder after
subtracting a common-receiver channel.

## 4. Pairing the source pays the full native receiving-height lower bound

Take two actual colour laws with their own `H_i,P_i,Hbar_i` and physical
tests `K_i`. At one common ordinary physical time let `mu_i` be their
sending history/height measures. Set

    c_i = eta[-g'(Hbar_i)]K_i j_t(V_i)w(H_i),
    dnu_i=c_i dmu_i.                                      (T11)

Let `pi` be ANY finite coupling of source histories with marginals
`pi_i<=nu_i`. At the common receiving velocity `u`, couple the actual
conditional original receiving heights `Y_i=H_i'` in any way preserving
both marginals. Suppose the declared native receiving carrier gives

    Y_0+Y_1 >= L_native(x_0,x_1)                            (T12)

for those pairs, almost everywhere for this coupling and the SAME `rho_t`.
The native logarithmic spatial barrier is the intended example. An
own-height phase separation without the all-receiver carrier is not a
substitute for T12.

Then the positive source in T9 obeys the exact lower bound

    sum_i int eta[-g'(Hbar_i)]K_i B_i dmu_i
       >= int L_native(x_0,x_1) dpi.                       (T13)

Indeed the left side is `sum_i int dnu_i int rho_t E Y_i`.
Restricting to the dominated marginals only decreases it; coupling and
T12 then prove T13. The formula retains the original source weights and
all actual receiving marginals. If the right side is infinite, monotone
truncation gives the same extended nonnegative lower statement; one may
not subsequently subtract two infinite current terms.

There is NO subtraction of the sending heights or of separately minimized
receiving heights in T13. That is the gain over the scalar JRC36 reserve.
Its price is the actual terminal potential in Hbar and the corresponding
entrance/scale faces. This statement concerns a coupling of positive
source measures; it neither couples nor changes the future trajectories.

For outputwise Brier tests one can take
`K_i=K_h(y-z_i) beta_i(y)` with the original frozen posterior. T11 and T13
then hold for each fixed output where the integrals are finite. The two
tangent-source masses can be unequal; a coupling has only their common
dominated mass. There is no automatic lower bound of that mass by the
full Brier risk. For integrated tests `K_i=int K_h beta_i`, the source
comparison is a separate valid formula with those integrated weights.

## 5. Scale-uniform bounds on one natural slab

For a BOUNDED compactly supported probability density `rho` in a fixed ball
(for example a fixed smooth bump), set

    rho_(r,z)(u)=r^(-d)rho((u-z)/r),
    j_(r,z)(v)=c r^(-sigma)<(v-z)/r>^(-d-sigma),           (T14)

where `c>0` depends on the original lower row bound, `d,sigma`, the fixed
support radius and `||rho||_infinity`. Then T1 holds on
all marks for the fixed common centre `z`, and `c0=c r^(-sigma)`.
On a slab of length at most `C_time r^sigma`, T6 gives

    P_t<=phi(H_t)+A C_time r^sigma+c C_time L.             (T15)

For `phi_R(h)=Rh/(R+h)`, this is a deterministic bound
`P_t<=R(1+c C_time)+A C_time r^sigma`. It is independent of the scale `r`
when `R` is fixed. Both the receiving centre and the slab are fixed for
this construction. Making them depend on a copy output, terminal age, or
another evolving parameter requires that parameter's genuine faces.

The height damping is not free. Every bounded concave reservoir with
derivative at least `a>0` on `[0,M]` has `L>=a M`, simply by integration.
In particular a reservoir that retains order-one sender weight throughout
height levels growing like `log(1/h)` has a growing entrance bound.

For the explicit rational reservoir,

    w_R(H)=R^2/(R+H)^2,
    w_R(H)H <=R/4,
    w_R(H)H ~ R^2/H as H/R tends to infinity.              (T16)

The second relation follows by maximizing `R^2 H/(R+H)^2` at `H=R`.
It records the fixed-R high-sender loss in a comparison where the native
receiving lower bound is comparable to the sending height.

## 6. A logarithmic reservoir also gives a conditional terminal bound

Suppose now the actual initial cohort has
`E log(1+H_a)<infinity`, as is available for a finite-mean first-birth
cohort. Use `w(h)=1/(1+h)` and the same physical channel. With
`r=(1+h')/(1+h)`, the actual concavity debit is

    D_log(h,h')=r-1-log r,
    w(h)h'<=r<=2(D_log(h,h')+1).                           (T17)

For the last inequality, `2log r<=r` for all `r>0` (its maximum deficit
is checked at `r=2`). The actual logarithmic concavity formula and the
base channel count therefore give

    E[int_S^b B_log,t dt | F_S]
       <=2log(1+H_S)+2(A+c0)(b-S).                        (T18)

The source of `log(1+H)` is at most `A`; all true height-jump debits are
included. The displayed entrance assumption makes the total integral
integrable and hence supplies an ordinary class-D terminal potential.
One can instead localize by original initial components, but no globally
integrable potential is asserted from merely finite-a.s. entrance height.

The construction T4--T13 applies unchanged, with the all-time bound

    P_log,t<=2log(1+H_t)+2(A+c0)(b-t).                     (T19)

On the natural slab of Section 5 this costs only a logarithmic correction
to the original height, uniformly in the physical scale. It does not make
the correction disappear when the slab or receiver channel is changed.

## 7. Exact scale faces; no hidden global gain

### 7.1 Concatenating terminal potentials

For adjacent slabs `[a,b]` and `[b,c]`, the first terminal potential is zero
at `b`, while the second begins at

    P_new,b=E[int_b^c B_new,s ds | F_b]>=0.                 (T20)

If one concatenates their augmented heights, the artificial upward height
reset is `eta P_new,b`. For a decreasing weight the exact adverse face is

    g(H_b+eta P_new,b)-g(H_b)<=0.                          (T21)

It is a new face of the construction and is not an original height jump
paid by the native source A. T15 or T19 controls its possible size but does
not remove it. Any multiscale argument must retain the face with the same
observer and the same source/posterior weights used in its current.

### 7.2 Exponential resolvents

For fixed `ell>0`, define instead

    P^ell_t=E[int_t^b exp(-(s-t)/ell) B_s ds | F_t].        (T22)

The exact semimartingale identity is

    dP^ell_t=(P^ell_t/ell-B_t)dt+dM^ell_t.                 (T23)

For example apply the martingale representation to
`exp(-t/ell)P^ell_t+int_a^t exp(-s/ell)B_s ds`.
Consequently the augmented height source is

    A+eta P^ell_t/ell-eta B_t.                            (T24)

The positive source payment for B now comes with the adverse cost
`eta[-g'(Hbar)]K P^ell/ell`. Discarding this term would be an incorrect
source improvement. A moving-horizon potential has its own upper-end
conditional-cost face; it is not the fixed terminal identity T5.

### 7.3 What the uncentred diagonal rate does and does not prove

An uncentred receiving-height rate includes the sending-height baseline:
even an actual constant height `H=h0>0` has
`B_t=h0 w(h0) j_t(V_t)`. Thus a family of selected channels whose actual
rate stays comparable to `1/(b-t)` has an infinite uncentred terminal
cost. Such a family is easy to realize for a single full stable law by
centering a normalized annular receiving channel at its OWN current
velocity; that example is NOT a common-rho two-colour channel.

For the fixed common-centre channel T14, the factor
`<(V-z)/r>^(-d-sigma)` can instead make the unconditional rate small as
`r` decreases. No divergence assertion is made for that common channel.
This is precisely why a successful normalized observer argument must
control its actual source/posterior mass and scale faces; an abstract
`1/h` rate cannot be substituted for the full T14 rate.

## 8. Established consequence and remaining obligation

On one fixed legal slab, an actual bounded or logarithmic receiving-height
potential converts a globally paid receiver moment into a positive source
that sees the FULL native common-velocity height barrier, without a
sending-height subtraction. The new height is an explicit adapted process
on the original probability space; every future and actual receiver is
unchanged. Its finite conditional entrance cost is explicit.

The remaining mathematical obligation is to use T13 with an actual
dominated source coupling that has sufficient normalized observer mass,
while paying T21 or T24 and every true legal exit. Neither a fixed-slab
potential nor the mere boundedness in T15 resolves those obligations.

## Frozen inputs

- HSP35 v2: `../../2026-11-20-duality-contact/notes/original_singular_height_superposition_and_optional_trace_v2.md`,
  source `fe42198eb3ab21c7ab8715666a791b6ec58385e8`, audit
  `4b7feb677d0406be381122d05ae460d3480e22d3`.
- BRR36: `particle_bounded_resolvent_receiver_and_inverse_rate.md`, source
  `ccdb94ff0fec0979e51eb7a9b05972db879b187a`, audit
  `a8b6d886e2d317a744e27f431bd7a1772331534a`.
- GRC36: `particle_general_bounded_reservoir_and_near_critical_rate.md`;
  the elementary receiving identity and actual concavity argument used
  above are reproduced in Sections 1 and 6.
- JRC36: `current_joint_receiver_constrained_height_reserve.md`; used only
  for comparison of the precise receiving/carrier and source-coupling scope.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
