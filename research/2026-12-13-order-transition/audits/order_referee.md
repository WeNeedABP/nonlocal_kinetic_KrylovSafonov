# Independent mathematical audit of Theorem 1

**Verdict — NO_GAP_FOUND**

I found no material error in the proof, including at the order-one threshold. This is a mathematical review, not a formal verification. I read the full TeX through the lifting and rescaling argument, using the problem in the review packet as the specification. I used no other proof files, previous reviews, external sources, or numerical evidence.

## Version and scope

I computed both hashes of the files in `research/2026-12-13-order-transition/` directly. The proof agrees with both identifiers printed in the review packet.

| File | Git blob | SHA-256 |
| --- | --- | --- |
| `proof/order_transition.tex` | `a3afcf095f5ed50cffab681a8c693940057d93e9` | `dc03fef117e32a70395d8347bf9f44a1e73300bf26606996f3baec5062ca537a` |
| `audit_packet.md` | `f602218213eaf3d193bd281f021a441b1c5f7cf0` | `a3dd7eb6e0d63a7559b5c796b74cd41c9c8955494ebc7355c58b7855bae57865` |

I took the embedded target problem as given. Its attribution to an earlier launch message was outside this two-file review. All line references below are to the TeX.

The theorem refutes the proposed estimate **in general**. For any compact interval inside \((0,3/4)\), one can fix a sufficiently high dimension and a sufficiently large ellipticity ratio for the entire interval. The same parameters can therefore cover orders below, at, and above \(s=1/2\). The examples may depend on \(s\). This leaves open individual parameter choices outside the stated range, including \(s\ge 3/4\), low dimensions, and small ratios. There is no claim of a sharp threshold at \(3/4\).

## Checks of the argument

### Uniform parameters and jump construction, lines 119–234

On the compact range of \(P=1/(2s)\), \(H-P/2\) has a positive minimum. For \(m\ge1\) with \(q_m\le1\), subtracting \(q_{m+1}+40\nu\) from the first right side in the recurrence gives \(P-1/2-H/2+10\nu\ge10\nu\). When \(q_m>1\), the right side is \(P\ge H\). The initial step follows from \(H\le2P-1\), which also proves the other bound. Thus one finite \(M\) works uniformly. The extra size condition on \(B\) at line 315 can be imposed before fixing \(F\) and the exponent in \(\lambda\). All later choices of a sufficiently large \(b\) have uniform positive power margins.

For the first pulse, \(T-s\ge(\varepsilon-\zeta)\tau_j\) at rings. This bounds marks by \(2b^\nu r_j\) uniformly in the pre-state. Evenness holds conditionally on that state because both the fresh sign and the bump are symmetric. The geometric density sum uses \(b^j=r_j^{-\sigma}\). Summing expected squared increments uses \(2P>1\), independently of the initial phase and lattice design. The truncated background has finite second moment for all orders considered.

### Losses and independence, lines 238–384

I checked that the independent variables in the first two counts are functions of clocks, phases, and signs for one source pair. In particular, the short-pulse count uses nested intervals for one source and averages the intensity over its phase before multiplying moments over sources. It does not count realized displacements as independent. In a background bin, exact length classes are disjoint in time. For the long-pulse estimate the same disjointness holds conditional on phases. This gives the claimed Poisson exponential moments, and \((1-\eta/4)(1+\eta)>1+2\eta/3\) leaves room for the union bound.

Deleting the last affected level matters. For every remaining affected \(j<e\), the age is at most \(2\tau_{j+1}\). A surviving pair's second pulse ends at least \((2\varepsilon-\zeta)\tau_j>2\tau_{j+1}\) before observation. Thus a long mark being subtracted could not have affected either reset for that pair.

The four-pulse sign bound conditions on ring times and counts before looking at signs. Truncating each run factor at \(b^q\) gives expectation \(O((\log b)^2)\) from its dyadic tail. The product bound uses four different pulses. Adjacent periods share pulses, but the periods of one parity use disjoint pairs of periods, so the exponential tail applies within each parity. The residue classes of \(j\) separate the driver ranges \([j-B,j+M]\). Independence of the path states is unnecessary.

