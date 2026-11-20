# Independent audit: conditional-cohort observation norm

Date: 2026-11-19. Reviewer: `/root/kinetic_mollification`.
Verdict: **NO_GAP_FOUND** in the stated linear observation estimate,
ordinary-norm limitation, and focal fixed-time singularity consequence.

Frozen candidate:
`notes/duality_conditional_cohort_observation_bound.md`, blob
`cff425112c5ef4cb4d162e2c87bf4cccf7bfb460`.

The complete candidate, its actual-law power-gap source
`313608cd14c93c4b315d7c86b9baedff3897aed7`, and the moment-free
same-history chain rule `bb632972dbebb263347657c1781e4b8b36f2831e`
were read. For the focal consequence, the complete HPS source
`8f244906d70a0c2a365decf155a6e44f2c2261c4` and both matching audits
`e46d8b275a618e469bc8e4825b1a031e2ffdcf5f` and
`1fc903ca6bb5f8b6101983b27b4e517ccd49129c` were read at the pinned
repository main. This audit accepts their specified actual HLP/HLS
focal lift as the inherited existence input; it does not construct a
new martingale solution from a forward equation.

## 1. Conditioning and normalization

Conditioning on a standard Borel record measurable at the deterministic
restart preserves the shifted stopped martingale identities for almost
every conditional law, by disintegrating a countable determining family.
The original predictable row retains its evenness and pointwise bounds.
The maximum-gap theorem allows precisely this predictable-row scope and
does not require a Markov coefficient after conditioning. Every P^a has
mass one, so its right side is the common (1-eta)F_delta. This verifies
K1 without an extra factor from the cohort mass.

The stopping-time restart comment has the correctly limited meaning:
one conditions the already existing future and its shifted record.
It does not infer a strong Markov family or future-survival conditioning.

## 2. Exact weighted Cauchy inequality

For fixed output and forecast c, put f_a=S_cP^a and g_a=Jf_a>0.
Then

    (int chi(a)f_a beta(da))^2
       <=(int g_a beta(da))
                       (int chi(a)^2 f_a^2/g_a beta(da)).

All terms in the right integrated inequality are nonnegative. Tonelli
and K1 give exactly K2, with the norm int chi^2 d beta. A finite beta
and chi in L2(beta) also give finite total variation for the signed
weighted phase measure, so its Gaussian observation is legitimate.

For the immutable bit, include that bit in the original past record.
The identity f^chi=f(u-pi) and
int chi^2 d beta=M pi(1-pi) produce K3 with every factor unchanged.
No output-dependent recoloring is made.

## 3. The reference mismatch and the constant-row diagnostic

The left norm contains W f/g multiplying the ordinary prediction
weight f. An upper integral bound for this multiplier cannot provide
a lower bound on the set carrying a selected color variance. The
potential J is an artificial observed-velocity translation. Pulling it
back through y=X+cV gives the original displacement (-cw,w), including
its spatial component. Thus the stated composition warning has the
correct carrier and sign.

For the constant-row example at t=theta h, the random forecast shift is

    int_0^t (t-s+c)dL_s,       |c|<=h.

Its stable scale is at most C h^(1+1/sigma). The Gaussian forecast
error has exactly the same order h epsilon. Both tend to zero, uniformly
over the forecast interval. The sign classifier for starts at -1 and 1
therefore has error tending to zero. Conditional-expectation optimality
then makes the ordinary prediction variance tend to 1/4. This is fully
compatible with K3 and rules out the indicated immediate ordinary-norm
contraction inference. It does not rule out a long communicating strip.

## 4. Focal spatial singularity

HPS gives a single actual operational path law with purely singular
du Law(Y_u) occupation. Choose a Borel null carrier. Fubini supplies
positive deterministic times u* at which both its section is Lebesgue
null and Law(Y_u*) is carried there. The clock

    T=[(1+sigma)u*]^(1/(1+sigma)),
    tau(t)=int_0^t (T-s)^sigma ds

indeed satisfies tau(T)=u*. The inherited actual focal lift has a finite
terminal V_T and X_T=Y_tau(T). At a deterministic operational time there
is almost surely no jump, since the jump compensator is absolutely
continuous in operational time; this also identifies the left terminal
limit with Y_u*. Thus the displayed singular spatial marginal follows.

The smooth compact initial phase density is h(x+Tv)g(v), with independent
smooth compact initial velocity. The stable bounds remain the fixed
HPS tuple. Its preterminal spatial density bound C/(T-t) is entirely
compatible with the one-time focal singularity. Neither phase occupation
singularity nor this deterministic-time spatial singularity is a
classical Hölder counterexample or a spatial occupation obstruction.

## 5. Scope of the audit

The new K2 estimate is a genuine linear estimate for arbitrary original
past cohorts, conditional on the audited actual-law maximum-gap input.
It does not supply a summable physical-time color contraction, an ordinary
chi-square contraction, or a fixed-time spatial-density theorem. The
candidate keeps all three distinctions explicit.
