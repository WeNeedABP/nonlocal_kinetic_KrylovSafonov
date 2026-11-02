# Independent audit of the universal weighted source clock

Date: 2026-11-02. Auditor: /root/rank_source.
Source: `root_weighted_source_clock_power.md`, WSC1--5.
Verdict: NO_GAP_FOUND in the stated bounded-jump, bounded-bracket,
buffered PTC/FTC and weighted-moment scope. This audit does not extend
the estimate to a linear age rate or an unweighted rank clock.

The product formula WSC4 has the correct sign and no jump correction:
D is continuous and absolutely continuous, while G_e(D) has finite
variation and derivative g_e(D)W. The relative martingale and its
bounded predictable transform have uniformly bounded jumps and
bracket densities. Their conditional finite moments pay WSC5 at an
arbitrary post-source stopping base without a Markov assumption.
Conditional Fatou only uses the contribution of finitely many
transverse zeros, so the upper clock bound does not conceal a
tangential-tube identification. The meeting-jump exclusion uses the
actual predictable compensator and the nonatomic independent-partner
spatial law; it is not a graph trace at meetings.

For WSC7, Holder with r=beta/(beta-eta) gives the spatial exponent
beta(1-1/r)=eta and consumes precisely the ordinary velocity moment
3r displayed in WSC2. On a dyadic velocity bin of size 2^j, replacing
the weight (1+|v|) by (1+|v|)^3 costs 2^(-2j). The resulting geometric
series in WSC8 converges because eta<1. Thus each independent partner
pays one h^eta factor even though the crossing radius contains its
unbounded pre-source velocity.

The replicated-partner step retains one actual first-particle source
mark. Conditional on the complete first path, the partners are
independent; after revealing the post-source joint past, independence
of their futures is unnecessary. Cauchy--Schwarz for the future bin
and Holder for the product of weighted clocks, with exponent 2p,
give WSC10. The pre-source cones may be pulled outside those
conditional expectations because positivity of each clock on that
bin implies its cone. The bounded first incoming velocity and bounded
true source mark are absorbed into the fixed cone constant. Only
after the future estimate has been obtained under the original law
is the actual source compensated. The deterministic-time partner
states then have the product of their original laws, and the bound
is uniform in the first position. This chronology is sound for
history-dependent predictable rows.

Choosing the arbitrarily available future-tail power N>p eta makes
the final dyadic sum finite. Tonelli at p=1 gives the recent-source
weighted-pressure bound with the same exponent. No unweighted count,
CIE estimate, independent resampling of the source mark, or receiving
ordinary graph value is used in the proof.

The stated limitation is essential: h^eta/h diverges for eta<1.
Consequently WSC by itself cannot remove the pressure contribution
in a source differentiation or in the hidden Minty tangency defect.
