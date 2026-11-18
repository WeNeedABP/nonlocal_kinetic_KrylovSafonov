# Independent audit of the uniform extreme-hinge square budget

Date: 2026-11-17 UTC. Reviewer: `/root/material_time`.
Source: **UHB28**, version 1,
`../notes/receiving_uniform_extreme_hinge_native_bracket.md`,
blob `052809bb28b70a95f4f37f0e74ced2d013d557e7`.
Verdict: **NO_GAP_FOUND in the uniform full native bracket theorem and
the explicitly nonclosing absolute-current consequences.**

I read the complete source, checked the full real-label algebra, and
reconstructed the stopped Ito estimate from the exact CPB/RHI law.
The score/output decision is removed by a deterministic two-function
domination before any Gaussian integration; no conditional native
estimate is inserted.

## 1. Exact two-extreme representation

Let a_-=-eta, a_+=delta+eta and m=a_+-a_-=delta+2eta. On the lower
outer tail w<=a_-, the two extreme losses satisfy A=B+m. The three
terms in UHB1 then have maximum a-w. On the lower endpoint strip
a_-<=w<=a_+, B=0 and the maximum becomes (a-w)_+. In the common
central interval both extremes vanish. The upper strip and outer tail
follow by the reflection w->1-w, a->delta-a, which swaps A and B.
These cases exhaust every real w, including raw overshoots, and prove
UHB1 exactly.

Coordinate shifts, minimum and maximum are all 1-Lipschitz for the
sup norm on R^2. Thus

    |Delta l_a|<=max(|Delta A|,|Delta B|)

and squaring gives UHB2. The same a is used at both values of a given
edge, exactly as required by the current's fixed-output active loss.
It may otherwise be any measurable function of output, sender, mark
and time. This is a pointwise domination and is not an Ito formula
for a varying-decision process.

## 2. Raw stopped semimartingale and the correct reference square

RHI supplies bA,bB>=-e_j on the unchanged common fold law, with the
positive convex hinge compensators included. Their true stopped values
obey A,B<=d_*+O_*. The native O_* and O_*^2 bounds are available at
the actual triggering receiver. Fixed classical stages and standard
bounded localizations make the Ito identities legitimate; the final
bounds permit the stated stopped limits.

The bit values are exactly A(I)=d_*(1-I), B(I)=d_*I. For I=0,
A(W_T)^2-d_*^2<=2d_*O_*+O_*^2 follows directly from the range bound.
For I=1, A can be positive on [0,1] only below d_*; that event has
clipped own error at least 1-d_*>1/2 and therefore probability O(alpha).
All values outside [0,1] contribute at most their explicit raw
overshoot term. This proves UHB5--6.

The map A(w)^2 is convex. Its tangent at w=0 has value d_*^2 and
slope -2d_*, while its minimum at the opposite bit is zero. The
initial raw near-bit error therefore gives precisely the initial
lower bound used in UHB7. Subtracting the immutable-bit square leaves
O(alpha d_*+alpha^2), rather than the inadequate absolute O(d_*^2)
bound. The reflected calculation for B is identical.

## 3. Full bracket, original marks and output choices

Ito's square identity yields

    E[M^A]_T=E A_T^2-E A_0^2-2 E int A_(t-)dC_t^A.

Since A>=0 and dC^A>=-e_j dt, the last term is at most
2 E int A_t e_j(t)dt. The native first moment bounds this by
C_H(h_j+alpha^2)(d_*+alpha+o_j(1)). There is no continuous martingale
part. The jump bracket is exactly the original q-weighted squared
label difference, including the jump triggering the true box stop.
Thus UHB8 has the correct sign, scale and complete stable tail.

Using UHB2 before Gaussian integration proves UHB9 uniformly for every
active decision. This also applies to scored Gaussian terms: first
replace the output-dependent square by the same two extreme squares,
which do not depend on the observation noise; only then average the
Gaussian score. The estimate does not say that a risk-dependent
coefficient beta_y can be removed from that average for free.

For fixed eta/delta and delta~alpha log L, the unnormalized square
budget is O(alpha delta), and division by delta^2 gives O(1/log L).
The classical errors are sent to zero at fixed alpha, delta and floor.

## 4. Absolute cross estimate and its limits

The Gaussian L1 translation bound is C min(kappa|w|,1). Cauchy--Schwarz
under the actual sender/mark/time measure uses UHB9 for its first
factor and

    int min(kappa|w|,1)^2 nu(dw)=C_(d,sigma)kappa^sigma

for its second. The upper row bound and parent mass at most one give
UHB10. At the kinetic fine floor, the time integral of kappa^sigma
is logarithmic. Its square root cancels the 1/sqrt(log L) native gain,
so the note correctly records only O(beta_*), not a vanishing source.

For horizon averages, integrating
tau^(-gamma)min(|w|tau^(-1/sigma),1) first gives a small-mark power
strictly larger than sigma/2 whenever gamma<1/2 and sigma<2. Its square
is then stable-integrable. This confirms the stated improvement when
the remaining-age weight is integrable against tau^(-1/2). It does not
remove beta_*=p epsilon^(p-1). In particular neither the available
p=1 clock nor the padded sublinear source normalization is repaired
by this absolute estimate alone.

## Audit conclusion

UHB28 proves a genuine O(alpha delta) FULL native square budget uniform
over every output-selected expanded interval. Its two-extreme identity
and original-bit square subtraction are both necessary and correct.
The signed optimized current still needs a retained reserve or another
explicit compensation; that limitation is stated accurately.
