# Independent whole-proof audit of the linear order test

**Verdict — NO_GAP_FOUND** for Theorem 1 of `linear.tex` and the stated all-orders consequence using `clean.tex`, under the local classical convention specified in the proof chain. This is a sufficient region. No necessity, exact critical ratio, or exponent uniform across orders follows from this argument.

## Target and scope

I began from the verified audit packet and compared the problem between its markers with the same text in the launch file. They match exactly. I interpret the encoded spaces as ordinary spaces. The multiplier is
\(k(t,x,v,w)=|w|^{d+2s}K(t,x,v,v+w)\). Its symmetry is at the sender, and the data include the full receiving velocity tail. The conclusion concerns the Euclidean norm on the specified core at each fixed \((d,s,\lambda,\Lambda)\).

I checked the whole linear proof, its load-bearing earlier results, the sufficient implication in [O], and the upper branch of the endpoint proof. I did not rely on [U] or [G]'s terminal scalar checks, the earlier covariance paper's final numerical threshold, or any other audit. The unrelated entropy theorem was outside scope. The critical-ratio convention is the one in [T]. Openness and the converse implications of the overlap characterization are unnecessary for these sufficient estimates.

Here and below the dated directories are abbreviated by omitting the common prefix `research/2026-12-13-`. The hashes are Git blob IDs checked against the files read.

| File | Blob |
|---|---|
| launch_message.txt (supplied copy) | `524f80602f92cc3a7529e4dff5a6d3a849de0c50` |
| entropy/audit_packet.md | `b47231a90cc27e653d3a265100c17a6ccc27d939` |
| entropy/proof/linear.tex | `819313c3ddff8651f9e56a24ea11b173268f84e4` |
| entropy/proof/angular.tex [G] | `6d688b91de4473423c3cf0d5f9c464cb9b2c4a36` |
| entropy/proof/newlower.md [U] | `3d63269fce39d039c90091dcdf7895098827e1b3` |
| explicit/proof/covariance.tex [C] | `ad71c79f6a7d9f51d3033fca6318699820d52a4b` |
| explicit/proof/pairing.tex [P] | `68effa225ebdb986dab1d1876d67c7fbceef3fa4` |
| characterization/proof/overlap.tex [O] | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |
| thresholds/proof/thresholds.tex [T] | `50b7746bb5cd83f07008a261c2822928fb35a93c` |
| endpoint/proof/clean.tex | `bbeb810afcb5e6a205396a8e1dd3957e99e4cb19` |
| endpoint/proof/gramian.md [M] | `e91fca66b978161241e1228f316e9fe748ff0010` |
| explicit/proof/directional.tex [D] | `7cd2df06801c74e9c5bf5323f1379fde931e310d` |

The SHA-256 of `linear.tex` is `4d49afe4d8a3aa91eb913fbfffce2706a596be494062fe49b4237bb2a26d3b8a`.

## Strongest objection tested

The source carrying the sender multiplier depends on the Gaussian mark. Taking the quadratic projection against that source would fail. The proof first separates the constant background and replaces the excess by its pointwise upper bound against the *positive part* of the response. Only then does it use the mark-independent source \(m_-\). Thus
\(2P_a+l=\int m_-\mathbb E_g|\delta_w m_+|\)
holds exactly. The projections act on the response alone. Away from contact the argument reverts to [C]'s symmetric absolute estimate. Its constant is uniform in the proposal rate. The one-sided shear derivative bound is used backwards, in the direction giving a lower bound on sheared energies.

## Contact, projection and constants

