# Constant futures align full phase, but retain the rare-record height

Date: 2026-11-19 UTC. Author: /root/receiving.
Identifier: **CFR32**, version 1.
Status: auxiliary constant-law continuation and scoped parameter ledger.
No new original-source communication theorem or target closure is claimed.

This revisits asynchronous true records using the new LRS32 law. The
additive future gives more than the old spatial-only frozen-row
continuation: it has a structural common FULL-phase endpoint component
when the free endpoints, velocities and ages have the stated geometry.
That improvement does not remove the incoming original receiver height.

## 1. Exact asynchronous packet and actual additive future

Assume an actual joined packet of total mass \(m>0\) has genuine receipt
times \(T_i\in[s,s+\ell]\), common \((\beta,c)\), and received CENTER
phases
\[
        (X_i(T_i),C_i(T_i))=(\beta+(T_i-s)c,c).
                                                               \tag{CFR1}
\]
Each color's immutable original field is retained. Its incoming
envelope height is bounded in total by \(B_i\), and the complete
original receiver height plus old penalty was paid before the
packet was retained.

If only \(|T_0-T_1|\le\ell\) is known, keep the fixed original
free-line reference \(s\) in CFR1 and set
\(S=\max(T_0,T_1)+\ell\). The full joined packet, including \(S\),
is sampled before either fresh future. Its two genuine ages are
again in \([\ell,2\ell]\), and the formulas below use that \(S\).
This is a new receiving-born experiment, not a conditioning or
clock reset of the old continuation.

In dimension one PRM31 supplies exactly this packet for its true
common-line records. It is not an unconditional every-dimensional
record theorem: the map \((T,c)\mapsto(\beta,c)\) has only \(d+1\)
parameters, and its scalar coarea proof cannot be used in \(2d\)
dimensions when \(d>1\) without an extra initial/source parameter.
The continuation result below is valid in every dimension GIVEN
the packet CFR1.

In the displayed short-strip case choose \(S=s+2\ell\). From each
received phase use the complete additive \(q_0=\lambda/2\) stable
future, with age \(a_i=S-T_i\in[\ell,2\ell]\). Its terminal phase is
\[
 \left(\beta+(S-s)c+\int_0^{a_i}L_r\,dr,\ c+L_{a_i}\right).
                                                               \tag{CFR2}
\]
The deterministic free phase is common. The random phases are
not pathwise equal under a common noise when \(a_0\ne a_1\).
In particular replacing them by synchronous equal-age paths
would erase the genuine receipt lag.

## 2. A structural common full-phase endpoint component

The pair \((\int_0^a L_rdr,L_a)\) has the Fourier exponent
\[
 q_0c_{d,\sigma}\int_0^a|\eta+(a-r)\xi|^\sigma dr .
                                                               \tag{CFR3}
\]
After kinetic normalization by
\((x,v)=(\ell^{1+1/\sigma}\bar x,\ell^{1/\sigma}\bar v)\),
the ages lie in \([1,2]\). The exponent is uniformly comparable
on this interval to \(|(\xi,\eta)|^\sigma\), by homogeneity and
compactness of the unit sphere. Hence its Fourier transform and
all polynomial Fourier multiples are integrable, giving a smooth
density continuous in phase and age.

The density is strictly positive on a common compact phase ball.
One direct justification, sufficient for this statement, splits
off two finite even mark channels at two separated time intervals.
Their two marks map linearly and invertibly to the terminal phase.
Use bounded mark boxes away from zero and additional bounded
large marks if needed to place the solved marks in those boxes.
The remaining independent additive path has a positive bounded
event. Integrating its shifts against the positive two-mark density
gives a positive density lower bound on a fixed small phase ball.
All choices are uniform over ages in a compact subinterval of
\((0,\infty)\), here \([1,2]\).

