# Whole-note audit of the log-periodic shared-label obstruction

Date: 2026-10-25. Reviewer: `/root/rank_spread/audit_fractional_rank`.
Verdict: **NO_GAP_FOUND** for the stated elementary/probability obstruction.
This is an independent LLM mathematical audit, not formal verification or
external expert certification. It does not certify a target counterexample.

## LLA1. Frozen source and provenance

I read the whole candidate
`logperiodic_tail_label_obstruction_20261025b.md`, Git blob
`b98ede9dad62f8f5456276d4a40c00363e44e007`, and independently reconstructed
the tail-map density, uniform phase variance, heat-martingale identity,
and squared-label comparison below. The exact original target and the
TTC/LTB constructions had been read in full during previous audits.

The author is `/root`; the review was requested through `/root/rank_spread`.
I had the candidate and its stated intended obstruction throughout the
review, so this is not a blind review. I did not modify the candidate.
No numerical experiment, external source, or unproved regularization
theorem is needed for the verdict.

## LLA2. LTL1: a single admissible map and kernel

The function g is measurable, even, and lies between 1-epsilon and
1+epsilon. Thus its integral from zero is odd and absolutely continuous,
and for y>x it satisfies

    (1-epsilon)(y-x)<=T(y)-T(x)<=(1+epsilon)(y-x).

This proves strict monotonicity and global bi-Lipschitz continuity without
requiring a derivative at zero. For z>0, differentiating

    z[cos(omega log z)+omega sin(omega log z)]/(1+omega^2)

gives exactly cos(omega log z). The expression tends to zero at zero,
so the displayed formula in LTL1 has no omitted integration constant.
Its odd extension is the asserted formula for z<0.

The change of variables w=T(z) gives the pushed-forward density
`c_sigma |z|^(-1-sigma)/g(z)`. For nonzero z all the functions involved
are smooth, so this formula can be defined at every w!=0, not merely
almost everywhere. Oddness of T and evenness of g imply evenness of K.
Since `1-epsilon<=|T(z)|/|z|<=1+epsilon`, multiplying the density by
`|w|^(1+sigma)` proves the two displayed ellipticity constants exactly.
These constants are fixed positive finite numbers for any fixed epsilon
and sigma. The example is a single additive admissible kernel.

For x>0 the upper tail of the pushed-forward measure above T(x) is
`c_sigma x^(-sigma)/sigma`. Therefore its monotone tail-transport map
relative to this same reference stable measure is exactly T. There is
no change of map between the different Gaussian scales.

## LLA3. LTL2: reconstruction of the fragile uniform-in-phase step

For G standard normal, the density of Z=omega log|G| is explicitly

    f_Z(z)=sqrt(2/pi)/omega
             *exp(z/omega-exp(2z/omega)/2), z in R.

It is continuous and strictly positive at every real z. The variance
of cos(theta+Z) is a continuous 2pi-periodic function of theta, by
bounded convergence. It is strictly positive for each theta because
cos(theta+z) is not constant on the full support of Z. Compactness
therefore already proves a positive uniform minimum.

The proposed explicit lower bound also checks. Reduce theta to [0,2pi]
and let I_+ and I_- be intervals of radius pi/6 centered at -theta and
pi-theta respectively. Their union lies in

    C=[-13pi/6,7pi/6].

Let m_omega=min_C f_Z>0. Each interval has probability at least
`p_omega=(pi/3)m_omega`. The intervals are disjoint, and cos(theta+Z)
is at least sqrt(3)/2 on I_+ and at most -sqrt(3)/2 on I_-. If Y,Y'
are independent copies of this cosine, the two ordered events
`{Z in I_+, Z' in I_-}` and its reversal give

    Var(Y)=(1/2)E[(Y-Y')^2]
       >=3 P(Z in I_+)P(Z in I_-)
       >=3 p_omega^2>0.

This constant is independent of theta. Since
`g(sqrt(q)G)=1+epsilon cos((omega/2)log q+Z)`, it proves the claimed
lower bound for every q>0. The upper bound follows from
`Var(cos(theta+Z))<=1`. Neither independent shell data nor independence
between different q values has been used.

## LLA4. LTL3: conditional heat martingale and exact information cost

Here q is first held deterministic and the filtration is the usual
Brownian filtration. The Markov property gives

    E[g(B_q)|F_r]=P_(q-r)g(B_r), 0<=r<q.

Although g need not be continuous at zero, it is bounded measurable.
The heat extension is smooth for r<q, and the backward heat equation
cancels the drift in Ito's formula. Up to q-eta the martingale therefore
has stochastic differential

    dM_r=partial_z P_(q-r)g(B_r)dB_r.

Ito isometry gives

    E integral_0^(q-eta)|partial_z P_(q-r)g(B_r)|^2dr
       =E[(M_(q-eta)-M_0)^2].

As eta decreases to zero, the bounded conditional-expectation martingale
converges in L2 to g(B_q). This follows from the Brownian filtration's
continuity at the fixed terminal time; one can also use continuity of g
away from zero and P(B_q=0)=0. Monotone convergence on the nonnegative
integral gives exactly Var(g(B_q)), with no terminal derivative of g
needed. The uniform lower bound from LLA3 now proves LTL3.

To check that this is the correct label, define the actual tail-map
interpolation `N_r=P_(q-r)T(B_r)`. T has linear growth and is Lipschitz,
so differentiating its heat extension gives

    dN_r=P_(q-r)T'(B_r)dB_r
         =P_(q-r)g(B_r)dB_r=M_r dB_r.

Thus M is the volatility label in operational Brownian time r. For
`m(r,z)=P_(q-r)g(z)`, positivity is preserved by the heat semigroup:
`1-epsilon<=m<=1+epsilon`. Consequently

    4(1-epsilon)^2 |partial_z m|^2
       <=|partial_z(m^2)|^2
       <=4(1+epsilon)^2 |partial_z m|^2.

Evaluation at B_r and integration prove the candidate's assertion about
the diffusion coefficient m^2. It is a chain-rule comparison, not an
assertion that m^2 is a martingale.

## LLA5. Scale summation and exact scope

Every deterministic q has the same positive lower bound. Summing at
`q_j=2^(-2j)` therefore gives the stated lower bound proportional to J,
even if all labels are defined using the same Brownian path. Integrating
the nonnegative cost against dq/q over (delta,1) gives the logarithmic
lower bound. Its measurability is immediate from its variance expression,
which is continuous in log q.

The time and derivative normalization matters. The checked charge is

    integral_0^q E|partial_z P_(q-r)g(B_r)|^2dr,

in operational Brownian time, followed by an unweighted logarithmic-q
sum or dq/q integral. Rescaling to a unit Brownian interval, weighting
scales by an actual Palm law, or inserting an additional physical-time
identity can change the relevant factors. The candidate explicitly
does not claim that those differently weighted quantities diverge.

The example therefore refutes exactly the proposed implication from
boundedness and shared origin of T' to a uniformly summable unweighted
logarithmic-scale label-information charge. It does not contradict the
TTC heat-martingale representation, TTC/LTB inverse-spread estimates,
or conditional-iid structure. Because its kernel is additive, it also
provides no irregular-solution family and no refutation of projected
occupation or the original Holder estimate. The stated scope is sound.
