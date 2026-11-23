# Independent audit of ACD37: whole averaged copy and old-decision energy

Date: 23 November 2026. Auditor: `/root/proof_frontier`.
Candidate: `../notes/repair_annealed_gaussian_copy_dilation_and_hinge_energy.md`,
exact Git blob `b5bca306e9c93890bfcfb041b2de0dd6b20ba282`.
Verdict: **NO_GAP_FOUND in the stated scaling, whole-copy identities,
shape moments and fixed-covariance risk bound**. No closing current
estimate is obtained from these identities alone.

I read the complete candidate and re-read the full HCC37 source.
HPE37, SSM37 and the CFC/RTO construction have been independently
read and checked in this research window. The audit keeps the
physical prior and current fields fixed while differentiating the
observer distribution, as the candidate requires.

## Exact chart and whole-future scaling

The fixed terminal chart X+(T-t)V is constant along free motion.
A jump at u therefore enters through ((T-u)w,w). Under
r=(T-u)/tau and a=tau^(2/sigma)b, the Levy density contributes
tau^(-1) and the time differential contributes tau. The capped
variance becomes tau^(2/sigma)min(b,A_cap r^(2/sigma)). This proves
the full covariance-law scaling D3, including its kinetic position
factor. It is not a pathwise differentiation of retained marks.

For the coupled scaling law, differentiation gives A Gamma+Gamma A.
The Gaussian logarithmic derivative is exactly D7: the trace term
is -tr A and the two quadratic contributions are equal as scalars.
The fixed terminal chart is essential; replacing it by a varying
physical chart without its shear derivative would change this formula.

## Shape and domination

Choose two closed separated r intervals away from zero. For every
unit vector (x,v), the linear function rx+v is bounded away from
zero on at least one entire interval, uniformly after compactness.
This proves D6 with the minimum of the two capped-stable sums.
Their Laplace exponents grow as lambda^(sigma/2), so every inverse
moment exists. Bounded jumps and a finite small-jump first moment
give all positive exponential norm moments. Thus the claimed
positive moments of rho follow without any assumption on the
physical prior's phase moments.

In the terminal-block Gaussian coordinates, direct multiplication
gives ax|n|^2+av|s|^2+(av-ax)rho n.s, where ax-av=1.
This is precisely D9, with its negative cross sign. Since the loss
is bounded by four, D10 dominates the integrated derivative by
C(1+|rho|)/tau. It justifies observer differentiation on compact
positive-age intervals. These terminal coordinates are not HAC's
current physical velocity score.

## Entire copy, including its changed decision

The Poisson boundary derivative holds the terminal chart, prior,
and current heights fixed and removes the boundary variance mark
with its own-time cap. Bounded loss and the Gaussian L1 increment
control all small variance marks; the large marks have finite
intensity. Positive-age inverse covariance moments pass to the
full observer. Thus D11 and the scaling envelope derivative give
D12 with the stated negative sign for removed copy.

The finite-copy adaptation has already entered the optimized value
on the left side of D11. It is consequently included in D12 and
cannot be added to the dilation expression again. The identity is
after the actual observer average, not covariance by covariance.
The potentially indefinite dilation quadratic at an individual
covariance is consistent with nonnegative averaged addition current.

## Energy identity and risk-scale entropy bound

Differentiating the balance gives
Gamma^(-1)v-M grad(theta)=0, proving the sign and denominator in
D14. The positive auxiliary feature masses provide local strict
monotonicity, so the weak chain rule at hinge thresholds suffices.
Integrating -div(AeK) against the old loss gives
2(Av).Gamma^(-1)v/M, exactly D15.

For the whitened v, Cauchy--Schwarz with the active indicator gives
D16. At most one hinge is active at each source, so its squared
signed amplitude is exactly the old loss. The same observation
gives (2A_pair)^2<=M F_y in D17. The measure with density
1_active F_y/M relative to mu K has total mass F and density at
most four. Hence its full Gaussian-noise entropy split gives
F log(C/F), proving D18 with the remaining factor 1+|rho|.

Output cutoffs introduce only own-noise terms Ae, whose Gaussian
moments are finite; their boundary contribution tends to zero.
No first moment of the source location is needed for this step.

Finally, D19 follows exactly from the two full hinge pair marginals.
It transfers this whole averaged copy to the OLD pair without
postulating a receiving-covariance physical history. The remaining
shape/noise multiplier is real: rho is not claimed monotone, and
D18 has logarithmic power one before observer averaging. No
subcritical Osgood estimate or payment by the native reserve is
implied merely by this risk-scale bound.

No correction to the frozen candidate is requested.