It follows that the two normalized endpoint laws in CFR2 have a
common submeasure of mass at least
\[
                         \vartheta=\vartheta(d,\sigma,\lambda)>0
                                                               \tag{CFR4}
\]
uniformly over the packet, the absolute receiving \(c\), and the
metric used to form its envelopes. Equivalently one can take
the minimum of their two endpoint densities. Regular conditional
path laws lift this endpoint coupling to a coupling of the complete
actual futures. Its marginals remain the original additive laws.

This is a coupling of full unconditioned futures followed by a
dominated endpoint retention. A source inequality is not assigned
to a bridge conditioned on the retained endpoint.

For each color use LRS32 with its honest source-domain exit and
the original same-field envelope. Its total stopped height bound is
\[
             B'_i\le2B_i+4mA_i\ell
                             +m(4\overline K\ell)^{2/\sigma},
                                                               \tag{CFR5}
\]
where \(\overline K\) is the fixed metric coefficient on the
actual future strip. Its literal exit values and all original
curvature/receiving gaps stay in that source calculation.
Removing source exits of masses \(e_i\) and terminal heights
above \(H\) leaves exact common terminal CENTER phase mass at least
\[
             \vartheta m-e_0-e_1-(B'_0+B'_1)/H .       \tag{CFR6}
\]
The metric focused at \(S\) then controls the original contact
differences by \(2\sqrt{2\delta H}\) in position and
\(2\sqrt{H/b}\) in velocity. Common center phase is not a claim
that the two original contacts already coincide.

## 3. The complete inverse-lag certificate

For a scalar PRM packet from two fixed distinct spatial anchors,
the prequiet remote-speed channel has speed \(C\), mass
\[
                 m\asymp T C^{-\sigma},
\]
and genuine lag of order \(C^{-1}\). The initial source stage
has a budget of order \(AT\). Thus its displayed receiver
certificate remains
\[
                          B_i/m\lesssim C^\sigma.     \tag{CFR7}
\]
ARH32 proves this growth is actually attained by one fixed
constant-row, smooth, full-source family; it is not only a
formal loss in Markov's inequality. ARH lacks the complementary
native relation, so it remains only a generic-source calibration.

A packet-dependent focus \(S\) for the fresh future requires an
explicit entrance check. It can be supplied here using UGL before
the records. Fix the desired post-record parameters
\((\delta_{\rm post},b_{\rm post})\), and a pre-record focus \(F_0\).
All possible \(S\) lie in one prescribed bounded strip. Choose
\[
 \delta_{\rm pre}\le\delta_{\rm post}/2,\qquad
 b_{\rm pre}\ge b_{\rm post}
              +\sup_S|F_0-S|^2/\delta_{\rm post}.
\]
For every old contact offset \(a=x-y-(t-F_0)(c-v)\),
\(d=c-v\), the new penalty is bounded by
\[
 \frac{|a+(F_0-S)d|^2}{2\delta_{\rm post}}
                      +b_{\rm post}|d|^2
 \le\frac{|a|^2}{2\delta_{\rm pre}}+b_{\rm pre}|d|^2 .
\]
Hence the same literal old receiver provides the new envelope
entrance bound \(B_i\). UGL's pre-record source bound is independent
of these fixed metric derivatives, and the original anchor remains
a zero-penalty competitor. Each fresh post-record metric is fixed
after the joined packet is known and before its future is sampled.
No old-law source is being transferred to it.

For the native sharp comparison the currently available sufficient
height cap has order \(H\gtrsim C^\sigma\), and the first-order
modulus comparison asks for \(L>2H+O(1)\). A focused metric
forcing original contact distance at most \(e^{-L}\) may be taken
with scales
\[
                 b\gtrsim H e^{2L},\qquad
                 \delta\lesssim H^{-1}e^{-2(1+\sigma)L}.
                                                               \tag{CFR8}
\]
On a short post-record strip of length \(\ell\), its coefficient
is
\[
 \overline A_Q\lesssim b+\ell^2/\delta.
\]
When \(\ell\lesssim e^{-\sigma L}\), balanced choices in CFR8
make \(\overline A_Q\lesssim H e^{2L}\). The bounded-height
version of LRS then has source debit per packet at most a
constant times
\[
 \overline A_Q^{\sigma/2}H^{1-\sigma/2}\ell
                   \lesssim H e^{\sigma L}\ell.      \tag{CFR9}
\]
The uncapped estimate CFR5 gives the same sufficient scale:
its nonlinear extra term divided by \(H\) is of order
\(e^{2L}\ell^{2/\sigma}\).

