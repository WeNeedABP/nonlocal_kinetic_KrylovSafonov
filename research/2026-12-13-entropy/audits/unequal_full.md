# Independent whole-argument review of the unequal Gaussian factors

13 December 2026. I reviewed the sufficient region
\((s+1/5)(\Lambda/\lambda-1)\le 1\) for the exact launch problem.
I read the packet, candidate, executable certificate, and the source
arguments in [C], [P] and [O] directly. I did not consult previous reviews
or use the separate entropy theorem. This review covers the implication to
the local Euclidean estimate, including the small-order branch. It does
not assess necessity, sharpness, the full set of orders at arbitrary
contrast, or threshold openness.

## Provenance

I computed the Git blob identifiers from the local bytes using the Git
blob header and SHA-1. The material between target markers in the
packet and launch message agrees byte for byte.

| Input | Git blob |
|---|---|
| work/gates/launch_message.txt | `524f80602f92cc3a7529e4dff5a6d3a849de0c50` |
| entropy/audit_packet.md | `3af6ddc1c92c16749987fab417b0c39aa2cfd2ca` |
| entropy/proof/newlower.md | `3d63269fce39d039c90091dcdf7895098827e1b3` |
| entropy/code/newlower.py | `13a8ed430e44bd122447b6c9d726d2bec70b776c` |
| entropy/code/newlower.txt | `3fec47da1317b1b11b40141d7885a4f1e3efcf5f` |
| [C] explicit/proof/covariance.tex | `ad71c79f6a7d9f51d3033fca6318699820d52a4b` |
| [P] explicit/proof/pairing.tex | `68effa225ebdb986dab1d1876d67c7fbceef3fa4` |
| explicit/code/verify_pairing.py | `fdc23f9e5a5b131543c158c281952738aa06b741` |
| [O] characterization/proof/overlap.tex | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |

The abbreviated research paths have prefix `research/2026-12-13-`.
I ran both certificates with Python 3.9.6, assertions enabled, and
performed separate in-memory exact arithmetic checks.

## Most fragile reconstruction

Write \(r^2=(C^{-1})_{22}\) and \(U=|\eta|^2/(2r^2)\).
At a maximum the determinant lemma gives
\(H(y)\le(1+y)^{-k}\) on both sides of zero for \(y>-1\), hence
\(\mathbb E U=k\). In particular the negative argument used to bound
the narrower factor is available. Both perturbed matrices are positive
definite since their leading entry stays positive before halving and
the determinant factors are \(1\pm a>0\).

For each fixed increment, first weight the sender law by its original
multiplier, then convolve with the narrower Gaussian. The second
difference acts on the broader unweighted law. Their Gaussian convolution
is exactly \(G_C\). Evenness pairs the increments at the unchanged
sender and exchange of independent copies supplies the factor two.
There is no differentiation or translation of the multiplier in this
step. The positive part can therefore be charged to excess at cost
\((\Lambda-\lambda)m_-\). Under Plancherel the cross product has
weight \(W_C\), the source square \(W_C e^{aU}\), and the response
square \(W_C e^{-aU}\). Thus the signed cross integral averages to
\(-l\) while the response square averages with the extra tilt.

For \(z=yU\) the averaged squared difference multiplier is
\(2(1-e^{-z})-(1-e^{-4z})/2\). For the more singular integral it is
also \(-2(e^{-z}-1+z)+(e^{-4z}-1+4z)/2\). Integration therefore gives
the factors \(A=2-4^s/2\) and \(F=2(4^s-1)/(1+s)\) with exactly the
moments appearing in (1). The weighted source integral is
\(H(-a)t_*^{-s}B_0 E_0\). Dividing the squared Cauchy–Schwarz bound
by \(I^2\) leaves \(B_0/I\le1\). The second difference and the
contact exponential moment ensure convergence. The mixture of Gaussian
marks scales as \(r^{-2s}J(dw)\), giving \(r^{2s}\) back in the
generator bound. The weight is used only at the maximum.

The tangent inequality gives
\((1-ah)J+aM\le e^{-ah}\), proving (2) since \(A\ge0\).
For (3), multiplying truncated Taylor polynomials gives a lower bound
even if the first truncation is negative, by using positivity of the
true first factor and of the second truncation. I also elevated the
polynomial on \([0,11/10]\) to degree 50 in Bernstein form by a
separate recurrence. Its first two entries vanish and its remaining
49 entries have minimum \(121/350000\). The large-argument bound
follows from the maximum of \(u e^{-au}\) and the stated Taylor
lower bound on \(e\). Integrating (3) gives the claimed upper bound
on \(D\) with the sign of \(H(5)\) positive. Under the size bias
by \(U/k\), the tilted Hölder product has logarithmic derivative
\((sw-aD)/(D(w-aD))\). Its maximum under the upper constraint occurs
at the stated minimum. Multiplication by
\(k/\mathbb E U^s\le kE_0/\Gamma(1+s)\) gives (4).

## Finite inequalities and order split

The four retained Euler factors have the stated normalization and the
omitted fractions sum to at least \(sk/6\). The trapezoid estimate
has the correct sign for \(1/x\), and the quadratic term of the log
Gamma expansion exceeds \(0.3(1-s)^2\). Thus both scalar replacements
are upper bounds. I checked signed floor and ceiling division, interval
extrema, the exponential Horner recurrence and three squarings, both
log series lengths and the argument checks. The three analytic tail
bounds are all below \(10^{-14}\) by rational comparisons. All grid
endpoints are exact, including the outer endpoints. The replay of
`newlower.py` matched both recorded lines, with minimum squared slack
\(20244987356276/10^{14}\) at left endpoint \(1816/2000\).

