# Independent audit of the universal labeled stochastic partner identity

Date: 2026-11-02. Auditor: /root/signed_current.
Frozen source: `root_actual_entropy_stochastic_chain.md`, blob
`bd8d836d137b6a4711e26ef4ac6fa45b6b5ee3b8`.
Verdict: NO_GAP_FOUND in AES1--6 in the displayed scalar bounded-jump,
bounded-bracket, H6 and every-time nonatomic scope. This audit checks
the actual partner generator, observation limit, meeting identification
and random-interval normalization. It does not infer unweighted BV.

The complete WCP version `5bcb52cbbf46275b1e57798ebeffcb5b6f1038ca`
and inherited ADS version `7b5d1cdd99d7b06af79f1b7cb3ee35c0ca76d17a`
were read for this reconstruction. The scalar eta=1 semimartingale
structure is indeed inherited from ADS; the compact-entropy labels
and their actual source are the additional scope of AES.

## AEC1. The cumulative source converges without time regularity

Narrow continuity and uniform tightness of the spatial marginals on
the buffered compact time interval, combined with nonatomicity at
EVERY time, imply the uniform concentration modulus AES5. A sequence
of intervals with shrinking length but uniformly positive mass would,
after taking convergent times and centers, produce an atom in a limiting
marginal. Uniform tightness rules out centers escaping to infinity.

For compact smooth eta, paired second differences and the stable
upper bound give a deterministic uniform bound for the ACTUAL
history-dependent L_t eta. Thus its signed spatial source measure is
dominated in total variation by C_eta mu_t. Its cumulative function
therefore has the same uniform spatial continuity modulus. This is
why smoothing G_eta converges uniformly in space, essentially uniformly
in time; no continuity of the coefficient in time is being smuggled in.

For eta=v, L_t v=0 in the stated true-martingale bounded-jump scope.
Cauchy--Schwarz supplies the spatial modulus of U_v using the square
root of the mass-concentration modulus. The finite velocity moments
also bound U_v uniformly. Deterministic-time L2 continuity of V and
continuity of X give joint continuity of the cumulative functions.
Consequently AES8 is a deterministic uniform error bound, valid along
every first path, not merely at ordinary occupation points.

## AEC2. The partner source is present in the exact finite-observation identity

Apply the partner martingale formula to
eta(V'_t)F_e(x-X'_t). Position has no jumps and finite variation, so
there is no product jump correction between its CDF factor and eta.
Its transport derivative is -V'_t eta(V'_t)g_e(x-X'_t), and its entire
velocity generator term is exactly G_eta,e. This proves AES9 with
the correct sign.

For fixed e, the resulting cumulative function has an absolutely
continuous time derivative and a smooth spatial derivative. These
derivatives are locally bounded uniformly in x; for eta=v the displayed
second moment pays the V'^2 flux. The chain rule along the absolutely
continuous FIRST position is therefore legitimate. It gives

 dP_eta,e=E'[(V-V')eta(V')g_e(X-X')]dt.

The subtraction of the cumulative partner generator is essential.
Dropping it would make the claimed identity false for general eta.
Using eta and v eta, and then the ordinary product rule with the
continuous FV process P_eta,e, gives exactly

 V_t P_eta,e(t)-integral P_eta,e dV-P_(v eta),e(t)
      =E' integral (V-V')^2 eta(V')g_e(X-X')dt.

There is no factor 1/2: a conditional first/partner tube counts the
whole pair clock. WCP's 1/2 belongs to its subsequent symmetric
Monge--Ampere identification, not to this stochastic identity.

## AEC3. The stochastic limit supplies positivity before crossing identification

Uniform deterministic convergence of P_eta,e and bounded bracket
density give maximal L2 convergence of their stochastic integrals.
The endpoint product converges in the same supremum-L2 norm using
the first velocity's H2 bound. For compact eta, v eta is still compact
smooth; for eta=1 the separate v argument applies. The limiting
combination is continuous because its product and stochastic-integral
jumps cancel exactly.

For nonnegative eta, every observed tube is increasing. A uniformly
almost-surely convergent subsequence therefore makes the limiting
combination increasing and finite. Uniform limits of FV approximants
do not imply BV of each primitive P_eta, and AES does not assert that.

## AEC4. WCP carries the partner label and permits all random windows

On a fixed nonzero relative-speed band, the transverse change of
variables in WCP applies with eta(V') attached. Both velocities have
no jump at a meeting, as WCP proves by annular compensation and
independence of the nonatomic marginals. Hence the label's crossing
value is exactly eta(V'_r). Its bound by ||eta|| makes WCP's
subquadratic low-speed removal apply without any inverse-gap estimate.

WCP6--7 give uniform sixth moments of the whole nonnegative Gaussian
tube in the present H6 scope. The labeled tubes are dominated by that
tube. Their L1 convergence and this moment bound give Lp convergence
for every p<6. Conditional expectation over the independent partner
contracts these norms. A deterministic endpoint has no meeting atom
because the independent spatial marginals are nonatomic.

Equality at a countable dense set of deterministic times identifies
the conditional crossing cumulative with the continuous stochastic
version at every time: a right-continuous cumulative of a finite signed
measure, dominated by the finite positive total clock, is determined
by those dense values. Endpoint values are included. Thus the versions
are indistinguishable before any source stopping time is introduced.

Subtracting the all-time identity at tau and tau+h yields AES13. The
extra constant P_eta(tau) cancels by the ordinary stochastic cocycle
identity. This step retains the POSTsource V_tau as the frozen velocity
and does not condition a martingale on future receiving events. A
finite-rate source has finitely many births on each path, so no new
random-time exceptional-set problem is left.

## AEC5. The running-maximum estimate does not use BV of A

For any continuous adapted A starting at zero, M=sup|A| is continuous,
adapted and increasing. The bounded Borel ratio A/M, set to zero at
M=0, is predictable. With Y=integral(A/M)dV, stochastic associativity
gives integral A dV=integral M dY. The product formula with the BV
process M then proves

 integral A dV=M_h Y_h-integral Y dM,
 |integral A dV|<=2M_h sup|Y|.

Only M needs finite variation. The conditional maximal inequality
uses the actual bounded predictable bracket density after the true
stopping time, giving the displayed O(h) squared error. A future
normalization is multiplied in afterward via boundedness in probability;
it is never inserted as a predictable integrand.

Therefore the universal compact-entropy weighted-chain identity and
its freezing estimate are supported. Actual unweighted rank variation,
inverse velocity gaps, later ordinary graph traces, and the nonlinear
source entropy/current bound remain outside this theorem's conclusion.
