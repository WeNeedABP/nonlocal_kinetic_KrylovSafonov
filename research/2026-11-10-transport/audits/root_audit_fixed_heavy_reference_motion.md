# Independent audit of fixed heavy Student reference motion

Date: 2026-11-10 UTC. Reviewer: /root.
Verdict: **NO_GAP_FOUND for the homogeneous reference-motion theorem.**

Exact source reviewed:
../notes/fixed_heavy_student_reference_motion_on_natural_ballistic_mixture.md,
Git blob ac8b718cba3b10c30a065b11cb26356039796d72 (HSR v2).
Its v1, 06157729cb4c5b732b255386b400ba621c120b36, was read in full.
The v2 correction distinguishes the birth-moment exponent from the
independently chosen reference-tail exponent; all substantive formulas
are unchanged.

This audit checks the actual natural-Doob ordinary/recent mixture.
It does not extend the assertion to a pure recent population or to
a fast ground-state transform.

## 1. Restriction at the original birth and the moment margin

The fixed common indicator |X_birth|<=R is a restriction of the
original finite colored measures, made before any native limit.
BPS3 gives a uniform birth moment with exponent
beta_b in (0,min(1,sigma)) and a fixed lower mass for each color.
It therefore allows one R retaining a fixed mass of both colors
on every original birth-time fiber. The restriction is independent
of the product velocity receiver and does not change any future
transition law or original exit record. Nonnegative native path
work decreases. A common fixed normalization, if used, has a
bounded cost. No source age is divided out.

For m=d+sigma>1, the exact natural-Doob likelihood has an endpoint
factor g(V_t), with sup_v |v|^m g(v)<infinity, a fixed initial
normalizer, and a uniformly bounded upper exponential factor.
This proves the actual m moment of V_t without asserting such a
moment for the original stable process. The fixed birth restriction
then gives the m moment of X_t by Jensen in the time integral.

The reference exponent p_0=d+beta, 0<beta<sigma, satisfies
1<p_0<m. Holder with exponents m/p_0 and m/(m-p_0), and all moments
of the actual constant-rate reset count, therefore pays
(1+N/a)<X+tau V>^{p_0} and (1+N/a)<V>^{p_0}.
No independence of count and state is needed. Since
W_h<=1+N/a, the resulting moment is uniform in h for Xi_h.
The strict margin p_0<m is essential; the same argument would
not prove an endpoint m moment after the count insertion.

## 2. Full large marks

Writing m=d+sigma, the large-mark integrand is, up to fixed
constants,
g(v)^{-1}|w|^{p_0-m}g(v+w).
For R=|v|>=4, the region 1<|w|<=R/2 has uniformly bounded
ground-state ratio and a radial integral bounded by C<R>^{p_0}.
On |w|>R/2, p_0-m<0 gives an upper bound
C R^m R^{p_0-m} integral g=C R^{p_0}.
For bounded v the tail integrability condition is
p_0<d+2sigma, which follows from the chosen stricter condition.
This reconstructs HSR10 without cutting away any physical tail.

The small-mark even and odd bounds follow from original increment
evenness and the bounded logarithmic derivatives of the natural
Student g. In particular the odd first-difference action is present;
it is integrable after its extra |w| factor and is not discarded
as if the transformed row were even.

## 3. The fixed spatial reference removes the copy scale

The normalized kernel K(y)=c_beta<y>^{-p_0} is integrable because
p_0>d. Its derivatives are bounded by constant multiples of K,
and its translation ratio is bounded by C<z>^{p_0}.
The tempered independent noise has a uniform p_0 moment, since
its large Levy marks have moments below d+2sigma and its bounded
marks have all finite moments. Thus J_tau=K*k_tau is uniformly
comparable to K, with the same relative derivative bounds.

The copy derivative is estimated with a second difference for
|w|<=1 and the finite p_0 tail moment for |w|>1. This proves
|partial_tau J_tau|<=CK uniformly down to a positive floor.
The power tau^{-1-1/sigma} belonging to the unsmoothed copy density
does not enter after this fixed convolution.

For S=int J_tau(y-X-tau V) dXi_h, the upper polynomial envelope
uses the p_0 center moment. The lower envelope follows because one
fixed center ball carries at least half the mass on every fiber,
and J_tau(y-Y)>=cK(y) there. Hence
c M_s K<=S<=C M_s K without an actual phase or spatial density
bound.

## 4. Exact derivative and the additive large-shift estimate

At t=L-tau, differentiating the physical law and the ballistic
test cancels the flight terms. The homogeneous derivative is the
copy derivative minus the full physical Q jump action, as in
HSR20. The literal source is separately (nu_h-B)H_tau convolved
with K. The signs and absence of an extra 1/h agree with BSC's
Xi_h equation.

For small physical marks, the even second difference and odd
first difference are bounded by
C K(y)<Y>^{p_0}(tau^2+tau)|w|^2.
For large marks the correct estimate is additive:
J_tau(y-Y-tau w)
<=C K(y)(<Y>^{p_0}+tau^{p_0}|w|^{p_0}).
Combining it with the uniform natural large-mark rate and HSR10
requires only the separate center and velocity moments already
proved. A multiplicative estimate would demand an unproved mixed
moment; the source correctly avoids it.

After integration the homogeneous derivative is bounded by
C M_s K(y), hence by C S(y). These same integrable bounds justify
the symmetric principal-value limit and weak density derivative
at a positive copy floor. No coefficient derivative or smooth
conditional row is used.

## 5. The BRP contribution and its precise exclusions

For Q_ref=cP+(1-c)S and r=Q_ref/P, the raw reference derivative is
gamma a H_eta(u) r^{-a-1}. Therefore
|(1-c) integral Psi_Q D_hom S|
<=C integral H_eta r^{-a-1} Q_ref
=C integral P H_eta r^{-a}
<=C integral Psi_eta.
This uses r>=c and BRP's positive lower bound for its bounded
factor f. The constant is independent of eta, h and the copy floor.

The cP component still follows the actual uncolored generator.
The reference's literal source and its h variation are the SAME
fixed convolution of the original uncolored source and variation,
and belong to the complete BRP source/age derivative. They are not
included in the homogeneous bound and are not to be counted twice.

Consequently HSR pays one specific moving-reference term by a
constant clock. It supplies no common conditional physical row
for the colors, no bound for the heterogeneous sender remainder,
and no density comparison for the actual P. Concentrated P can
still be much larger than its smooth convolution.

Relevant exact inputs read in this window include BPS
d636cb0366a843dbf1820ea8e55afec6abc6eed7, GSR
3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4, CWF
41e902b8db9f8a77f6255e2abbb16c97e4156c9e, BSC v2
88882729ae4723847f06e644d59d3a4c33dbae9e, TBC
f23d3bc7796fb18dc49b423d1a43ad40fd456cfc, and BRP
eac97c5503aef4ae3a4c8e34e9c179c865c9896e with its matching
audit 2e53881f19054c0486183929a91fc4583939f371.

This was a written independent reconstruction through immutable
GitHub reads. No local execution or numerical validation is claimed.
