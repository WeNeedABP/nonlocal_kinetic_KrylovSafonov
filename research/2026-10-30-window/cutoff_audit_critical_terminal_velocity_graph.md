# Independent audit of the critical terminal velocity-graph theorem

Date: 2026-10-30. Auditor: /root/fixed_cutoff.

Reviewed source:
`scalar_critical_terminal_velocity_graph.md`, frozen git blob
`ecf6e60e5fc904a227ada3495850d37162c718cf`.

**Verdict: NO_GAP_FOUND in CEG1--5.** The endpoint zero-mass theorem
holds in the stated actual-law class. It does not give a quantitative
tube rate or a critical Holder cover of an arbitrary Borel conditional
velocity graph.

## 1. Conditional two-jump construction

The target increments -B_0 and 2B_0 at times 1/3 and 2/3 have net
velocity B_0 and net integrated displacement zero. Time and mark balls
of sufficiently small radius proportional to r control both errors
uniformly, and the mark balls are bounded away from zero.

For the finite-rate tilt, the compensator ratio is bounded above by a
finite constant depending on r, epsilon and the stable bounds; zeros
outside the selected windows are harmless. More explicitly, its
stochastic exponential satisfies

    Z_u <= exp(R_epsilon) max(1,C_r)^(N_u),

where N is the original count of marks larger than epsilon. A bounded
predictable counting rate implies the usual conditional exponential
moment bound for N. Taking any finite exponent greater than one proves
uniform integrability of the localized likelihoods and hence their
conditional mean-one property. This verifies the needed absolute
continuity directly without equivalence or a hidden stopping limit.

Under the tilted law, the large-jump compensator Q is deterministic.
The exponential generating-function martingales identify its Poisson
random-measure law, including independence from the retained initial
sigma field. They give exactly e^(-2)/4 for one correctly signed jump
in each window. Q is unchanged when the target sign B_0 is chosen from
the initial sigma field, because each window's prescribed mark law is
symmetric.

The small compensated martingale has no common jumps with the
likelihood and has no continuous covariation. It remains a local
martingale after the tilt; its unchanged bounded small-jump bracket
makes it square integrable. Doob's inequality gives a conditional
maximal error C epsilon^(2-sigma). Choosing epsilon after r makes this
error smaller than half the fixed auxiliary success probability.
Independence of the small and large noises is neither asserted nor
needed.

On the successful two-jump event, the likelihood has exactly two jump
factors and is bounded above by exp(R_epsilon)max(1,C_r)^2. This yields
the strictly positive original-law probability p_r. Suppression of
large jumps before shrinking epsilon occurs in the auxiliary law, so
there is no invalid subtraction of a polynomial noise error from an
exponentially small original-law event.

## 2. Drift conventions and normalization

The decomposition into compensated marks |w|<=epsilon and an
uncompensated finite large-mark sum is exact. The only compensation
removed is on the bounded annulus epsilon<|w|<=1, where increment
evenness makes its vector integral zero. No full-tail first moment is
used, so the argument covers sigma<=1 as stated. The new large-mark
intensity is even too, and hence introduces no physical drift.

Conditioning at t-h and applying the kinetic scaling
w=h^(1/sigma) what preserves the stable upper and lower bounds. The
Galilean shift removes the retained starting velocity and gives
d Xhat/du=Vhat with zero starting phase. It introduces no additional
martingale-problem hypothesis.

## 3. The critical graph calculation

For gamma=1/(1+sigma), the identity

    (1+1/sigma)gamma=1/sigma

exactly cancels the h powers in the spatial Holder oscillation. Choosing
B_0 with scalar component opposite to the normalized graph offset
makes their initial scalar separation at least one. The fixed radius
r(H) satisfying r+H r^gamma<1/2 therefore puts the whole successful
terminal box outside the graph, uniformly in h and the conditioned
phase. The graph may have an arbitrary vertical offset and may depend
on the fixed terminal time in a merely Borel way.

## 4. Why the fixed escape probability implies zero mass

The stable jump compensator has no deterministic-time atoms. Thus the
cadlag velocity has no jump at the chosen deterministic t almost
surely, and the terminal phase, and hence the graph event E, is
measurable with respect to F_(t-), up to completion. Along any
deterministic increasing sequence t-h_n tending to t,

    E[1_E | F_(t-h_n)] -> 1_E almost surely.

The same conditional probabilities are bounded above by 1-p_r for
every n. Since p_r>0 is fixed, P(E)=0. This is stronger than applying
the escape bound at one conditioning time; the proof explicitly uses
terminal measurability and arbitrarily late conditioning.

No rate of this martingale convergence is available from the argument,
so no uniform power-law tube estimate at the endpoint is inferred.

## 5. Local and occupation statements

For a fixed time and compact ball, the McShane extension in the metric
|x-y|^gamma gives a global scalar graph with the same finite Holder
constant and agrees with the original graph on that ball. Exhaustion
in R proves the local theorem. A time-measurable choice of these
extensions is unnecessary because the fixed-time argument is applied
separately; Borel measurability of the original graph event then permits
Tonelli for the occupation conclusion. Borel deterministic e(t) is
handled in the same manner.

Countable unions of the stated graph sets are null. This does not
extend to an arbitrary Borel graph by Lusin's theorem: ordinary Lusin
continuity supplies no fixed critical Holder modulus, even on a set
of positive measure. Obtaining such a countable cover from the PSH
conditional graph, or replacing it by a different actual-law trace
argument, remains a separate obligation.
