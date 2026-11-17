# Root audit: triangular kernel and midpoint copy

Date: 2026-11-17 UTC. Auditor: `/root`.
Source read completely: TIS26 v1,
`../notes/fourier_triangular_kernel_sector_and_midpoint_copy.md`,
Git blob **e0622fac3edaf66500416abf328696e2f42397ea**.

## Verdict and independence

**NO GAP FOUND at the original bounded-even-row, birth-measurable-label
scope.** The critical information clock and literal source remain open.
The Fourier worker derived this general stable-kernel sector while the
root separately computed the order-one Cauchy specialization in CTE26.
This audit reconstructs TIS's general proof; it is not an independent
discovery claim about the shared midpoint method.

## Reconstruction

1. Stable scaling reduces TIS5 to unit time and unit shift scale. For
   small marks the relative gradient bound gives both comparability of
   the endpoint kernels and a difference bounded by `C|w|p_1(z)`.
   The resulting radial integral is finite precisely because sigma<2.
   For large marks the quotient is at most the sum of the two kernels.
   The incoming convolution is bounded by the same Student tail: on
   `|w|<=|z|/2` use the tail of the kernel; on its complement use the
   tail of the Levy density and the unit kernel mass. The bounded-z
   region is immediate. Thus the estimate retains incoming remote
   mass and all marks, with no comparison theorem for the physical row.

2. At a fixed latent state, the involution `(y,w)->(y+tau w,-w)`
   exchanges K and K' and reverses d. It leaves q unchanged by ORIGINAL
   increment evenness. Conditional centering at the two outputs gives
   `E[(K'-K)(F-(u+u')/2)]=(m+m')d/2`. This confirms the sign and
   normalization in TIS9--10. The base and the immutable label remain
   the same throughout the involution.

3. With `M=(m+m')/2` and
   `J=E[(K'-K)^2(F-(u+u')/2)^2/(2(K+K'))]`, weighted Cauchy gives
   coefficient R, since the factor two from the arithmetic endpoint
   weight cancels the bound `|q-a0|<=R/2`. Integration uses
   `int M d^2=int m d^2`. Hence the physical current is bounded by
   `-a0 D2+R sqrt(D2 J_total)`, as claimed.

4. The midpoint residual square is at most the average of the two
   endpoint residual squares. Their integrals are equal under the same
   involution. Applying the pointwise triangular-kernel estimate at
   each latent center proves `J_total<=C G2/(theta tau)`. The full
   latent deficit is essential here. The adjacent-copy replacement is
   neither made nor justified; the root has also read AIG26 completely.

5. Reverse copy contributes `+theta D2`. With `theta=a0/2`, one Young
   inequality leaves `-theta D2/2` and costs `R^2 J_total/(2theta)`.
   Thus the displayed dissipation is `-(lambda+Lambda)D2/8`, and the
   remaining coefficient is a dimensional constant times
   `((Lambda-lambda)/(Lambda+lambda))^2/tau`. Allowing `q-theta` to be
   signed is legitimate algebra in the difference of two genuine
   positive-law generators. It is not a lower bound for a residual law.

6. Reweighting the common actual law by the immutable birth variable
   `F+s`, with label `F/(F+s)`, preserves the common row. Positive
   Stieltjes integration gives the directed Bregman dissipation, exactly
   as checked in ISC26 and the independent CTE audit. Constants do not
   depend on s, gamma, or total finite base mass. Positive-age paired
   generator bounds and the bounded perspective derivatives justify
   the integrated weak chain and full-mark limit; no velocity first
   moment or coefficient derivative enters the focal cancellation.

## Scope retained

TIS is not a theorem for the unbounded, non-even natural ground row.
That row requires ISC's separate tempered-copy argument. The exact
incoming term remains `h^-1[G(mu)-G(B)-int b D_gamma(v,u)]`, at the
current predictor and literal source. A nonzero constant times G/tau
does not supply the divergent reciprocal amplification integral needed
by GAC. TIS does not claim native communication, a spatial density,
or a resolution of the target.
