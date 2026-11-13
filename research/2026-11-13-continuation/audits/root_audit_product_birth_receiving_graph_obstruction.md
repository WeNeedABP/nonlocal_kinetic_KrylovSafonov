# Root audit: product-birth receiving form and raw multiplication calibration

Date: 2026-11-13 UTC. Auditor: /root.
Candidate: PBC v1, exact blob 557d43ccc4135447364fda7a07febcf1c42fc637.
Source: notes/product_birth_receiving_form_and_raw_polynomial_graph_obstruction.md.
Verdict: **NO_GAP_FOUND for the stated generic polynomial graph obstruction.**
This is neither a native optimal-regression example nor a target counterexample.

## 1. Literal receiving measure

At the constant original row q=1 and actual product velocity receiver
r0(v)=c0<v>^(-1-sigma), the weighted endpoint law is eta_g=r0g/a0
and Q(v,w)=g(v+w)/g(v). Multiplying these two factors cancels
exactly the incoming g. Changing variables y=v+w gives PBC1 with
j(w)=1_(|w|>1)|w|^(-1-sigma).

Both r0 and j have integrable tails. For large |y|, partition the
v integral into |v|>=|y|/2 and its complement. On the first piece
bound r0(v) by C r0(y), and on the second bound j(y-v) by C r0(y).
The other factor has a finite integral. Compact y are harmless.
For a lower bound, use bounded v when y is large, and one fixed
far w annulus when y is bounded. This proves r0*j comparable to r0
with degree-independent constants. Thus the retained receiving
form is comparable to the ordinary L2(eta_g) norm on all polynomials.

## 2. Moment and small-energy checks

For g=exp(-<v>^beta), beta in (0,1), the ratio of the large-v density
to (c0/a0)|v|^(-m)exp(-|v|^beta) tends to one. The part on every
fixed compact interval is negligible for high moments. The
substitution u=|v|^beta therefore gives the displayed gamma
asymptotic, including its constant. Stirling's formula then gives

    M_(2N+2)/M_(2N) ~ (2N/beta)^(2/beta),
    M_(2N-2)/M_(2N) ~ (2N/beta)^(-2/beta).

For |w|<=1, Q is uniformly bounded. The mean-value bound for v^N
and the finite stable small second moment give PBC6. To check
the unit shift, choose 1<a<1/beta. Above N^a its relative effect
is at most exp(2N^(1-a))=1+o(1). Below N^a, the integral is at most
(N^a+1)^(2N-2), whereas the gamma moment has leading logarithm
(2N/beta)log N+O(N). The former is negligible because a<1/beta.
Hence the small-energy ratio is bounded by C N^(2-2/beta), tending
to zero.

The receiving ratio stays bounded, while the multiplication ratio
diverges. This disproves precisely the generic inequality PBC8.

## 3. Scope

The calculation freezes the auxiliary Y and tests arbitrary monomials.
It does not assert that those monomials are least-squares predictors
of an actual bounded label in the SPC-G experiment. In particular,
it does not remove the score from the RGT pairing. Bounds using
the actual score, normal equations, source labels, or degree gains
remain untested by this example.

The original kinetic Hölder target is unchanged and unresolved.