### Simultaneous square bounds and infinite activity, lines 386–471

The most sensitive issue is applying the square bound to a threshold later certified by an event involving the same marks. For fixed offsets \(h,p\), select distinct \(j\)'s, one block, deterministic threshold \(v\), signed coordinate and crossing level for each. The source levels \(i=j+h+p\) are distinct. Conditional on design, background and clock times, the pre-state at each successive ring depends on earlier pulse marks. The new signed coordinate \(x\) still has a symmetric conditional law. Consequently
\[
\mathbb E[\exp(ux-u^2x^2/2)\mid\text{past}]\le1.
\]
Stop using that coordinate just after its first crossing of \(b^{\nu p}\sqrt{v/d}\), with \(u=b^{\nu p}/\sqrt{dv}\) while active. This choice is predictable, and each ring contributes to at most one selected sum. The exponential product thus has expectation at most one. On simultaneous crossings with the respective full-block squares at most \(v\), its logarithm is at least \(k b^{2\nu p}/(2d)\). This bounds the intersection directly. Conditioning on the realized square bound itself would be unjustified.

For mixed failures of the count and crossing estimates, at least \(\lceil k/2\rceil\) failures have the same kind, which gives the displayed subset estimate with a smaller constant in the exponent. The ceiling in the chosen \(k\) preserves the lower bound \(k b^{2\nu p}\ge \eta n(b^{2\nu}/2)^p/(M+1)\). This dominates the subset and block factors even at large offsets.

These stopped products only involve finitely many pulse marks for fixed \(n\). For the infinitely active background the proof uses independent annuli instead. The two exponents in the maximal estimate are controlled by
\[
 x_p/r_i=b^{(P-\nu)p-q_M-2\nu},\qquad
 x_p^2/v_p\ \gtrsim\ \lambda^{-1}b^{-M-2q_M-4\nu+(2P-1-2\nu)p}.
\]
Both dominate \(b^{2\nu p}\) for large \(b\) by \(q_M\le P-100\nu\) and the choice of \(\lambda\). For fixed \(p\) the selected bins are disjoint as \(j\) varies. The sum of the expected suprema of the centered annular processes is finite by the square-root variance bound and \(P>1/2\). This also identifies the uniformly convergent sum with the compensated limit. Absolute summability of individual small jumps is never needed.

### Repeated corrections, lines 473–576

For a block at \(l\), lower-level rings from \([j-B,l]\) in its enlargement cost \(O(\log b)\) in number. Still coarser rings in \(W_j\) are long, as are all background marks above the small-background cutoff there once short background deletions are excluded. Each disrupts at most a bounded number of current or previous periods per axis. The exceptional square cost counts only marks in the block.

For the remaining two-period intervals, induction at \(i=l+1\) applies because \(i\le j+M-m\). In one coordinate the other axes contribute only bump noise at that level. Finer increments, noise, and small background have total increment \(O(b^{-q}r_i)\) on every subinterval. Integration by parts against \(T-s\) gives the corresponding forecast error without using finite variation of velocity. Second-pulse main marks cost only \(O(\zeta\log b)\) in forecast units.

A plus sign resets its own variable, and a run of negative signs amplifies incoming error by at most its run factor. Changing the forecast to the next period adds exactly \(v_h/r_i-D'\) modulo integers. The two earlier reset errors therefore control the first current entering error even if the preceding first pulse changed velocity substantially. Converting back to velocity costs \(O(b^\nu)\). The resulting per-period square bound summed with the sign estimate costs at most a constant times \(b^{1-\min(q,1)+3\nu}(\log b)^5\), plus the negligible noise and exceptional terms. This fits the deterministic threshold with \(10\nu\). Applying the already simultaneous crossing implication gives the desired next exponent, with room for the \(p\ge2\) tail. This order of the argument avoids circularity.

### Decoding and design selection, lines 578–694

The realized long marks are subtracted only after both resets. Subsequent finer corrections can depend on those marks because the fluctuation estimate is for the realized trajectory. Mesh rounding uses the stored affected intervals. The geometric sum \(\sum_j H_j\le2N\) controls accumulated errors after deletions, including the age error multiplied by the rounded displacement. The combinatorial list overhead is exponential in \(n\) with fixed base, and the mesh exponent fits since \(1/d<\nu\eta/40\) and \((a+5)/B<\eta P/10\).

The false-label offsets remain independent after conditioning on the true path's drivers, its own offsets, and the shared phases. The integer shear \((A,D')\mapsto(A+kD',D')\) preserves uniform measure on the torus. The family of candidate lists is independent of the false offsets even though the successful list can depend on them. The union bound has power margin greater than \(2\eta dP\) per stage index before constant-base factors. The true-test losses are at most \(10\eta dn+d\), within the prescribed allowance for large \(n\). Pointwise-in-time error estimates suffice by Tonelli and the separate terminal estimate, yielding one design for both risks after payment of the rate \(C(b)b^n\).