As a separate check I bounded (5) by monotone endpoints on 350
intervals of width \(1/500\). For \([L,H]\) I used \(k(H),k(L)\)
as the two bounds on \(k\), bounded each Euler factor above using
\(L,k(H)\), and bounded \(\bar D\) using its increase in \(k\).
For the two powers in (4) I used the upper base and the maximizing
exponent endpoint. I bounded \(e^{-ah}/(1-ah)\) at \(h(H)\),
and the subtracted \(aA/(1-ah)\) below using \(A(H),h(L)\).
The independent rational evaluation used outward units \(10^{-10}\),
80 odd log terms with \(|(x-1)/(x+1)|\le4/5\), and degree 29
exponential Taylor sums with error at most \(81\cdot4^{30}/30!\).
This yielded a weaker positive squared slack
\(1136971153/10^{10}\) at left endpoint \(23/25\).

For \(s\le 3/10\) the difference
\((4-s)(s+1/5)-6s=4/5-11s/5-s^2\) is at least \(1/20\).
Thus [P] applies. I checked its translation pairing, the small-mark
quadratic variance saving from [C], the large-mark comparison with
\(H(4y)\), and the two scale-error integrals. The remainder is
nonpositive because the negative integral covers \([0,4T]\) and
\(c4^s/2>2c-2\). The log and polynomial replacements have the
necessary signs, and clearing denominators gives degree at most 100.
The exact Newton calculation in `verify_pairing.py` returned only index
zero nonpositive, with zero constant and linear coefficient
\(371831328/25\). Both branches have strict scalar slack at the
formal critical \(k\), so continuity allows a smaller positive \(k\).
Equality in the proposed ratio bound is covered. For ratio one there
is only the negative background term. The scalar endpoint \(s=1\)
does not enter any singular integral.

## Transfer to the launch problem

* In [C] the proposal-rate cap gives finite initial energy by conditioning
  on proposal times and marks while leaving the free noise independent.
  The initial gap bound, determinant extremes, and Fourier domination
  justify attaining the maximum for each fixed rule and start. Dyadic
  scaling decreases the rate and the chosen clock power pays the time
  derivative. The shear leaves the determinant fixed, so the strict
  jump bound controls \(r_v\) at a half-supremum maximum. Away from
  contact the original symmetric absolute estimate still holds.
* In the degenerating case \(r_y/r_x\to0\). The shear derivative is
  bounded **above**, which suffices by integrating backwards to each
  of finitely many chosen negative shears. Their trimmed disjoint sets
  cost only \((1+B)^{2k}\) under the broader Gaussian, contradicting
  linear growth in their number since \(2k<1\). The resulting phase
  exponent is \(2k(2+2s)<1\). In the projection, a frequency line
  spends a fraction at most \(C r^{1-a}\) in the thin box, giving
  the summable gain \(r^a\) for \(a=(1-2k(2+2s))/2\). Compact
  velocity cutoffs bound the transport derivative in the time
  equicontinuity step. Tightness removes them in \(L^1\).
* For positivity, the single marked launch has rate comparable to
  \(h^{2s}\) after averaging over bounded pre-states and survival.
  The conditional restricted occupation on each velocity cube is
  dominated by the rescaled unrestricted cutoff occupation. The tubes
  have bounded overlap, and \((hr)^{-d}\sum p_j^2\) stays bounded.
  The resulting uniform \(L^2\) bound permits approximation of an
  arbitrary positive-measure test set before fixing the small flight
  time. This proves positivity of every strong limit and precludes a
  sequence of common rules with vanishing recorded time-position overlap.
* The direction needed from [O] is positive recorded overlap implying
  the estimate. Smooth approximation along the original occupations and
  common-driver discrepancy control transfer the terminal comparison to
  annular rules. The backward square identity and velocity averaging give
  the bound of recorded overlap by a constant times the square root of
  terminal overlap. The blow-up uses a backward reflected spatial frame,
  a compact interior cutoff and an annular rule selected for the whole
  sender region. The error of discarding far receivers and exits is
  \(O(L_j^{-2s}/D_j)=o(1)\). The flag coupling matches time and
  post-velocity on fixed positive mass. The resulting simultaneous
  spatial pair can be rescaled to the prescribed starts, with a uniformly
  bounded horizon even if its separation tends to zero. Hence failure
  at all small exponents would force terminal overlap zero.
* The launch multiplier is \(k=|w|^{d+2s}K(t,x,v,v+w)\). [O] uses
  only increment evenness and the stated bounds. Essential clipping
  and Fubini preserve the equation almost everywhere, and continuity
  of the extremal endpoints gives the compact-region residual everywhere
  under [O]'s local classical convention. No derivatives enter the data
  norm. The final exponent is Euclidean and the constants may depend on
  the entire fixed tuple.

## Issues and conclusion

The opening phrase “all hypotheses of Theorem 1 in [C]” could be made
unambiguous by explicitly replacing [C]'s ratio restriction. The theorem,
examples and proof already implement that replacement. I used [O]'s
ordinary interior classical meaning as expressly specified. The argument
does not assert an extension to a weaker notion requiring only pointwise
existence of principal values. I found no mathematical gap in the claimed
sufficient region under the stated convention.

VERDICT NO_GAP_FOUND
