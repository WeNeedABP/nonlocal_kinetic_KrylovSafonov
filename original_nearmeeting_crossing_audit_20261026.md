# Full separate audit of the original near-meeting crossing comparison

Date: 2026-10-26. Reviewer: `/root/fresh_target_attack`.
Candidate: `original_nearmeeting_crossing_20261026.md`, frozen Git blob
`3bd74faf7845296b431922abec7af44edb8de224`.
Verdict: **NO_GAP_FOUND** for ONC1--6 with the actual-law and classical-test
interfaces explicitly retained by the candidate.

This is a complete written review of the candidate, rather than a review
of its summary. I read the complete frozen RCS and OCG sources identified
in ONC, and re-read ACF and SPR. My earlier separate audits of ACF and SPR
are available in their audit files. I did not independently reconstruct
the entire SCI existence/essential-norm interface or RLM likelihood proof;
those are imported in precisely the scope stated by RCS and ONC. The
author communicated the proposed mass-sensitive mechanism before this
review, so this is a separate-sampler review with shared motivation, not
a blind-context review or a formal verification.

## 1. Original-law event and strict margins

RCS samples its uniform clock independently under the reference original
pair law. The compatible preliminary likelihood obeys
`E_P R_l^2 <= A_l <= C l^(-p)`. Its entire geometric good event, which has
probability at least 3/4 under the controlled law, has the stronger OCG
velocity bounds `2/3+3/1024` and `1/2+1/1024`. Both are below 11/16.
OCG's choice `r_0<=1/520` gives `T_star=65r_0<=1/8`, so

    1/2+(2/3+3/1024) T_star < 5/8.

The shifted RCS stages preserve those global bounds. Thus the good event
is contained in the stated physical-state event F_l(A), with no need to
retain a likelihood cap or tag flags. Cauchy--Schwarz consequently gives
`m_l >= 9/(16 A_l) >= c_0 l^p`. No inference from the controlled source
energy to the original source energy is made: subsequent sources are
the independent original pair itself.

## 2. Conditional short survival and baseline success

At a fixed launch clock r, F_l(r) is measurable from source history up to
r. The split at velocity increment 1/32 and conditional compensated
martingale maximal inequality give a failure probability at most
`C d_l = C l`, uniformly in that history. On the complementary event,
velocity magnitude is at most `11/16+1/32=23/32<3/4`.
The spatial displacement over `d_l<=1/8` is less than 1/8 from a point
of magnitude at most 5/8, so a spatial exit cannot occur either. The
same reasoning at a hypothetical first exit includes its jump and
does not assume survival in advance.

Integrating conditionally over F_l(r) and then the independent uniform
clock yields `(1-C_1 l)m_l`, not the weaker `m_l-C_1 l`.
The entire common additive field is independent of this source event,
and hence its good-event probability multiplies this lower bound.
For small structural l_0, the resulting success mass is at least
`(3/4)(3/4)m_l=9m_l/16`.

The velocity interval constants also check:

    7/8 - 1/64 - 3/4 = 7/64 = c,
    15/16 + 1/64 = 61/64 < 1.

The probe needs the equation's interior velocity domain, not the
smaller source velocity stop at 3/4. Its spatial displacement on the
successful short segment stays within the stated available spatial
margin. Initial separation at most l and the target speed bound suffice
for a crossing by l/c; maintained source proximity is unnecessary here.

## 3. Coarea with a restricted launch set

For each fixed complete source realization and good complete additive
field, the maps `A_i(t)` in ACF are bi-Lipschitz on the alive source
interval, with derivative bounds c and C. Restricting the launch
integral to F_l(r), its appropriate orientation, and successful probes
only decreases the nonnegative integral. The same coarea bound therefore
applies to the SQUARE of the target receiving difference.

The receiving mark is u, but the actual common-field velocity is
`u+Z_t`, both at launch and at crossing. Fixing u before applying coarea,
then integrating u and translating by Z_t, retains a uniformly bounded
receiving density. This is the exact sampling law whose squared
difference is controlled by the target source's original Gamma.
No velocity is inserted at the crossing after the path is sampled.

For optional stopping, one uses the natural additive history and the
independent source histories (or fixed complete source paths). The
complete future additive field is exposed only in the separate
deterministic coarea calculation. These are compatible calculations of
the same joint law, not an anticipative optional-stopping argument.

## 4. Mass-sensitive original solution budgets

The original gap and square identities give the bounds in ONC4.1 at
the common source stop. In particular the source square drift is
`2g b+Gamma`, so its integral is bounded by delta plus `2 eta T_star`,
which is at most 3 delta. The analogous estimate holds for 1-g.

For the high-source running gap Y_1, the usual nonnegative
supermartingale obtained by adding the remaining source allowance gives
`P(Y_1>a)<=min(1,delta/a)`. Therefore

    E Y_1^2 <= integral_0^1 2a min(1,delta/a) da
              = 2delta-delta^2 <= 2delta.

At launch, the original own-source value has expectation at most delta
under the independent uniform clock; restricting it to F_l cannot
increase this. The squared receiving error has expectation at most
`C delta/H_*`. Cauchy--Schwarz against a launch set of mass at most m_l
then gives `C sqrt(m_l delta/H_*)`.

At crossing, the squared receiving coarea estimate has the same
`C delta/H_*` bound. The success set has mass at most m_l, so its first
moment gains the same factor sqrt(m_l). Finally
`E[1_S Y_1]<=sqrt(m_l E Y_1^2)<=sqrt(2m_l delta)`.
These estimates prove the lower crossing payoff ONC4.3 without a
logarithmic maximal-gap loss and without conditioning the original
martingale identities on success.

## 5. Residual comparison and polynomial rate dependence

SPR's independent no-proposal event on the deterministic RELATIVE age
interval `[0,l/c]` is independent of F_l(r), the source pair, the mark,
and the complete additive field. On that event the full original probe
and the baseline probe coincide through their stop. Applied to the
nonnegative stopped value and the launch indicator, this gives the
factor `exp(R_res l/c)` exactly as in ONC5.1. The source allowance is
`eta(l/c)` times launch probability, hence at most `eta(l/c)m_l`.
All source energy budgets continue to be those of the full original K.

Choosing `l=min(l_0,c/(1+R_res))` bounds this factor by e. After absorbing
the source term for small structural delta, division by positive m_l
reduces the comparison to `1/2 <= C sqrt(z)+e z`, where
`z=delta/m_l`. For larger delta, `m_l<=1` gives the same conclusion
after reducing the structural constant. Hence `delta>=c_2 m_l`.
Since `l >= min(l_0,c)/(1+R_res)`, the original near-meeting lower bound
then yields `delta>=c_4(1+R_res)^(-p)`.

## 6. Scope retained

The result is a genuine improvement of the finite-total-residual
comparison. It does not establish a common-field crossing identity for
state-dependent infinite activity. Its source paths keep all original
noise, but the probe comparison still suppresses a finite residual
proposal clock.

The cutoff discussion correctly retains both the structural exponent
comparison and the nonuniform classical derivative constant. In
particular, merely knowing that a consistency error tends to zero and
that the finite-rate threshold is a positive power of the cutoff is
not enough to close the unrestricted estimate. Even a favorable formal
power comparison would require the initial near-extremal deficit and
the nonuniform derivative coefficient to be controlled in the same
parameter choice. No such uniform claim is made here.

No repair is requested for the frozen candidate.
