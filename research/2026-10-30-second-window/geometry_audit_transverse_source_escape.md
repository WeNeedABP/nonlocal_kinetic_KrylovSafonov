# Independent audit of the fixed transverse source escape estimate

Date: 2026-10-30. Reviewer: /root/label_geometry.
Reviewed file: age_transverse_source_linear_escape.md.
Frozen reviewed blob: b91e31ae31e83f6eafd7db70bee6a8b3f3575cb4.
Verdict: NO_GAP_FOUND in TSE1--TSE11 and their stated ordered-limit scope.

## 1. The retained source is actual, fixed and positive

The departure mask 1_E(t,X_t)1_(|V_(t-)|<=B) and the selected-mark mask
1_(|n(t,X_t).w|>=delta) are legitimate predictable marking restrictions.
Position is continuous at the selected jump, so its departure/receiving
base point agrees. The multiplier W_(t-)/2 is the original USP birth
weight. Thus TSE2 is a submeasure of the original marked birth measure,
with its original postmark continuations, and its base is bounded by
the same A0 m. No cohort-row equality is being inferred.

The compact receiver is strictly positive on every closed smaller ball
inside |w|<R0. The normal-cut probability c_delta(n) is positive and
continuous in the unit normal; dominated convergence handles its moving
boundary because that boundary has Lebesgue measure zero. Compactness
of the sphere gives its positive minimum. The incoming cutoff retains
positive source mass for some finite B by monotone convergence.

The conditional incoming velocity lies in H_z for source-almost every
z in E, because the incoming source is dominated by the old occupation
before convolution. Hence the uniform transverse gap in TSE4 follows
exactly from n(z).w. The source normal-density bound follows by convolving
the bounded normal projection of Gamma restricted to the two bands with
an incoming law whose normal projection is the point mass b(z).

The full-rank lower bound is also valid. The ball of radius R0/8 centered
at (R0/2)n lies inside the positive Gamma region and outside the removed
normal slab. After translation by |V^-|<=B, it remains in a fixed compact
velocity ball. Every nonzero affine functional has positive squared
integral on that open ball. Compactness in the unit affine functional,
the incoming velocity and the normal gives a uniform positive minimum;
the exponential velocity weight has a fixed positive lower bound there.

## 2. The short-time tail uses only paid actual characteristics

After an actual selected birth, stop at the first future mark larger
than eta/4. Its conditional probability by time h is at most
C h eta^(-sigma). Before that stopping time, the compensated small-mark
velocity martingale has expected quadratic variation at most
C h eta^(2-sigma). Doob's L2 inequality gives the same tail order.
Increment evenness removes the annular compensation drift. All constants
are independent of the postbirth history; history disintegration is
therefore legitimate. This does not use a Markov semigroup.

## 3. The occupation/Fubini step does not assume a hitting-time trace

Fix h<h0 and let G_E be the old closed hyperplane graph over E. Since
h nu_h<=mu and mu((E times velocity space) minus G_E)=0,

    integral_(birth histories) E integral_0^h
       1_(z_a in E, V_(r+a) outside H_(z_a)) da = 0.

This is a nonnegative integral, so for source-almost every retained
continuation the graph condition holds for Lebesgue-almost every age
spent in E. The statement need not hold at a first hit or at every age.

On the good maximal-increment event, every base point reached before h
is within C0 h of the birth base. If one of the almost-everywhere graph
ages also belongs to E, the exact triangle inequality in TSE7 bounds
the original normal gap by delta/2, contradicting its lower bound delta.
Consequently the TOTAL time spent in E on that event is zero. This
argument only uses the occupation statement just obtained, so the
exceptional instantaneous ages cause no gap.

The time fraction is at most one on the complementary event. Integrating
the uniform actual tail probability proves e_h<=C L h delta^(-sigma).
The modulus of continuity sets only one fixed positive h0; no Holder
modulus, normal derivative or moving source scale is assumed.

## 4. Entropy consequences and limitations

HSC's envelope and CSV's exponential moment proof apply to the new
receiver: its normal density and source velocity moments are bounded,
and its base remains bounded by A0 m. The old moments remain those of
the whole GMS population. For q_h=0 the positive logarithmic and positive
power tests are zero, so RSC positivity is neither used nor claimed.

The Cauchy--Schwarz exponent in TSE10 is valid for every
0<a<=1/[12(d+3)]. Combining it with e_h=O(h) gives the integrable
h^(a-1) birth contribution. The fixed-h,R common-base-observation limit
uses a bounded continuous capped test exactly as in HSC7.

This review does not establish a joint base-blur/age estimate, a source
trace for unbounded negative logarithms on zero-density fibers, a sign
for the conditional entropy current's boundary, or a spatial transport
production bound. The reviewed file explicitly leaves those obligations
open and does not assert a resolution of the original target.
