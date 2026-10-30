# Audit of the endpoint-weighted bridge flux and energy

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Audited corrected file: `root_endpoint_weighted_bridge_flux.md`, Git blob
`816b4fbec12fe4f69799c8a035574a5f46948465`.
Verdict: **NO GAP FOUND in the exact weak-current/energy identities and
finite BASE-channel scope stated in this corrected version.** The finite
base-channel qualification was made explicit during this audit. The
full discounted-cohort spatial-current or terminal-trace estimate remains
unproved.

## 1. Weak identity, sign, and both endpoint measures

For positive semigroup time, spectral calculus puts P_t b in the closed
form domain and in the operator domain as needed away from t=0. With
stationary time t=log u<0 and H_t=P_(-t)b, its derivative is -L H_t.
Symmetry gives

    d/dt integral p H_t phi = E(H_t,phi)
       = integral p H_t L phi + integral p grad H_t.tau.grad phi.

The two terms on the last line are respectively minus one and plus two
times the form pairing, so their sum has the correct sign. Replacing
phi(z) by phi(sqrt(u)z), and adding the derivative of this test, cancels
the OU drift exactly. The remaining terms are `.5 integral tau:D²phi mu`
and `integral grad phi.J`, where `J=p_u tau grad_y h_u`. Thus the strong
notation is `partial_u mu=.5 D²:(tau mu)-div J`, with the current sign
as displayed in EWB3. This is a distributional/form calculation; no
derivative of the Borel coefficient or endpoint weight is assumed.

The left endpoint is m delta_0 because h_u is bounded by one, its mass
is m, and the underlying dilation has second moment O(u). Strong L2
semigroup continuity at zero and continuous dilation give the right
endpoint b p dy. The incoming source has therefore not been omitted or
identified with the outgoing transverse receiver.

## 2. Quadratic and relative entropy energy identities

For the symmetric semigroup,

    -d/dt Var_p(P_t b)=integral grad P_t b.tau.grad P_t b p.

The spectral gap makes the terminal variance zero. Under u=exp(-t),
the spatial gradient contributes u^(-1/2) and du contributes u dt,
so the factors cancel exactly. This proves EWB7--8 with no extra factor
of two. Matrix ellipticity gives the stated ordinary norm bound, and
Cauchy--Schwarz gives the L1 current estimate; using the operator norm
of tau removes the optional dimension factor.

For the u^(-beta) refinement, integrate `exp(beta t)(-V'(t))`. The
boundary term at infinity vanishes because V(t)<=exp(-2 kappa t)V(0).
The resulting upper bound is
`[1+beta/(2 kappa-beta)]V(0)`, exactly EWB9 for beta<2 kappa.

For the entropy identity one may first use H_t+epsilon. Its logarithm
is an admissible weak-form test after a harmless constant subtraction,
and the chain rule gives

    -d/dt Ent_p(H_t+epsilon)
       =.5 integral |grad H_t|_tau²/(H_t+epsilon) p.

Integrate on time, use convergence to the constant mass at infinity,
and then let epsilon decrease to zero. The energy integrands increase,
whereas the bounded functions `(b+epsilon)log(b+epsilon)` and the mass
normalizations converge directly. This proves the exact equality EWB11,
including the zero-set convention, rather than only a one-sided energy
bound. Homogeneous entropy is nonnegative by Jensen and is at most
`-m log m` since b log b<=0. The uniform 1/e bound is therefore correct.

## 3. Physical scaling, mixing, and the essential rate convention

For l=q u and physical displacement sqrt(Q)y, the covariance is
`C=(Q/q)tau` and added drift is `(sqrt(Q)/q)tau grad_y log h`.
The inverse-covariance energy has a factor 1/q, exactly canceled by
dl=q du. This proves EWB14. Translation by the incoming velocity
introduces no term. Conditional mixtures are legitimate using the
convex matrix perspective `K^T M^(-1) K`, with M the actual summed
covariance-weighted population, or by retaining history as a parameter.
No separate averaging of incompatible inverse matrices is needed.

For an additional original-future weight, taking its conditional
expectation given the endpoint preserves its weighted endpoint
population. The audited endpoint-disintegrated attachment supplies
the required auxiliary independence. This assertion concerns the
endpoint population and associated conditional interpolation; it does
not replace the original physical future by a Markovian law.

The corrected EWB5 correctly bounds the rate of the finite BASE channel,
for example a fixed common-q band with an independent flag, on which
the unweighted endpoint law is p=f g. One then applies b and averages
against all base endpoints. Each such nonnormalized interpolation costs
at most 2/e, so compensation gives `2 Lambda_B T/e`. Predictable scalar
multiplication of both the population and its current multiplies this
energy linearly, giving the stated 1/h source-energy scale.

It would be incorrect to replace Lambda_B by the rate of only accepted,
endpoint-thinned atoms without another estimate: the conditional accepted
bridge is normalized by m, and its energy is `2 Ent_p(b)/m`, which can
grow like log(1/m). The corrected note expressly rules out this
interpretation and explains the base-Palm averaging when literal coins
are used. Thus the finite-channel bound has its required hypothesis.

This result pays only the added auxiliary birth current. It does not
turn its incoming point source into the outgoing transverse source,
remove the cohort death term, or estimate the old-cohort signed spatial
current. Those chronological and physical trace obligations remain.
