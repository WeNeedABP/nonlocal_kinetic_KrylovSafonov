# Independent audit of the uniform cap and full Gaussian current

18 November 2026. Written mathematical review by `/root/audit_geometry`.

```text
CANDIDATE_VERSION: UPC29 v1, 480db808d6179544a131ebe7102d95edb4a64b97
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate reviewer, frozen source, independent calculation
VERDICT: NO_GAP_FOUND
```

**SCOPE_CHECKED_AND_NOT_CHECKED.** I checked the power-independent cap threshold, the full-mark lower bound at every sender, the Gaussian integration with the actual first variations, and the power dependence of the logarithmic clock. The result concerns SAC28's bounded normalized hinges and FLC28's degree-one feature risk on their actual common law. Quantitative propagation to the fine face and the [classical target](../../../docs/research/TARGET.md) remain open. [Frozen candidate](../notes/root_uniform_power_cap_and_full_gaussian_current.md)

**ISSUES.** No material gap found in (1) or its stated application. Its last error is absolute. Using it in the FLC28 propagation theorem requires that theorem's integrating-factor-weighted bound, together with its original coarse and fine faces in the stipulated limiting order.

## MOST_FRAGILE_STEP_RECONSTRUCTED

At the exact cap and fixed row value \(q\), write \(t=n|s|\) and \(r=1+\ell/q\). The two scalar minimizations have linear coefficient \(-nqr\). Their minimizing receivers are \(1\) and \(\min(1,(re^{-t})^{1/(n-1)})\). Substitution gives the two branches in the note. Above \(\log r\) their unnormalized minimum has derivative \(q[r^{n/(n-1)}e^{-t/(n-1)}-e^{-t}]\ge0\). Both branches are nonnegative. On the large branch the minimum divided by \(n\) is bounded below by

\[
q(r-2/n)-q(1-1/n)r^{n/(n-1)}e^{-n|s|/(n-1)}
\ \ge\ \ell-4Ue^{-|s|}.
\]

Here \(r\le2\) and \(n\ge2\). In particular a fixed \(s_0\ge\max(1,\log(8U/\ell))\) gives \(H_{n,0}(s)\ge\ell/2\) for every \(|s|\ge s_0\), uniformly in \(n\).

Clipping to \([0,1]\) reduces the two positive exponentials and changes \(-qD+\ell|D|\) by at most \(2(U+\ell)\eta\). For \(|s|\le1\) minimization without caps or the nonnegative strict term gives a lower bound \(-2q(1-1/n)[\cosh(ns/(n-1))-1]\ge-Cs^2\). Thus the integrated negative part is \(O(\eta^{1-\sigma/2})\) uniformly in \(n\) for each fixed \(0<\sigma<2\). Take \(\eta\) small enough to retain a positive integral on the tail and pay this negative part. This proves (2) with one \(u_*=(1+\eta)^{-1}<1\). Fixed-power integrability is sufficient here. One can also check a uniform upper bound at this fixed positive slack by testing \(x=e^{-ns/(n-1)},y=e^{ns/(n-1)}\) when \(2|s|\le\log(1+\eta)\). Both ratios are admissible and the normalized value is \(2[\ell-q(1-1/n)](\cosh(ns/(n-1))-1)=O(s^2)\). Away from this interval the choice \(x=y=0\) gives a uniform upper bound.

Absorb the Gaussian damping exactly into the ratios by multiplying both by \(e^{-b/(2n)}\). The change in the two linear and absolute terms costs at most \(Cn\min(b/n,1)\) on the near-cap range. Projection of \(nH_{n,\eta}(a\cdot w/n)\) against \(\nu\) contributes \(c n^{1-\sigma}|a|^\sigma\). Since \(w^TAw\le\kappa^2|w|^2\), the other stable integral costs at most \(Cn^{1-\sigma/2}\kappa^\sigma\). These estimates use the complete isotropic reference measure after taking the pointwise infimum over the actual row.

## Every sender and the original risk