1. Conditioning on proposal times and marks alone, the longest proposal-free gap gives a density bound at each finite rate. Fixed proposals split and translate submeasures at cost at most two. The clock power gives finite energy and attainment at a positive definite shape. Dyadic scaling yields the uniform time-cost bound relative to \(M_L\). Varying entry 22 at contact gives \(H(y)\le(1+y)^{-k}\) for \(y>-1\) and \(\mathbb E U=k\). The determinant multiplier is \(1+y\), so the unequal halves in [U] are positive for every \(0<a<1\). Their sum is the original covariance. The cross transform is unchanged, the squared response carries \(e^{-aU}\), and the source norm squared is \(H(-a)\).
2. In [G], comparing the orthogonal Gaussian pair gives \(\mathbb E B^2=\operatorname{Var}Q\) and the absolute variance formula with \(v(p)\). Common-angle averaging gives autocorrelation coefficient \(B^2 a_j^2/2\) before expectation. The even Hermite expansion gives the same expected coefficient with weights \(2^{1-2n}\binom{2n}{n-j}\). Clearing the central binomial factor gives the certificate polynomial. I checked the split integrals at \(p=\sin t\), the sine recurrence and the derivative bounds. In particular \(8+171(16/\pi^2+16/\pi)<2000\), sufficient for interpolation. The dual signs give the required variance lower bound \(3/10\).
3. Mixing the dual quadratic and ordinary unit norm constraints on the sign of the response gives weights \(1,1/(1-u),1/(1+r(u))\). The mode \(\cos(g\cdot v)-1\), \(|v|^2=2z\), has squared quadratic norm \(2z^2e^{-2z}\) and variance \((1-e^{-2z})^2/2\). The remainder is bounded by \(2z^4/3\) by Taylor's theorem. Integrating the quadratic and remainder against \(s z^{-2-s}/\Gamma(1-s)\) gives \(s2^s\) and \(s2^sd_s\) respectively. This verifies \(F_u\) also at the variable lower-order split.
4. The reciprocal of the weight \(1+t/y\) integrates to \(t^{-s}B_0 E_0\). Dividing the response integral by \(I\) gives the two terms in [U] (1) with \(F_u\), and \(I\ge B_0\) by contact. The exponential tangent at \(j\) produces \(\beta\) and \(A e^{-aj}/(1-aj)\). At low orders \(aj=s\) makes the stated choice of \(t\) cancel \(\beta\) exactly.
5. I checked both power bounds after multiplying by \(x e^{ax}\) and setting \(x=z^4\). Lowering the positive exponential first and the negative-argument exponential second preserves the inequality because the true bracket is nonnegative. The degree is 284. The code cancels the linear \(c x\) term, uses the correct power-to-Bernstein conversion and rescales each midpoint subdivision by a common positive power of two. Beyond \(9/8\) the left side decreases and the right increases. Tilting by \(U/k\) gives \(L_b\) with the claimed sign. Convexity in the exponent yields the two interpolants.
6. The small-mark saving follows by integrating \(2z^2(1-2z)\) and the remainder bound, using tilted moments bounded by \((2/(ae))^2\) and \((3/(ae))^3\). The actual improvement can always be taken nonnegative. Replacing \(H_1(D)_+/\Gamma(2-s)\) by \(H_1(D)\) is therefore safe for either sign. The true \(D\) is retained until after subtraction. The slope check justifies \(Y(D)\le Y(D_0)\), and only then does positivity at \(D_0\) justify the denominator replacement.
7. The gamma product tail is bounded above by \((1+sk/18)^{-1}\) after 16 factors. The log-gamma expansion at 2 has the required signs. The quadratic and cubic sums are bounded below by the specified sums and integral tails. Fixed-point operations round outwards, including products of either sign. Both log remainders are below \(1.5\cdot10^{-16}\) and the reduced exponential remainder below \(4.3\cdot10^{-20}\). The closed cells cover each switch. The four minima in units of \(10^{-14}\) are \(20095625043346,5859654983444,2483098810700,2052128703201\). The bound \(0.02052\) exceeds \(9-(1+1200/601)^2=7208/361201\). All strict checks persist for \(k<k_0\) close enough at fixed \(s<1\). The endpoint 1 enters only in scalar checks.
8. For \(0<s\le1/4\), [P]'s allowable ratio exceeds the linear bound by \((1-4s)/(6s)\), allowing equality, and is at least \(7/2\). I checked the paired translation estimate, small-mark Hessian remainder in [C], tail polynomial in \(y^{-k}\), and cancellation of errors on \([0,T]\) and \([0,4T]\). The tail function \(F\) decreases to a positive limit. Replacements preserve the upper bound, including the sign before substituting for \(E_0\). Clearing positive denominators gives degree at most 100 and the exact coefficient test proves strict positivity for every \(s>0\) needed here. Thus the jump sign is strictly negative even at equality, with the background alone giving the sign at \(R=1\).

## From dissipation to the PDE

At a covariance maximizing for a near-maximizing rule the shear derivative vanishes. The time cost and jump sign force bounded \(r_v\). Divergence of \(M_L\) would force the determinants to zero, hence \(r_y/r_x\to0\). Shears of size \(-l r_y/r_x\) keep \(r_v\) bounded for fixed \(l\). The one-sided derivative bound gives the claimed lower energies. The determinant factors in the three trimming estimates in [C] agree. The remaining regions are disjoint. The enlarged covariance costs \((1+B)^{2k}\) against a linear number of regions. Fixing that number before taking the sequence limit contradicts \(2k<1\). The resulting phase exponent is \(2k(2+2s)<1\).

The Fourier characteristic equation avoids a first velocity moment. Physical Gaussian positivity controls the weighted laws, and the time weight vanishes at zero. On the spatial shell the time fraction counted after translation is \(O(r^{1-a})\), yielding squared gain \(r^{1-a-\gamma}=r^a\). Smooth velocity tests, summation, tightness and low-frequency equicontinuity give strong compactness of the full recorded time-position laws. The first selected launch has density comparable to \(h^\sigma\), with uniform post-velocity on the large ball. The rescaled conditional occupation bound applies to the unrestricted process before restricting to the favorable event. Bounded tube overlap and the cube masses cancel the scaling cost. The uniform density bound permits approximation of a fixed positive-measure set before choosing \(h\). Every limit is positive almost everywhere, implying uniform common mass.

