# Audit of coherent small-power stability under adapted completion

Date: 20 November 2026. Reviewer: `/root/kinetic_mollification`.
Candidate read completely:
`notes/duality_coherent_small_power_adapted_completion.md`, exact
blob **c9ff4113267ab2d5880ee80abfd58efbbc5799fb** (**CAG34**).
The complete AGC34 v2 source was re-read and its bytes checked as
**3fd2b49cfab2c41890221c7e8453b9ba2663cdc8**. This is an audit of
the stated conditional fixed-observer theorem, not of a new native
reset or a full theorem-resolution claim.

## Verdict

**NO_GAP_FOUND** in CAG1--10 with their stated genuine law, terminal
height, source-budget and causal completed-clock hypotheses. CAG11
correctly retains the reset obstruction.

## Checks

The pointwise two-height sum barrier survives the same concave cap
and the same conditional expectation. The maximum of u^(-p)+v^(-p)
under u,v>=1 and u+v>=K is 1+(K-1)^(-p), giving CAG3. In CAG4 the
initial own-colour feature is a lower bound for the initial total
feature, even though the two heights are defined on one common
carrier. Jensen uses the actual annealed own-height mean; it is not
conditioned on a rare clock event. The complete convex birth therefore
has exactly the stated endpoint Jensen bound, including an initial
germ and any orthogonal/revelation curvature.

The matrix log-determinant identity CAG7 needs no simultaneous
diagonalization: for a positive finite-variation covariance,
`d logdet Sigma=tr(Sigma^(-1)dSigma)`. With dSigma=-dB, the integrated
trace is the stated log ratio. The Loewner bounds imply the pathwise
upper bound n log((Lambda+c)/c), independently of clock shape.

For the current estimate, positivity of the joint bracket gives
`h^T Sigma^(-1)h<=v tr(Sigma^(-1)A)`. The exact L1 Gaussian
directional derivative is sqrt(2/pi) times the square root of this
quadratic form. Combining it with
`(F')^2/F''=[p/(p+1)]F<=p/(p+1)` and
`B_cont=(1/2)int F''v` yields precisely
`2/sqrt(pi) sqrt([p/(p+1)]L_c mathsf B_i)`. Summing the two colours
gives the 2sqrt(2)/sqrt(pi) constant in CAG9. The positive source
has exactly its original total mass, because every kernel integrates
to one. All Cauchy factors live on the original path/bracket carrier.

Revealing the permitted clock as a common output tag does not alter
this proof: the trace bound is pathwise, while the actual source
budget is averaged over that tag. Forgetting it contracts the L1 norm.
No conditional independence between height and actual bracket is
used. No pointwise gradient is substituted for a merely semimartingale
height.

For the coarse lower component, AGC's exact inverse-height Gaussian
factor tends to one at fixed positive c and fixed coarse clock event
as p decreases to zero. Deleting large conditional means still costs
their original annealed probability. The claimed improvement removes
the inverse-power penalty on that fixed rare event, not its probability.

Finally, CAG9 is an observation stability estimate with the complete
accumulated covariance deficit. The terminal covariance need not tend
to zero, even as c decreases to zero. The candidate expressly retains
the complementary matrix reset CAG11 and does not use the native fine
classifier on a fixed coarse observer. That limitation is material.
