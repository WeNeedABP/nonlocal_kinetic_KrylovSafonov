# Independent audit of FGH30's native growing-power reduction

Date: 2026-11-18 UTC. Reviewer: `/root/native_current`.

- **CANDIDATE_VERSION:** FGH30 v1, blob
  `e61dc208dbad20ff12859e70775cae676b2cba4b`.
- **REVIEW_MODE_AND_ACTUAL_PROVENANCE:** a separate current-run agent read
  the complete candidate and reconstructed its algebra and parameter order
  against the complete FNH30, RHI28, AHB and CPB v2 sources. This is written
  mathematical scrutiny, not formal verification.
- **SCOPE_CHECKED_AND_NOT_CHECKED:** the actual-hinge specialization,
  growing raw moments, coarse and fine faces, original source, true receiving
  secants, asymptotic full-mark constant, and conditional endpoint closure
  were checked. The signed estimate FGH26 is not established or certified.
- **VERDICT:** **NO_GAP_FOUND for the stated conditional reduction.**

## Most fragile steps reconstructed

The nonnegative label is the actual linear hinge
\(A_a=\delta^{-1}\operatorname{dist}(W,[a,a+1-\delta])\). Its drift comes
from RHI28 on the original folded law. It is not the raw field claimed to
be a martingale. The scalar minimization of
\(rA'^q-qA^{q-1}A'+(q-1)A^q\) over \(A'\ge0\) occurs at
\(A'=Ar^{-1/(q-1)}\), giving precisely FGH5. Its nonnegative remainder
is additional power convexity; the RHI tail reserve remains present.

The AHB envelope on the same upper-bounded-row path is
\(O_*\le C\alpha(1+\log R_*)R_*^\alpha\), with a fixed
\(\beta\)-moment of \(R_*\). For \(k\alpha\le\beta/2\), maximize
\((1+y)^k e^{-\beta y/2}\) to get
\(\mathbb E O_*^k\le(C\alpha k)^k\). CPB's global cutoff bound and
true exit probability give the separate \(R_j^{k\alpha-\beta}\) error.
Thus the high moment passage is legal at fixed \(\alpha,k\) before
the growing-power schedule is imposed.

The growing power would make a naive Lipschitz coarse perturbation
insufficient. The candidate instead retains fixed positive near-bit
submasses and directly minimizes their two weighted powers. This gives
the displayed positive coarse factor
\([1-O(\alpha/\delta)]^q\), whose limit is positive for its schedule.

Every loss vanishes on the same RHI middle interval. Output padding changes
no particle loss, so continuous gray receiving and middle jump receiving
have literally zero secant. Other first-gray receivers have a clipped jump
of fixed size and hence total probability \(O(\alpha)+o_j(1)\). The actual
high moment plus Cauchy--Schwarz gives \(\sqrt\alpha\) times a fixed power
of \(L\). This is one true receiver measure; no invalid summation of
fractional cohort masses occurs. True box overshoots are charged separately
at the fixed-parameter classical stage and vanish there.

The static fine face uses a decision interval covering **all** good raw
values at the current output. The enlarged decision range, the two-anchor
range estimate, and the exact sharp modulus justify that single interval.
Bad phase is priced by the real maximal moment. Bad observation noise is
independent of the original latent state and therefore factors against
the actual powered loss moment. Neither is a posterior density assumption.

## Full-mark asymptotics and parameter order

On a fixed normalized mark annulus the paired inverse-power increment,
multiplied by \(q-1\), differs uniformly from the paired log increment by
a quantity tending to zero as \(q\to\infty\). Uniform first and second
logarithmic derivatives give the quadratic small-mark majorant. Uniform
log shifts bounded by \(C|h|^a\), \(a<\sigma\), give an integrable limiting
tail. The supplementary polynomial-mixture ratio bounds the far tail by
\(C e^{2B_{\rm mix}/c}|h|^{(a+\sigma)/2}\). At fixed \(B_{\rm mix}/c\),
choose the annulus radius first and then \(\alpha\) small. This establishes
an asymptotic structural constant independent of that ratio, although its
validity threshold can depend severely on it. The candidate uses this
order correctly, and it removes the apparent circular dependence between
the desired fine exponent and the mark exponent.

The dilation term is left with its real sign and the current active decision.
No derivative of a minimized envelope is replaced by the derivative of a
fixed prior convolution. With \(r=T-t\),
\((r^{-\gamma}E)'=r^{-\gamma}(E'+\gamma E/r)\), confirming the sign
and both endpoints in the final conditional integration. The maximum
weight at the logarithmic fine floor is only a fixed power of \(L\),
so the positive powers of \(\alpha\) in source and receiving errors survive.

## Exact remaining obligation

FGH26 is a genuine additional native hypothesis, not a consequence of the
checked moments or Fenchel algebra. It compares the accumulated original
RHI and power reserves with the fast observation's auxiliary dilation on
the same law and all horizons. Arbitrary-prior dilation bounds and
replacement receiving laws are not justified by this audit. The conditional
reduction is sound at this review level; the unrestricted target remains
unresolved.

The companion note `../notes/native_power_law_fine_floor.md` develops a
stronger parameter schedule. It is separate new work and is not included
in this audit's frozen candidate verdict.