For an unrestricted nonnegative ratio \(x\), the minimum of \(cx^n-nx\) is \(-(n-1)c^{-1/(n-1)}\). With \(c=e^{-b/2\pm\xi}\) the pair gives precisely the Young lower bound in the note. On \(|\xi|\le n,b\le n\), the two exponential and hyperbolic arguments are bounded and the cost is at most \(Cn[(\xi/n)^2+b/n]\). Elsewhere the two positive receiving terms, the strict term and the constant \(2q(n-1)\) may all be discarded. Multiplying the remaining negative term by \(u^n\) leaves at worst \(-qn u^{n-1}(u_++u_-)\ge-2Un u^{n-1}\). At least one clipped moment equals one on this complement. For \(0<u<u_*\) this proves the displayed pointwise bound with \(u_*^{n-1}\) on both regions.

In the stable integral the two clipped moments cost respectively \(C n^{-\sigma}|a|^\sigma\) and \(C n^{-\sigma/2}\kappa^\sigma\). At each sender the Gaussian score has covariance \(A\), so \(\int G|a|^\sigma\,dY\le(\operatorname{tr}A)^{\sigma/2}\). Both actual variations lie in \([0,1]\). The total adverse low-sender cost is therefore at most \(C u_*^{n-1}n^{1-\sigma/2}\kappa^\sigma\), and adding the missing positive moment costs at most \(C u_*^n n^{1-\sigma}\kappa^\sigma\). The near-cap risk satisfies \(E_{\rm near}\le E\) by positivity and Euler's identity. This gives (1), since \(-\log u_*>0\) depends only on structural parameters. A zero sender contributes a nonnegative receiving power. The clipped estimates give integrable control of the negative part at every positive floor.

## Native generator, clock and remaining condition

In SAC28, \(b u_i\ge(\ell/2)\int|\delta_w^2u_i|\,d\nu\). Multiplication by \(nGu_i^{n-1}\) and extraction of \(Gu_i^n/2\) leave exactly \(\ell n|D|\). NFS28's product generator keeps the material drift, both receiving powers, the tangent subtraction, and any increasing corner contribution. The true box receiver has zero hinge, and its exiting jump retains its sender loss. FLC28's risk has no extra parent-density denominator. Its positive first variations are evaluated at the current output and satisfy \(\sum_i\beta_iQ_i=Q_0Q_1/(Q_0+Q_1)\). These are exactly the hypotheses needed in the integration above.

Let \(r=T-t\), \(z=\log(eT/r)\), \(m=2/\sigma\), and take Gramian size \(b_0/n\). FLC28 gives \(\kappa^\sigma\le C_{b_0}n^{\sigma/2} z^{m-1}/r\). Thus the homogeneous loss in (1) costs \(C_{b_0}n z^{m-1}dt/r\) and its time integral is at most \(C'_{b_0}n(z^m-1)\). The copy trace term costs only \(Cdt/r\). For the fractional-score absorption, FLC28 bounds the adverse score coefficient from the copy by a constant times \((b_0/n)^{\sigma/2} z^{-(m-1)}V^{1-\sigma/2}\), where \(V=\log(4/E)\). On a conditional bootstrap \(V\le Kn z^m\), the resulting power is \(n^{1-\sigma}\), consistent with the positive coefficient in (1).

The supplied adverse error has the same physical clock density times \(e^{-c_1n}\). After multiplication by the integrating factor its upper bound contains \(\exp(C'_{b_0}n(z^m-1)-c_1n)\). This bound gives no uniform payment as \(z\) grows through the fine scales. It imposes no lower bound on the actual signed debit. FLC28 fixes the power and covariance choices before the classical approximation and the sharp-family limit. Uniform current constants alone do not establish a growing-power native coarse face or a target contradiction.

## SOURCE_AND_HYPOTHESIS_CHECKS

I verified the frozen UPC29 blob and read SAC28 (`0a22dbb8a01d3f61706da22733dc219b4af7ee5f`) with its matched review (`539e560a1b1e04893140762c71634ad041a85843`), NFS28 (`9495f8d5f316ed7a139eb4075090b355b61a8dbe`) and its review (`3ccfb17c7f494ee78616703d65bea6612d786e3b`), and FLC28 v2 (`293c164493fe52c2a5ad313c9d32cfc1dc6e42a0`) and its review (`84d7a673687351f9e1b50bdb792747681648f70a`). They supply the exact native generator, risk and Gramian used here. This audit is a written mathematical review.