Accordingly the present source certificate is made small by
\(\ell\ll e^{-\sigma L}\), whereas the actual remote record
geometry needs \(\ell\gtrsim C^{-1}\). Together with the
available \(H\gtrsim C^\sigma\) and \(L>2H+O(1)\), these
requirements do not have a large-\(C\) sharpening regime.
This is a conflict of the displayed sufficient native
certificates. It is not an impossibility theorem for all
source-sensitive uses of actual complementary fields.

Exact terminal full-phase alignment has therefore removed a
density/endpoint issue, but not the incoming original height
or its competition with the true receipt lag.

## 4. Two actual records and stronger reseeding are not free repairs

RCS32 already gives an all-dimensional two-reserved-jump schedule
whose ADDITIVE reference endpoint packets are identical. In its
unit-spatial-gap scaling the common mass is
\(m_h\asymp h^{2+2\sigma}\), with both actual large marks retained.
For a literal constant law, the reference statement applies
directly; no coefficient-relative-entropy step is necessary.
The generic total source bound \(O(h)\), however, does not
become \(O(m_hh)\) merely because both records were reserved.
Its full conditional entrance and any subsequent source costs
must still be normalized by the actual retained cohort.

This observation does not claim that the crude \(O(h)/m_h\)
bound is sharp for every two-jump channel. The second reserved
schedule can contain additional independence, and an improved
height estimate would have to use that independence or the
native complementary/off-contact equation explicitly.

One might instead restart a stronger metric at a literal ORIGINAL
receiver, whose new zero-penalty entrance is indeed paid. That
changes the geometric birth from the received center to its old
contact receiver. The latter's position is the contact position.
A density or common-label statement for the center cannot be
assigned to this pushforward without a proved contact-image
argument. PRM's exact old-offset errors and actual time lag
remain; replacing the metric after receipt does not erase them.

The velocity-only envelope of NSE keeps original and carrier
positions equal and has a separate actual relaxed-winner source
construction. Its physical drift is the selected winner, not
its noise center. Reading NSE does not justify replacing that
drift by the center or importing an additive future density.
It can be considered as a different pre-record mechanism, but
its subsequent actual continuation still needs its own source
and lag ledger.

## 5. Provenance and next substantive action

Complete sources inspected for this check:

- LRS32, receiving_constant_lower_row_contact_source.md,
  83d0d9c242c1f88cb2d42d2ff8632b2f689086c8.
- PRM31 v2, ../../2026-11-18-late-continuation/notes/communication_compatible_center_first_record_budget.md,
  ac2aca0e6498f2f6b51f8ab2f83a818033e9d80f.
- RFP32, receiving_rare_records_frozen_continuation_ledger.md,
  282e8d17553d4456b897b92004ac8cc193740035.
- ARH32, receiving_actual_rare_height_lag_sharpness.md,
  01eab7646c32e8016d78ee792ae05577a0936255.
- RCS32, native_reserved_channel_relative_comparison.md,
  baf3fe1648d5ad71e5ab628e453aa08c0e0e0e7a.
- NSE, ../../2026-11-04-window/core_native_brownian_center_envelope_law.md,
  15ac751466206b6d6582058b09d1e3eaa28de537.

The new all-order constant continuation gives CFR4--6 directly.
Its use does not close the archived inverse-lag/height competition.
The next substantive route is the off-contact original PDE:
whether finite-height native recoveries must propagate beyond
their separate contact images, with OTM32 providing actual-time
alignment. No further generic rare-event normalization is
silently substituted for that obligation here.
