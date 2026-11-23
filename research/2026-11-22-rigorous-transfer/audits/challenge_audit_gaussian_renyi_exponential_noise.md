# Independent reconstruction of GRE35

Date: 22 November 2026 UTC. Auditor: `/root/proof_challenge`.
Source: `../notes/contact_gaussian_renyi_exponential_noise_and_absolute_remainder.md`.
Exact source Git blob: **5fd4baace32789a24bf4ec6e8c0535bad0642962**.
Verdict: **NO_GAP_FOUND within the stated auxiliary scope**.

I read and reconstructed the complete source. It proves a direct
exponential-noise estimate, not a formal summation of GLM's constants.
The two strict parameter ranges and the countertests beyond them check.
Neither endpoint is settled. The prior and retained base remain fixed.

## 1. Exponential source moment and negative-power decoder

The last-crossing dyadic argument gives an exponential run weight
`2^(eta*d*n)`. After multiplying by the critical scale weight, the
remaining sum is geometric with ratio `2^(-(sigma-eta*d))`; its exact
strict convergence condition is eta*d<sigma. Small source logarithms
are paid linearly by the source deficit. The unit-ball source example
shows divergence at and beyond this SOURCE threshold, without asserting
the same endpoint behavior for the true posterior.

For a=epsilon/(1-epsilon), the required p0 exists exactly when a<sigma/d.
The displayed OU correlation satisfies
`rho^2=(1-p0)/(1+a)` and evolves p0 to -a. Scaling the input by
S=r/rho gives output noise variance K^2*r^2. The negative-power
inequality has the correct orientation: its right side is
`(E f)^(-a/p0)`, using f^p0>=f. Positive regularization and monotone
convergence handle zero values. Thus eta=a/p0 can be chosen below sigma/d.

The decoder Holder inequality gives A>=S^(1+a), where
`A=sum p_i*d_i^(-a)` and `S=sum p_i^(1/(1+a))>=1`.
Consequently S-1<=A-1, exactly (R9). Integrating one common decoder
before applying the source estimate is legitimate and retains the true
posterior and original latent prior. No color density floor is used.

## 2. Exponential original noise and its scalar comparison

At output y, the conditional expectation of
`exp(b_gamma*|Z|^2)` is exactly A_i/a_i, with
`b_gamma=(1-gamma^(-2))/2`. For c below sigma/[2(d+sigma)], gamma can
be chosen so theta=c/b_gamma is below sigma/(d+sigma), and then an
epsilon strictly between these values exists. Conditional Jensen is
in the favorable direction because theta<1.

In (R11), the majority term uses
`a_major log(M/a_major)<=min(a0,a1)`. Both terms are bounded by
`C m^(1-theta) N^theta [1+log(N/m)]`. The wider-prior Renyi
perspective is bounded below by
`c_epsilon n^(1-epsilon)N^epsilon`, where n>=m. The quotient is
therefore at most a constant times
`(m/N)^(epsilon-theta)[1+log(N/m)]`, uniformly bounded because
epsilon>theta. This proves the pointwise-scale comparison without
mistaking posterior noise for an unconditional Gaussian. The fixed
change of scale then gives (R4).

## 3. Threshold countertests

The two source atoms see a smooth minority bump of radius
rho=m^(1/(d+sigma)). The minority source pays at most C*rho^(-sigma)
per unit mass; the majority atom is a fixed distance away and sees at
most C*rho^d. Thus the complete receiving action has order at most
m^(d/(d+sigma)), for every d and 0<sigma<2. There is no source mass
on the bump's transition layer, so no unmentioned fractional-boundary
integrability assumption is needed.

At scales r in [1,2], both Gaussian profiles are comparable on a fixed
output ball, and Renyi uncertainty is bounded below by
c*m^(1-epsilon). This excludes extension beyond the stated threshold.

For the exponential-noise test, set L=log(1/m), rm=(2L)^(-1/2).
On the stated rectangle, the likelihood ratio is uniformly comparable
to one, including for r in the stated relative interval of length
order rm^2. The majority Gaussian density is comparable to
m*r^(-d), while the rectangle volume is order r^(d+1). Its actual
majority-source mass is therefore at least c*m*r. On that same event
`|Z|^2>=2L-C`, so the exponential factor is at least c*m^(-2c).
The logarithmic scale interval has length order rm^2. Including the
critical weight gives exactly
`c*m^(1-2c)*rm^(3-sigma)`. Division by the source action diverges
for c>sigma/[2(d+sigma)]; the logarithmic factor cannot alter the
strict power comparison. These examples do not decide equality at
either threshold and are not kinetic PDE counterexamples.

## 4. Absolute same-posterior Taylor remainder

For any fixed finite shift radius delta0 and any positive c in the
admissible range, a shifted Gaussian fourth derivative divided by the
unshifted Gaussian is a polynomial times a linear exponential in Z.
Young's inequality bounds it by C*exp(c|Z|^2). The paired Taylor
remainder is therefore bounded absolutely by
`C |w/r|^4 exp(c|Z|^2) g_(r^2)(y-v)`.

Integrating |w|<=delta*r against the original bounded row and stable
measure gives `C Lambda delta^(4-sigma)r^(-sigma)`. The true source
Brier square is bounded by log loss, so the same estimate applies to
both stated slopes. Equation (R4) pays the scale integral. The quadratic
matrix remains the ORIGINAL latent source-row moment. It is not fitted
after conditioning. Arbitrary r-dependence of a bounded row causes no
extra term, because no r derivative is taken. Finite-annulus limits
are justified by the resulting absolute domination.

This is stronger than the earlier signed remainder in its stated
source-classifier scope. It does not remove outer marks, create a
spatially convolved carrier, or pay a horizontal transport commutator.
The unrestricted target remains open.
