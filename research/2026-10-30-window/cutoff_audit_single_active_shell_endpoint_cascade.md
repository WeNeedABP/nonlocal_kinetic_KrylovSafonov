# Independent audit of the single-active-shell endpoint cascade

Date: 2026-10-30. Auditor: /root/fixed_cutoff.

Reviewed source:
`current_single_active_shell_endpoint_cascade.md`, final git blob
`f228a7724c948302ead2ce44aa9e49ace93f9601`.

**Verdict: NO_GAP_FOUND.** The construction gives the claimed common
null spatial endpoint carrier while only one shell is active at each
time and the global logarithmic row-square budget is arbitrarily small.
It is an endpoint diagnostic; strict preterminal occupation remains
absolutely continuous and no spatial occupation tag is produced.

## 1. Actual construction and the accumulating endpoint

On one active burst the lower additive density and accepted proposals
sum exactly to a0+epsilon theta cos(psi_j)rho(w/delta_j). The proposal
count has mean 2epsilon R_rho(b-a), independent of j. Since accepted
marks have norm at most delta_j and sum delta_j is finite, their entire
contribution has finite expected total variation and an almost sure
endpoint limit. The deterministic additive component has its usual
cadlag endpoint. Thus no unconstructed infinite recursive step is
needed at T.

Evenness holds for each phase row, not merely after averaging. Its
bounded-annulus drift correction vanishes. The residual proposal
variation has finite first moment, so its symmetric compensation
passes through the infinite sum. Smooth-test generators remain
structurally bounded and the finite-prefix identities pass to the
endpoint. The final choice K H_1<T also puts every displayed s_j
inside the admitted nonnegative-time construction.

At every time only one burst is nonzero. The exact substitution
w=delta_j z in the logarithmic square norm removes all powers of
delta_j. This proves the global bound in SAC1.1, not only a bound over
one dyadic mark annulus.

## 2. Single-burst conditional bias

The normalization identities are

    n_j H_j delta_j=1,
    n_j^sigma H_j^(1+sigma)=1,
    H_j delta_j^(-sigma)=1.

They give exactly the ETV Dynkin identity with constant term
-epsilon A_*/2 and oscillatory double-phase remainder. On the scalar
pre-burst flight, the double-phase damping is

    exp[-2^sigma A0(K^(1+sigma)-u^(1+sigma))],

bounded by the expression in SAC3.1 for u in the active interval.
The common lower-process/proposal coupling differs with expected count
at most epsilon B. Consequently its bounded double-phase expectation
differs by at most 2epsilon B. The stated epsilon and K choices put
the remainder below 1/4 and the initial Fourier term below
epsilon A_*/8, yielding the negative bias -epsilon A_*/4.

All these bounds are uniform in the incoming phase. The explicit
recursive construction has fresh future noise, so conditioning at s_j
is legitimate without a uniqueness theorem for arbitrary Borel rows.

## 3. Later bursts do not amplify the low-frequency error

After burst j the reference is scalar, represented by the same lower
additive process and acceptance threshold 1/2. The full cascade can
depend on its current state, but its disagreement probability per
proposal is still at most theta/2. Every resulting velocity difference
is explicitly counted. The common additive part cancels, and a burst-m
disagreement contributes at most H_m delta_m=n_m^(-1) to terminal
position. There is therefore no hidden stability estimate for a rough
flow and no full stable moment in SAC4.1.

A sufficiently large fixed lower bound on consecutive frequency ratios
pays every inverse-frequency tail bound simultaneously. The additional
recursive sparseness constraints only increase those ratios, so they
remain compatible with all previously chosen indices.

## 4. The adapted endpoint probes yield one common null set

For a fixed deterministic initial phase, the structural stable bound
gives a finite maximal beta moment for every
0<beta<min(1,sigma); the absolutely summable proposal variation does not
spoil it. The factor n_j K H_(j+1)<=2^(-j^2) then makes both the actual
endpoint/probe errors and their F_(s_j)-conditional expectations
summable almost surely.

Z_j is measurable at s_(j+1), so
Z_j-E[Z_j|F_(s_j)] is genuinely a martingale difference. Its bounded
second moment makes the series of these differences divided by j
converge; the averages therefore vanish. The summable errors preserve
the fixed negative limiting upper average of the endpoint cosines.

Distinct integer frequencies are orthogonal on the circle. The dyadic
averages have squared L2 norm 1/(2*2^m), a summable sequence, so their
Lebesgue-almost-everywhere limit is zero. The displayed Borel set A is
therefore null and carries the first coordinate of every actual
endpoint. Taking its product with R^(d-1) gives a d-dimensional null
carrier by sigma-finite Fubini.

The carrier is defined solely from the fixed frequencies and fixed
bias, independently of the initial phase or starting time. The recursive
acceptance construction is measurable in those data. Thus proving the
claim at every deterministic phase and then integrating proves the
same claim for arbitrary initial probabilities, without imposing a
moment on those mixed initial laws.

## 5. Strict preterminal equivalence and limitations

Every strict preterminal interval meets finitely many perturbed mark
shells. Their union has finite Levy intensity; the row ratios are
bounded above and away from zero. The two finite-rate likelihoods are
strictly positive true martingales, with zero finite-annulus drift
correction because both complete rows are even. This proves the stated
two-way path-law equivalence for the same initial law.

For positive scalar kinetic age, the characteristic exponent
integral |eta+r xi|^sigma dr is positive on the frequency unit sphere
and homogeneous of degree sigma. Its positive minimum gives an
integrable characteristic function and hence a phase density.
Convolution handles arbitrary initial phase laws, and equivalence
transfers absolute continuity to the preterminal actual marginals.
Fubini proves the preterminal occupation statement.

The paper's own inheritance distinction is accurate: SEC/FGC/KES
already establish stronger endpoint-segregation phenomena in other
scopes. The new restriction here is one active shell at each time and
the resulting arbitrarily small global logarithmic row-square budget.
All initial states in this construction share one carrier; it does
not manufacture opposite immutable spatial colors or violate an
all-time graph/occupation theorem.
