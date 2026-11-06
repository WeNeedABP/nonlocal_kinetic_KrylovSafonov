# Independent audit of the correlated two-phase reset obstruction

Date: 2026-10-26, completed at approximately 22:28 UTC.
Reviewer: `/root/assignment_coupling`.
Result: **NO_GAP_FOUND within the specified global fixed-torus architecture.**
Frozen source: `correlated_joint_riesz_code_reset_obstruction_20261026b.md`,
Git blob `d857d21084d4e31646cac5f35e153e2a8e6352ae`.

The complete JRC1--6 source was independently reconstructed. The argument
excludes persistence of its particular near-perfect correlated Riesz
family under one common original stable-comparable kernel. It does not
prove general full-phase mixing, local killed-law mixing, a posterior
energy upper bound from solution colors, or the target theorem.

## Fixed phase space and actual residual law

With X'=-V, both X+rV and X-(T-r)V have zero continuous transport
derivative. Their jump increments are respectively r w and -(T-r)w.
For each r the unwrapped transformation is invertible; nevertheless its
torus quotient discards real lift cells. JRC explicitly assumes that the
entire common coefficient depends periodically only on these TWO fixed
phases (and r,w). In the stated explicit finite-shell construction, or
an existing Markov family with the asserted decomposition, this gives
the required common torus transition family. Merely observing torus
coordinates of a general physical kernel would not give that family.

The source uses a global unstopped process, keeps epsilon fixed, and
excludes physical boundary killing. These restrictions correctly address
the potential hidden-cell defect. Deterministic changes of integer
frequencies and phases preserve the same quotient; changing its base
period or retaining arbitrary physical x,v dependence would not. The
claim concerns torus-label distinguishability only.

On [P,2P], lambda |w|^(-1-sigma) >= lambda(2P)^(-1-sigma)=q_P.
Thus the removed finite channel has exactly rate gamma=q_P P and the
uniform increment law specified in JRC3. The remaining measure is
nonnegative. This channel is asymmetric, but lies away from zero. Its
removal is an ordinary bounded compound-Poisson generator perturbation.
Equivalently, the residual compensated Levy representation includes
the corresponding finite compensating drift. The source explicitly
retains this correction, and does not claim that the residual remains
increment-even. It does retain all unremoved original small jumps.

## Fourier identities and uniform constants

At each digit a mode selects zero or one of the four signed axis
frequencies. If two such representations were equal, their highest
differing digit would dominate the sum of all lower differences because
n_j > 4 sum_(i<j)n_i. Hence representations are unique. In particular
the constant coefficient is one and no nonzero diagonal mode (k,k)
occurs. Positivity follows from 1-2 eta >= 1/2.

The same dominance argument with the extra one or two test cosines
proves all JRC2 moments: each cosine has mean +/-eta/2 and second
moment 1/2; the same-digit cross moment is zero; different digits
factor at the level of these second moments. Therefore

    E S_N=+/-eta N,
    Var S_N=N(1-eta^2).

No probabilistic independence of the digits is used. Chebyshev applied
to the sign decoder gives the error and normalized-TV lower bounds
exactly as stated. Here TV means sup_A |mu(A)-nu(A)|, bounded by one
for probability laws.

For theta in [1/3,2/3], a mode whose largest digit is j satisfies

    |theta k-(1-theta)l|
      >= n_j/3 - (2/3)sum_(i<j)n_i > n_j/6.

Uniform averaging on u in [2pi,4pi] has multiplier
exp(i 3pi z) sinc(pi z), so its magnitude is exactly JRC3.2.
At largest active digit j, the total squared coefficient mass is
eta^2(1+eta^2)^(j-1). Since n_j>=4^(j-1)n_1 and eta<=1/4,
Parseval gives the explicit bound

    ||R_r p_+ -1||_2^2, ||R_r p_- -1||_2^2
       <= [9216/(239 pi^2)] eta^2/n_1^2.

Consequently

    TV((p_+ H)R_r,(p_- H)R_r)
       <= [96/(pi sqrt(239))] eta/n_1.

The bound is uniform in the digit count, allowed phases, and central
time. Actual-law approximation contributes exactly 2 delta by Markov
TV contraction. There is no unproved density bound for a residual
propagator in this step.

## Last-reset identity and persistence inequality

The state-independent rate-gamma proposal clock can be independent of
the residual construction. Conditioning on its last point in [s,t]
leaves the FULL original law immediately before that point and the
common residual law afterward. This is precisely JRC4.1. It does not
replace the pre-reset law by a no-reset-conditioned Riesz prior, and
it does not require the residual law to preserve Haar or contract L2.
Ordinary Markov contraction in normalized TV suffices.

Thus, with beta=2(1-eta^2)/(eta^2 N_*)+2 delta,

    (1-q)(1-exp(-gamma Delta))<=beta.

If q<=1/2 and beta<=1/4, then
gamma Delta<=2 beta/(1-q)<=4 beta. This verifies JRC4.4, including
its dependence on eta. On Delta=T/3 the exact prefactor is

    gamma Delta = lambda/[3*2^(1+2 sigma)*pi^sigma]
                   *T^(1+sigma)*epsilon^(-sigma).

This verifies the intrinsic-scale inequality JRC4.5. The assumptions
are the Riesz approximation at almost every read time and at the
endpoint; a bound on the number of finite deterministic refreshes is
not needed. A family that encodes its label in modes near the moving
resonance line or in discarded lift cells is outside the conclusion.

## Posterior-energy clause

For equal label priors and post-reset TV D_R, the optimal binary Bayes
classification error is (1-D_R)/2. Its squared-loss Bayes variance is
at least half that error. Therefore every measurable destination
predictor, including the chosen current-posterior version m(Z'), has
squared loss at least (1-D_R)/4. The elementary square inequality

    |I-m(Z')|^2 <= 2|I-m(Z)|^2 + 2|m(Z)-m(Z')|^2

proves JRC5.1 with its exact constants. No absolute continuity of the
destination law relative to the current law, and no privileged
posterior version on a null set, is required. The current decoder
gives B_pre<=e_*+delta. Thus q<=1/2 and e_*+delta<=1/32 indeed force
the reset increment energy to be at least 1/32. Multiplying by the
actual subchannel rate gives the claimed original jump-energy lower
bound. An independent upper budget for this SAME torus posterior is
still needed to use that clause in a solution-color argument.

No source repair was required. All claims above remain restricted to
the frozen source's global, fixed-period, common phase-Markov law.