### Single equation, classical regularity and comparison, lines 696–874

The early hit probability is \(O_b(t_0^2/\delta_n^2)=O_b(b^{-\eta n})\). The early decoder is correct up to that stop. The stopped comparison charges a hit once, without multiplying its probability by the high pulse rate. The predictable and occupation-measure conventions differ on a time set of measure zero. The excess-row error is integrable against the original stopped laws. Near zero the removed rate is \(O_b(r_n^{d-\sigma})\), vanishing at the chosen dimension. Finite-measure approximation on the annulus permits compact smooth functions even for singular occupation laws. Symmetrizing preserves the error bound by reflection invariance in the mark variable.

In transported coordinates the small jump direction is \((-sw,w)\). Its compensated test increment has square-integrable martingale integrand \(O(|w|)\) and drift remainder \(O(|w|^2)\). For a cutoff proof one keeps the actual finite extra jumps fixed while removing the tiniest background jumps. The path difference then tends to zero in maximal \(L^2\) by the compensated isometry. The retained extra marks need only be adapted for the finite-jump identity. Their actual intensities are used after passing to the limit. Bounded stopped integrands and domination by \(|w|^2\) justify the drift and martingale limits for \(\sigma\ge1\) as well. Large jumps require only finite count and bounded test increments.

The full background translations are strongly continuous on the indicated bounded uniformly continuous derivative spaces. Centered differences dominate the generator uniformly from order \(m+2\) to order \(m\). Independent increments and commutation with translations give the stated starting-time derivative. The annular smooth excess operator is bounded at every fixed spatial order and stage, with compact velocity support controlling the shear. The factorial series solves the integral equation in all those norms, so differentiating with two extra derivatives is justified. Thinning gives the bounded-payoff representation and hence \(0\le U\le1\).

Using this same test in the two stopped comparisons charges the full large-jump tail at most \(c_\lambda<1/8\) per label. The resulting gap exceeds \(1/2\) strictly for large \(n\). Time reversal and reflection in position give the correct transport sign. The principal value follows by evenness and the second difference. Continuity moves both observations to a common open-interior time.

### Exact bounds and quantifiers, lines 876–900

Passive integration gives the factor \(c_{d,\sigma}\), so division by this factor is correct. Applying Fubini to the centered second difference is legitimate also in the non-absolutely-integrable first-difference regime. The null set \(\pi w=0\) is assigned the lower bound pointwise. Scaling both phase variables by \(\alpha\) commutes with transport and multiplies the new row by \(\alpha^{-\sigma}\). Thus the requested lower bound is exactly \(\lambda\), and the upper bound is \(R_0\lambda\le\Lambda\). The positive scaling factor is fixed along the sequence, so \(\delta_n/\alpha\to0\). The bounded whole-space solutions restrict to the requested domain with the velocity exterior retained and zero source.

## Material issues and wording

No material issues found. Two local clarifications would make the bookkeeping easier to check. In lines 347–354, full-pulse sign requirements apply to scheduled pulses whose entire original interval lies in the window, with no scheduled pulses above level \(n\). In lines 513–515, only the exceptional periods' own marks **in the block** need the square bound. Both readings follow from the surrounding definitions and suffice for the argument.
