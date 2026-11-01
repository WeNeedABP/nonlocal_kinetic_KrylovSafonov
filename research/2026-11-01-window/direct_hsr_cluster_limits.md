# Separated clusters and the fixed-shape scale channel

Date: 2026-11-01. Author: `/root/direct_route`.
Status: elementary exact identities and asymptotic bounds. These exclude
two particular proposed counterexample mechanisms; they do not establish
the general-dimensional heat-scale comparison or the kinetic target.

Use HSR's covariance-q Gaussian convention and 0<alpha<1 throughout.
Write E(m,r) for the minimum whole-q direct energy over extensions of
the colors on a finite atomic support, and L(m,r) for the whole-q heat
posterior variance. Thus B_min=E-L.

## CL1. Fixed separated clusters cannot improve their active internal ratio

Fix distinct cluster centers c_k in R^d, positive masses a_k summing to
one, and finite internal probability priors

    nu_k=sum_i p_(k,i) delta_(u_(k,i)),

with fixed bounded real trace colors r_(k,i). At scale epsilon>0 put

    m_epsilon=sum_(k,i) a_k p_(k,i)
                              delta_(c_k+epsilon u_(k,i)).

For sufficiently small epsilon the clusters are disjoint. Then

    E(m_epsilon,r)=epsilon^(-2alpha)sum_k a_k E(nu_k,r_k)+O(1),
    L(m_epsilon,r)=epsilon^(-2alpha)sum_k a_k L(nu_k,r_k)+O(1). (CL1)

The constants can depend on the fixed finite cluster configuration,
alpha,d, and the color bound, but not epsilon. If the sum of internal
losses is positive, it follows that

    B_min(m_epsilon,r)/L(m_epsilon,r)
       -> sum_k a_k B_min(nu_k,r_k) / sum_k a_k L(nu_k,r_k). (CL2)

This is the L-weighted average of the active internal B/L ratios.
Simply replicating a finite bad configuration at arbitrarily small,
well-separated scales cannot make its ratio worse.

### Stable energy proof

For any common raw extension R(y), its energy is the sum of the
individual cluster energies. Taking an infimum gives the exact lower
bound

    E(m_epsilon,r)>=epsilon^(-2alpha)sum_k a_k E(nu_k,r_k).

For the upper bound choose mutually disjoint fixed balls B_delta(c_k)
containing their respective shrinking supports. On that ball use the
optimal bounded stable-posterior extension for the kth cluster, scaled
by epsilon; outside all balls use any constant in the common color
range. For a source in cluster k, its integral over its own ball is
bounded by its full optimal internal energy. Its integral over the
complement of its own ball is at most a constant times

    integral_(|w|>delta/2) |w|^(-d-2alpha)dw,

uniformly for small epsilon. This is finite and independent of epsilon.
Summing the finite clusters proves the upper bound in CL1. All spatial
centers and the complete stable kernel have been included.

### Heat posterior-variance proof

Let K be the source cluster label. The conditional variance identity at
each q gives exactly

    L_q(m_epsilon,r)=sum_k a_k L_(q/epsilon²)(nu_k,r_k)+C_q(epsilon),

    C_q=E Var(E[r(X)|Y,K] | Y)>=0.

All conditional cluster means lie in the fixed color range. For distinct
cluster output subdensities A_k(y)=a_k G_q(m_(epsilon,k))(y), expansion
of this variance gives

    C_q <= C sum_(k<l) integral A_k A_l/(sum_j A_j)dy
         <= C sum_(k<l) integral sqrt(A_k A_l)dy.

The square root of each finite Gaussian-mixture product is bounded by
the sum of the square roots of its component products. The corresponding
Gaussian overlap is exp(-|x_(k,i)-x_(l,j)|²/(8q)). A positive minimum
center separation therefore gives, for small epsilon,

    0<=C_q(epsilon)<=C min(1,exp(-c/q)),                 (CL3)

with fixed c>0. This is integrable against q^(-1-alpha)dq on the full
positive axis. The substitution q=epsilon²u in the internal terms proves
the second CL1 bound. No coarse-q term was discarded.

### Scope

This is a fixed finite-cluster limit. It does not control a family in
which the number of clusters grows and their separation collapses with
epsilon, nor colors whose amplitudes are tuned so that coarse and fine
energies stay comparable. Those possibilities require another argument.
In one dimension the independent ODG theorem now gives a uniform
positive bound directly, so these remain relevant mainly as diagnostics
for the isotropic higher-dimensional question.

## CL2. Radial reweighting cannot sharpen the inverse-gamma noise shape

Fix a receiving center y away from a finite atomic prior support. Under
the normalized joint source/clock law in HSR4, write

    beta=d/2+alpha,
    D_i=|y-x_i|²/2,
    pi_i proportional to p_i |y-x_i|^(-d-2alpha).

One exact sampling construction is:

    I~pi, independently U~Gamma(beta,1), then Q=D_I/U.   (CL4)

This follows immediately from the change of variables u=D_i/q in the
conditional q density. Consequently, whenever the log-distance variance
is finite,

    Var(log Q | y)=Var_pi(log D_I)+Var(log U)
                  >=Var(log U)>0.                     (CL5)

More generally the characteristic function factors as

    E exp(it log Q)=E_pi exp(it log D_I) E exp(-it log U),

so its modulus is bounded by the fixed gamma-noise modulus. Changing
radial prior weights mixes translates of this fixed log-scale noise;
it cannot produce a higher-shape, vanishing-width log-clock law in a
fixed dimension. This statement does NOT give a positive information
gain for arbitrary colors: sources at equal distance have identical
clock laws, regardless of their distinct colors. Global y integration
is still indispensable.

## CL3. Continuum numerical calibration, not a certificate

`direct_hsr_continuum_probe.py` optimizes all trace colors on each finite
one-dimensional support by a generalized eigenproblem. Stable pair
conductances are integrated over the entire real line with adaptive
quadrature. Heat pair conductances use the exact Gaussian product
identity and Gauss--Hermite integration; the q integral is logarithmic,
with the leading coarse tail added at q_max. Its remaining quadrature
and asymptotic-tail errors are not interval-certified.

The family contains two equal or unequal atoms, equal-mass Cantor
supports of depth 2--4 and contractions .1,.25,.45, and uniform supports
of sizes 4,8,16, for alpha=.25,.5,.75 (42 cases). Refining from 48
Hermite/360 clock nodes to 192/720 changed every optimized ratio by
less than 3e-6. The smallest observed ratio was about .17889625 at
alpha=.25 for two equal atoms. The alpha=.5 equal-atom normalization is

    E=sqrt(2pi)/2=1.2533141373,
    L approximately 1.0176016536,
    B_min/L approximately .2316353190.

Raw outputs are `direct_hsr_continuum_probe_48_360.json` and
`direct_hsr_continuum_probe.json`. These measurements preceded ODG and
serve only as calibration; ODG's proof, not finite coverage, rules out
a one-dimensional vanishing-ratio counterfamily in its stated domain.