For the needed implication in [O], smooth excess permits the backward construction and the square identity. Averaging its jump energy over a velocity ball and balancing the tail bounds recorded time-position common mass by a constant times the square root of terminal phase overlap. Approximation in the original proposal occupation measure with the discrepancy coupling permits smooth rules here. For a contrary Hölder sequence the weighted rescaling controls growth on expanding sets, and the localization and stopped exit errors are \(O(L_j^{-\sigma}/D_j)=o(1)\). Marginal moments bound excess over a unit gap by \(O(\gamma)+o(1)\). Matching flagged launches gives common time and velocity and a deterministic spatial pair carrying nearly the whole gap. Rotating and scaling under one annular rule then contradicts positive terminal overlap as \(\gamma\downarrow0\).

The original equation enters through extremal paired integrals on compact sender regions. Essential bounds suffice by clipping and Fubini followed by continuity of the extremal endpoints after cutoff. Interpolation by one annular rule needs no row regularity or symmetry between distinct senders. The proof uses [O]'s local classical convention, for example continuous first time and position derivatives and two velocity derivatives locally, without derivative bounds in the estimate. An interpretation requiring only pointwise existence of a principal value without any local uniform paired-tail control would need separate justification.

## Upper branch and all orders

I checked [M] through (9) and the return via [D] §§6–7. Undoing the shear gives derivative Schur complements \(-(1-\delta)\) and \(c(1+3\rho)/5\), and \(c-b^2/a=(1-\delta)/(5(1+\rho/2))\). The radial derivative acts at fixed clock and costs at most \(0.158(R-1)\rho/h\) in entropy per unit \(H\). The shifted entropy has positive denominator and the log-square bound holds throughout. Conditional Cauchy with weights \(k-1\) and \(\delta\) keeps the radial average inside the second square. The Gaussian moment-generating bound and score identity give uniform convergence as \(q\downarrow1\). The normal sums have the displayed denominators, including \(2m+2-\sigma\) in the second. Pairing large marks uses the supremum of \(\log t/(1+t)\) and the uniform tail \(\log t/t\), giving the strict constant 0.279.

Integrating at fixed final time for the clock derivative and fixed clock for the entropy derivative gives [M] (9). The boundary at zero scale can be removed at each finite rate before absorption. The initial contribution is uniform. With \(l=1/2+\rho\) the constants in `clean.tex` agree with (9). The second branch is needed only for \(0<\rho<1/2\). Minimizing in \(\delta\) and squaring with positive sides yields the claimed strict inequality. I checked the clearing factors, degree-12 tests and endpoint signs. The strict bounds allow fixing \(q>1\) before varying the rule. Undoing the covariance, the transport commutator and shell interpolation in [D] give the positive power \((q-1-\sigma\beta)/q\). The independent convolution error also decays for \(q\) sufficiently close to one. Positivity follows as above with the conjugate exponent used for approximation.

Finally put \(r=(1-s)/s>0\). The two bounds become
\[
  2+r/2,\qquad 3/4+(1+r)/(3dr).
\]
One increases and the other decreases. At their unique crossing \(r=2x_d\) they equal \(2+x_d\), where \(12d x_d^2+(15d-4)x_d=2\). The polynomial after subtracting 2 is strictly increasing on the nonnegative axis and equals \(-8/(25d)\) at \(2/(15d)\). This gives the claimed strict comparison and coverage including equality. The additional floor from the linear theorem permits \(R\le 2+\max(x_d,1/600)\), with the floor larger for integral \(d\ge81\).

## Certificate replay

Python 3.9.6 with assertions enabled and bytecode writing disabled reproduced all five output files byte for byte. I also compared formulas, bounds, interval operations and interpolation methods against their proofs.

| Program and output under the corresponding code directory | Program blob | Output blob |
|---|---|---|
| entropy/linear.py, linear.txt | `47fcebc07a5314531a4aa187a04df14b919a9c03` | `e96c5fdcbfd7aa78f785afd680e30f9c2d8d2e3b` |
| entropy/rotation.py, rotation.txt | `bc16eece4eaa09d71dd1338fc08ea952a580a1e5` | `6b75107561010c229e7e5eadef245490a511d6ed` |
| explicit/verify_pairing.py, pairing_result.txt | `fdc23f9e5a5b131543c158c281952738aa06b741` | `5fc4310b6fc23c70175d1351d67d8d8f763f229a` |
| endpoint/verify_gramian.py, verify_gramian.txt | `227561450d07eeb50146c7ba55ba23a6f88f5a32` | `e1e5a242df0cfa7fc7f0f692d89c72661b32776e` |
| endpoint/verify_clean.py, verify_clean.txt | `ae5a11707b1343b066a413da3bead0870f6b01ce` | `ec203fba2aabf7d9f485a8bf7dc1bd00a9870015` |
