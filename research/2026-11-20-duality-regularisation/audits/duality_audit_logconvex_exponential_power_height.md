# Independent audit of the exponentially damped power-height action

Date: 20 November 2026. Auditor: `/root/duality_bridge`.

Candidate read completely and reconstructed:
`notes/challenge_logconvex_exponential_power_height.md`, frozen Git blob
`32fc3367ce0557bbefd6806d04fc8d1f9f1547fe` (LX1--22 and its final
curvature/decay observation).

Verdict: **NO_GAP_FOUND in the declared bounded-stage auxiliary and
conditional native scopes.** The log-cubic coefficient bound is valid
but has since been strengthened by the signed posterior-variance identity
in `duality_hellinger_centered_score_no_log.md`, current exact source
`b4f1effbab70812ee7018ccef8cd7cf6eda44092`, V15--20. This audit does not
assert a strict history/coarse comparison or target theorem.

## Feature curvature and complete height convexity

For F(h)=exp(-tau h)(1+tau h)^(-p), direct differentiation gives
`q=-F'/F=tau[1+p/(1+tau h)]` and
`F''/F=q^2+p tau^2/(1+tau h)^2`. Hence the displayed
`delta=p/[(1+tau h+p)^2+p]` and
`chi^(-1)=1+2(1+tau h+p)^2/p` are exact. Neither has a positive
uniform lower bound at unbounded height.

The full observed Hellinger Hessian can be written

    E''=sum_i int T_i[a_i''-(a_i')^2/a_i]
                        +int (sum_i T_i a_i')^2/e.

Conditional Cauchy--Schwarz bounds `(a_i')^2/a_i` by the common
observation of `(F'^2/F)v_i^2`. This proves LX3 with the actual latent
strict weight F''-F'^2/F, and keeps the varying complete posteriors.
It licenses the same finite supporting/frame comparison, not an arbitrary
physical derivative of the Gaussian covariance.

## Exact variable source completion LX7--8

The identity

    (1-delta)/(1-delta/2)=1-chi

is the crucial factor. In the matrix Cauchy--Schwarz factorization of
LX7, dividing `(F'/F)^2` by 1-chi gives exactly
`(1-delta/2)F''/F`. Thus the current is paid by only the displayed
fraction of the ACTUAL continuous source; no upper ellipticity constant
is introduced in this step.

For each colour, minimizing its current plus paid source gives
`-Q e Delta^T A_i^pay Delta/16`. Summing the two colours cancels
`Q e Delta^T Abar^pay Delta/8` from the original matrix action and
leaves precisely `Q e Delta^T Abar^chi Delta/8`. The retained reserve
is delta/2 of the genuine continuous curvature, as stated. Extra
orthogonal/germ/revelation source is favorable and has its exact
positive BV secant; it is not assumed to satisfy a pointwise gradient
formula. This verifies LX8 on the actual KW filtration.

## Joint tails and the original weaker log-cubic bound

Because the Gaussian is independent of all latent heights,
`F(h) exp(tau h/2)<=1` and its Gaussian squared-score exponential
moment is finite at the stated coefficient 1/(8kappa). Cauchy--Schwarz
between the two observed colours gives the tail
`min(E,C M_raw exp(-t/2))`, including the unweighted original mass in
the prefactor. This proves LX10 without bounding an unbounded Hellinger
first variation pointwise.

Layer cake gives the height and score moments LX11. Under e dy,
Cauchy--Schwarz and conditional Jensen use a fourth height moment and
fourth score moment; their square roots give exactly
`C kappa E mathcal L^3` in LX12, including different colour indices.
The inverse-matrix bound LX13 follows from ellipticity and
`1/E_i chi<=E_i(1/chi)`. The uncentered conditional bound on R then
proves LX14. Spending half the weighted Fisher on that error gives
LX15, and the exact mirror antiheat is -bQ I. The source does not
pretend that a fixed b is less than the infimum of delta. Thus LX16
is a valid, though no longer optimal, complete upper certificate.

## The level comparison LX17 is valid

On the good output set, the two conditional probabilities of heights
below K mathcal L sum to at least one. Monotonicity of chi yields
`Abar^chi>=c_p lambda_* mathcal L^(-2) I` there.
On the complement, one of the upper-height probabilities exceeds 1/2.
LX10 gives its e-mass at most `C M_raw exp(-cK mathcal L)`.
The Gaussian tail bound restricted to this set uses the smaller of
that mass and the same original Gaussian-tail mass. Integrating it
gives `C kappa E_B log(e M_raw/E_B)<=C kappa E` for sufficiently
large fixed K. This proves LX17 and its correctly restricted antiheat
absorption condition. A global fixed-b absorption is not claimed.

## Native use, cap and coarse receiver

For `x log^3(e^4 M/x)`, the first derivative is L^2(L-3)>0 and the
second is `-3L(L-2)/x<0` on the used range L>=4. Its perspective is
therefore jointly concave. The native logarithmic-cubic averaging in
LX20 is legitimate. Conditional Jensen transfers the arithmetic bridge
to the original receiving feature, so its use of the endpoint classifier
preserves the actual full receivers and declared finite scale window.

For the concave cap, writing h=H/(1+epsilon H) gives
`dF(h)/d epsilon=-F'(h)h^2<=C_p/tau`. Integration proves LX21.
This is an endpoint-feature estimate; the candidate does not infer an
unproved uniform arithmetic-height cap rate from it.

The coarse bound LX22 uses RAW posteriors. Conditional Jensen first
gives F of each raw conditional height, the elementary product bound
`(1+tau h0)(1+tau h1)<=[1+tau(h0+h1)/2]^2` gives F of the mean,
and Jensen under the common measure gives the displayed mF(J/(2m)).
No rare future probability is moved into the receiver-height denominator.

Finally, a uniform curvature margin delta_0 implies
`q'<=-delta_0 q^2/(1-delta_0)`. Integrating 1/q and then q gives the
stated polynomial LOWER bound on F. Thus its claim that pure exponential
decay lacks such a uniform margin is correctly scoped.

## Stronger replacement and exact remaining task

The new signed identity uses
`int e R dot Delta=-int e(A1-A0):(V1-V0)` and
`int e tr(V0+V1)=2 tr(Kappa)E-2int e|Dlog e|^2`.
Therefore LX8 retains its ENTIRE weighted Fisher and pays the matrix
work by `Q(Lambda_*-lambda_*)tr(Kappa)E/4`, without an inverse-margin
factor or log-cubic charge. The exact antiheat -bQI and finite incoming
heat debit remain. LX17 still helps with the former on its stated
entropy range.

This improves the candidate rather than revealing a gap in its weaker
bound. The unresolved task is a strict estimate on that same total
signed package, with actual native source, geometry and all faces.
