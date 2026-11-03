# Independent audit of hyperplanes, arrival clocks and the classical trace test

Date: 3 November 2026. Author: /root. Verdict: NO_GAP_FOUND in the
precise auxiliary scopes below. No full-target resolution is certified.

## Exact sources read completely

- HPT, `pairing_holder_velocity_hyperplanes.md`,
  `d6efbd6a9bbecc1def2a6939d85848e85359bce6`.
- RAF, `communication_reset_arrival_clock_frostman.md`,
  `c83be7ea2a293b1db5e9fe4c6289d1276388df97`.
- CPR, `alternative_classical_profile_short_age_receiver_obstruction.md`,
  `85eb78f99ebfbaadf4c9923e165757b68394f6e0`.

BGS, corrected HPG, PTC, RTC, RSC and WRC were already read in this
run. Their actual-law hypotheses and source conventions are retained.

## HPT: one scalar constraint needs the transverse payment

For a fixed normal e, the full graph used for straightening freezes
the unconstrained terminal components at the actual incoming V_S.
Thus no unbounded incoming-velocity term enters the error. On the
actual maximal event its transverse error is at most M delta^(1/sigma).
Since A-I is O(delta L), scalar PTC sees the normalized tube radius

    C[r delta^(-1/sigma)+M delta L].

The original complementary maximal probability is at most C M^(-sigma).
Balancing gives the stated exponent beta sigma/(beta+sigma). I also
checked the optimized Holder tube exponent algebra: it is

    beta sigma[gamma(1+sigma)-1]
       /[gamma(beta+sigma+sigma^2)].

For variable normals, freezing at C=X_S+delta V_S is predictable
after the incoming history. The terminal bounded-velocity restriction
is an event, not a killing or changed law. Its extra error is bounded
by R H_n(M delta^(1+1/sigma))^gamma, exactly as stated. The choices
1-gamma<a<sigma gamma, delta=epsilon^a and M=epsilon^(-m) make
all three normalized errors and the maximal tail vanish. The two
displayed bounds on m also imply the normal remains safely away
from zero before normalization.

At the critical exponent, delta^(1+1/sigma)=epsilon. The slowly
increasing M diagonal simultaneously pays M omega_b(epsilon),
M^gamma omega_n(C M epsilon) and M^(-sigma). Corrected HPG supplies
the required concave-modulus extensions on restricted pieces; no
Holder exponent above one is incorrectly treated as a metric.

The conclusion is a true hyperplane extension of BGS. It is still
conditional on regular normal/offset pieces. Measurable conditional
hyperplanes from a rank-degenerate tensor need not have such pieces.
The time-occupation consequence requires only measurable time
dependence and the stated spatial regularity almost everywhere.

## RAF: conditional clock regularity without a time-density assertion

Pathwise monotone coarea disintegrates the actual endpoint measure
into the bounded weight exp(-lambda tau_y)/V_tau_y of a no-source
hitting-time law. The exceptional inverse-derivative positions are
Lebesgue null. RTC's common spatial density lower bound pays the
normalization on its interior interval.

Cone speed at most 2b and distance at least a h/4 give the actual
lower bound tau_y>=a h/(8b). If tau_y is in [t,t+delta], then the
PREFIX position X_(s+t) lies in [y-2b delta,y]. The no-source prefix
likelihood, rather than an unproved concentration theorem for the
noneven residual, transfers original spatial PTC to this event.
Large intervals are paid by probability one. Rational intervals and
monotone approximation give one common full spatial-measure set
where the Frostman bound holds for all intervals.

The true reset velocity factors independently with density g0, so
conditioning on that POSTvelocity does not alter the conditional
clock. Two Frostman clock laws may nevertheless be mutually singular.
Neither a time density nor a common clock component follows.

## CPR: the inverse-age cost is genuinely a classical-state effect

For the fixed constant stable row, the prescribed F_h is a smooth
compact terminal state function. Its semigroup profile is bounded,
classical and a martingale in the enlarged marked filtration, since
the future physical Levy increments are fresh. It does not inspect
the artificial B/C colors or their past.

The exponential small-jump bound is valid for every sigma in (0,2):
theta=(3/q)log(1/h), delta<q/6 gives h psi(theta)->0. With at most
one larger jump and small-jump supremum at most q, the final low
velocity forces the mark to have size at most 1/10, so the normalized
position cannot enter (1/4,3/4). Thus terminal error is O(h^2), and
independence of the small and large components pays E[N_B F_h] by
the same order.

One positive B jump followed by one negative C jump, at the stated
separated time windows, has probability comparable to h^2 and places
the terminal state strictly inside the plateau. The time difference
lies in [3h/8,5h/8], leaving a fixed margin from [h/3,2h/3]. Small
velocity/position errors preserve this margin. At the actual C POST
state a fresh original stable maximal estimate gives M_tau>=1/2;
that bound uses no later survival flag. The PREage is at least
exp(-1)/h, yielding receiving trace at least c h. The optional true
POST identity and E[N_B F_h]=O(h^2) give the matching upper bound.

For the genuine uniform-ball receiver, the C mark has a fixed positive
weight. The sum of preceding small-mark weights has expectation
2 c_R delta h, independently of the large-jump event. Requiring this
sum below one retains the C mark in the real receiving cap. The exact
receiving-ball cancellation therefore also gives the claimed lower
bound for the nonnegative predictor trace. The same cap and optional
identity pay its upper bound. The TIME integral remains O(h^2).

The restrictions T=h, point initial phase, h-dependent terminal
derivatives and absence of normalized balanced two-anchor amplitude
are essential. This improves the old history-martingale diagnostic,
but does not refute a positive-age profile-sensitive interface or
the target estimate.
