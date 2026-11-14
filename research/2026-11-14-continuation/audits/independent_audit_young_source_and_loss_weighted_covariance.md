# Independent audit of young-source cost and loss-weighted covariance

Date: 2026-11-14 UTC. Reviewer: /root/independent_route.
Verdict: **PASS in the unchanged conservative native-law scope.**

Audited file:

- notes/young_source_reaction_budget_and_risk_weighted_posterior_spread.md,
  YRS v1, exact blob **35035b6e14077793112b1d2b518ef18bf0f5a2cc**.

The complete file was read against the exact IRA source windows,
KLP/KLP-C, and the full reference-kernel reaction bound. No
mathematical correction is requested.

## 1. Young-source integral

The bound K_a(y)<=C|y|^(-d) gives
int K_a(y)|y||grad k(v+y)|dy<=C uniformly in v,a, by the
integrable local power |y|^(1-d) and the global L1 norm of grad k.
All reference ages and tails are retained.

Since h_b<=tau^(sigma/(sigma+1)), every young term is bounded by
the complete reference integral on the larger event
t-S<tau^(sigma/(sigma+1)). Tonelli over the TRUE source birth
coordinate gives int M_t{t-S<d}dt<=d B_*, including atomic birth
times. Changing T to t=T-tau at fixed tau then yields exactly
the integrable power tau^(sigma/(sigma+1)-1). This proves YRS8
with its stated constant and no hidden inverse source-age factor.

The comment about a mass-decreasing exit convention is used only
for this elementary mass bound. The posterior covariance part
retains KLP's conservative native continuation; the note does
not justify a new future-survival conditioning there.

## 2. The squared-loss posterior

After fixing f, reference age b, Gaussian latent, a genuine old
source cohort, and immutable color, the KC6 likelihood and source
age hypotheses hold unchanged. Every color's covariance has the
same full block lower bound.

Multiplication by (i-u(f))^2 only changes that color's positive
weight. Mixing over genuine source times and then reference/Gaussian
latents preserves the covariance lower bounds by total covariance.
All moments are finite by the exact IRA moment estimate, and the
zero old-loss-mass case is trivial.

Crucially, YRS10 retains the reference-age distribution of the OLD
SQUARED-LOSS measure. It does not replace this with the ordinary
posterior's age distribution. The unnormalized YRS11 follows for
every center from the variance lower bound, without division by
a small risk. The reversed color weights in YRS12 are exact:
p_0 u^2 and p_1(1-u)^2 normalize to u and 1-u.

## 3. Native birth gap

The inherited first-birth window ends at b<T_-. With
Delta=T_--b and delta_0 as in YRS13, tau<=delta_0 implies

    T-tau-S>=Delta/2>=tau^(sigma/(sigma+1))>=h_B.

Thus no young source remains on that whole fine strip. The full
loss-weighted covariance assertion follows for the unchanged IRA
experiment without refitting its posterior or exposing birth time.

The note correctly does not turn this covariance into a sign for
the terminal reaction or a field receiving trace.

## Provenance

The reviewer developed the earlier genuine-receiver method and
audited KLP/KLP-C. The young-source integral and exact reversed
loss weights were derived by the YRS author and independently
reconstructed here after reading the saved note.
