# Audit of the frozen critical-profile necessity criterion

Date: 2026-10-30. Reviewer: /root.
Candidate read in full: coupling_critical_mark_sobolev_necessity.md,
7d9f861a0d9031f89fabdc6720bf3e30b1786596.
CMS6eb65bf51ef6c5830d713226ca219a5dbd142e3f and REO
e14dfb936ab8fd0987671d4e1adad8a5cf880479 retain their previously
audited scopes.

Verdict: NO_GAP_FOUND for ALL frozen coefficients equal to one.

For Q>2 the relative Mobius displacement tends to zero at small
marks. Enlarging each fine annulus by this relative displacement
still leaves disjoint supports, because the limiting annulus ratio
is 2<Q. The finitely many omitted coarse profiles are supported away
from zero. Thus the square of the full profile discrepancy is exactly
the sum of individual squares near zero; cancellation between different
fine shells is excluded.

The Jacobian remainder is O(|z|) against the stable mark measure
and is square integrable precisely in the needed range sigma<2.
Multiplication by the bounded positive small-mark Jacobian preserves
L2 membership. Adding an L2 remainder cannot turn a non-L2 function
into an L2 function.

The two substitutions u=M_j z and y=1/u give the exact translation
f(y+1/(M_j r))-f(y) and weight |y|^(sigma-1). For sufficiently fine
shells both its support and translated support lie in a fixed annulus
away from zero, wholly within the transformed small-mark domain.
The weight is bounded above and below there. This pays both directions
of the unweighted translation comparison.

Plancherel reduces the sum to S_r(xi). The upper bound is CMS's
geometric split. For the lower bound choose the first M_k>=|xi|/r.
On every finer scale the phase is at most one, so its squared
exponential difference is at least c xi^2/(M_j r)^2. Summing the
negative-power tail and using M_k<=Q|xi|/r gives c'|xi|^sigma.
Low frequencies are harmless because the bounded annular profile is
in L2. The two-sided multiplier therefore detects precisely H^(sigma/2).
Annular inversion preserves that space by the existing Gagliardo
argument, including the zero extension outside the annuli.

Small-mark positive row bounds identify square, Hellinger and both
entropy finiteness. Away from zero, the reciprocal pole has integrable
power/logarithmic costs for sigma>0 and its receiving tail is Cauchy;
the reverse entropy tail is also integrable. Thus the full entropy
equivalence adds no hidden rough-profile assumption.

Necessity is asserted only for the frozen all-one coefficients.
It is not necessity along arbitrary actual cosine phases, and it
does not imply singular spatial occupation or a classical counterexample.

