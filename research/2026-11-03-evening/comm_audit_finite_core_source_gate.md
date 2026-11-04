# Independent audit of finite-core sign control and the raw source gate

Date: 2026-11-04. Auditor: `/root/communication2`.

Audited FCS: `defect_finite_core_sign_control_source_gate.md`, exact
Git blob **`2a9c626655b5929c81a4107d760de85779d94f20`**.
The complete source was read. Its exact JMT, SOC and AHB interfaces
were also read, with JMT independently reconstructed in
`comm_audit_common_profile_jensen_transfer.md`, frozen
`ae0827e99b98c885840e6504752f318a0c9b0bb1`.

Verdict: **NO_GAP_FOUND within the stated all-source classical/jump-
formula and range-envelope assumptions.** Both that interface and
the positive core work on the constructed law remain substantive
premises for an application to the sharp family.

## 1. Actual finite-rate law and exact sign algebra

For fixed r, the constructed multiplier is the full additive
baseline l=lambda/2 plus a nonnegative Borel remainder at most
u-l=Lambda on {|w|>r}. This mark set has finite stable measure.
The literal finite-proposal recursion therefore constructs the
tagwise law from the prescribed initial data. Every proposal is a
finite jump even when the tail has infinite first absolute moment.
Symmetry cancels the finite truncation correction, and all row
bounds are structural and independent of r.

Write D=e_I delta_w^2 U. Where D>=0 outside the core, k-a_I^r
is at least lambda/2. Where D<0, k-a_I^r is at most -lambda/2.
Including the one-half centered-generator convention gives exactly

\[
 a_r^I\ge(\lambda/4)\int_{|w|>r}|\delta_w^2U|\nu(dw).
\]

Subtracting the common ORIGINAL all-source equation at the SAME
current source yields the drift
e_I h+R_r^I-a_r^I. This is not an old-phase/new-phase comparison.
On the core, l-k is negative, so

\[
 (R_r^I)_+\le\tfrac12(\Lambda-l)
                   \int_{|w|\le r}(e_I\delta_w^2U)_-\nu(dw).
\]

All receiving values and the original coefficient in this identity
are evaluated at the constructed law's current source. The classical
small-core formula and the global tail integrability are explicitly
required in FCS1; they are not deduced from continuity of a limiting
profile.

## 2. Bootstrap of the decreasing clock

Put b=e_I h+R_r^I. The increasing clocks have densities
B'=b_+ and C'=a_r^I+b_-. The path identity is

\[
                         Y=Y_0+N+B-C.
\]

At bounded compact/drift localizations the jump martingale can be
stopped legitimately. For a classical profile with the stated growth,
small receiving increments have the local quadratic bound and large
receiving increments have the assumed full-tail integrability.
Alternatively a martingale localization may be appended. The range
envelope bounds |Y| by 1+O_* at every stopping time.

The expected stopped identity consequently gives

\[
 E C_\tau=E Y_0+E B_\tau-E Y_\tau
                        \le2b_\alpha+H_r.
\]

No expectation of C_T is assumed here. The positive clock B_T is
integrable by the premise H_r<infinity. The actual phase process
is conservative. If C exploded before T on a positive-probability
event, the successive clock localizations would make C_tau tend
to infinity on that event, contradicting the uniform expectation
bound and Fatou. Thus the localizations reach T and
E C_T<=2b_alpha+H_r.

The unlocalized martingale is then uniformly integrable: for every
bounded stopping time its absolute value is dominated by an
integrable multiple of 1+O_*+B_T+C_T. This proves the global source
budget without circularly assuming it. In particular

\[
 E\int_0^T|TU+L_{a_I^r}U|dt
      \le E(B_T+C_T)\le2b_\alpha+2H_r.
\]

The coarse absolute-curvature bound follows from the same decreasing
clock and its pointwise lambda/4 domination. The negative part of b
is correctly included in C; it is not charged again as an adverse
absolute core error. No second moment of H_r is used.

## 3. Raw-profile Jensen and stopped fidelity

Phase conditioning of the finite remainder gives one common row
with exactly the same UNCOLORED one-time marginals, by the finite-
rate Duhamel/Gronwall argument. It preserves the initial joint
(I,Z_0) law, while later tagwise marginals may change.

The same deterministic raw classical U has the conditional drift
identity under this phase averaging. It can be justified first on
compact sources and symmetric mark truncations, then by the
explicit local regularity and true tail assumptions. The now proved
integrable total drift gives the global Jensen estimate. Thus the
common law pays the SAME first absolute raw-source budget.

The range/UI envelope is independently available on this new law
because it is one of the actual upper-stable laws included in FCS2.
It is not transferred as a pathwise maximum from the old law merely
using one-time marginals. The resulting raw martingale is class D
after subtracting its integrable drift. Multiplication by the
immutable initial tag sign is therefore valid at every bounded
stopping time.

Finally, clip(Y)=|clip(U)-I| and clip(Y)<=Y+dist(U,[0,1]). The
stopped raw linear identity and the NEW-law range envelope give

\[
 E_{P^r}|\operatorname{clip}U(\rho,Z_\rho)-I|
                         \le C(b_\alpha+H_r).
\]

This correctly avoids the square-root energy loss of the general
smooth-clipping option in JMT. It does not transfer a singular
clipping source and does not use a full-path likelihood estimate.

## 4. Communication and the remaining scale comparison

The common row is still an additive baseline plus a nonnegative
remainder with rate M_r=C Lambda r^(-sigma). SOC's compact-anchor
component therefore applies to the common law at a fixed positive
terminal time. For balanced tags, any common bounded terminal test,
including clip U(T,.), has loss at least

\[
 c(1+M_r)^{-2(1+\sigma)}
                          \ge c' r^{2\sigma(1+\sigma)}.
\]

Combining this with the reconstructed upper bound proves FCS18.
The stated sufficient exclusion criterion compares the actual
positive core response and alpha to this same vanishing lower
scale. Sending r to zero at fixed alpha supplies no such comparison.

The Hessian estimate in FCS20 is the elementary bound
|delta_w^2U|<=|w|^2 sup_(|xi|<=1)||D_v^2U(v+xi)||, integrated on
|w|<=r. Its expected bound must hold on the constructed laws, as
FCS states. The small-alpha Holder modulus does not provide that
premise.

## Scope retained

The result is a precise conditional reduction: a legitimate common
all-source classical or extended-generator identity, a true global
range/UI envelope, and a sufficiently small new-law positive core
response would close this route. An original finite-domain classical
field needs its actual stopping and exterior ledger; an ancient
continuous MRP limit needs a separately justified core formula.
Neither stage can be substituted automatically. The theorem does
not pay the positive core response and does not resolve the
unrestricted target.
