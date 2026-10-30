# Signed-margin homotopies: exact threshold, telescoping, and a variational barrier

Date: 2026-10-30. Author: `/root/matrix_source_trace`.
Status: proved homotopy accounting and obstruction to a uniform
sign-preserving scalarization principle; independent audit requested.
The final Poisson calculation is a control diagnostic, not a kinetic
counterexample. No unrestricted Holder conclusion is claimed.

SMS gives genuine sharp-cost stability under small full-mark changes of
the tagged extremal baseline. This note asks whether that margin can be
renewed to reach the scalar row. The affine route has an exact threshold,
compositions retain their cumulative source debit, and an entire
uniform sign-preserving control class has a smooth scalar separator.
The last statement also covers dynamic reoptimization within that class.

## SMH1. The affine path reaches the original ellipticity interval, then stalls

Use TRC's notation

    m=(lambda+Lambda)/2,   a=Lambda/2,
    b=(Lambda-lambda)/2,  e_i=1-2i,
    d_alpha=alpha^2(1+t)^(-1)min(1,|w|^2).

For 0<=theta<=1 consider the deterministic tagged row

    q_theta=m-(1-theta)a H_clip(e_i D_w U_alpha/d_alpha). (SMH1)

It joins the TRC row at theta=0 to the scalar m at theta=1. On an
even finite annulus, change the ORIGINAL MRP martingale row k_t to
q_theta. For x=e_i D_w U_alpha and a_theta=(1-theta)a, the exact
clipping estimate is

    e_i(q_theta-k_t)D_w U_alpha
       <= b|x|-a_theta |x|min(|x|/d_alpha,1)
       <=-(a_theta-b)|x|+(a_theta/4)d_alpha.             (SMH2)

Therefore the guaranteed tagged source margin is

    c(theta)=(a_theta-b)/2=(lambda-theta Lambda)/4.      (SMH3)

It is positive precisely when theta<lambda/Lambda. For such theta,
the same actual-law construction and new-law moment proof as TRC give

    E[K+K^2+TV(S)+TV(S)^2]
        <=C_T[1+c(theta)^(-1)+c(theta)^(-2)]alpha,      (SMH4)

with constants otherwise independent of theta on a fixed structural
interval. The displayed dependence is a sufficient upper bound;
no claim of its optimality is needed.

At theta_*=lambda/Lambda, the saturated selected endpoints are exactly
lambda and Lambda, since a_theta*=b. The row remains positive and
inside the ORIGINAL interval. SMH2 has zero raw-curvature coefficient
and only O(alpha^2) slack. Finite-annulus actual changes, continuous-row
passage on smooth tests, and the tagged supermartingale argument still
give source L1/L2, optional deficits, first-L receiving bounds, and the
original common label. Raw K is no longer paid by this argument.

This endpoint construction uses the actual original MRP martingale,
just as TRC does; it does not assume a classical equation for U_alpha.
The row is phase continuous at each nonzero mark, so its identification
uses the same smooth-test passage. Source continuity follows from the
absence of predictable physical jumps, as in corrected TRC.

For theta>theta_*, the pointwise sign cannot be guaranteed from the
given hypotheses. On a saturated mark with x>0, choose the allowed
original endpoint k=lambda; with x<0 choose k=Lambda. Then SMH2's
coefficient is attained without its clipping error:

    e_i(q_theta-k)D_w U_alpha=(b-a_theta)|D_w U_alpha|>0. (SMH5)

This proves sharpness of the guaranteed threshold for the coefficient
and clipping information being used. It does not prove that every
actual kinetic realization attains the worst endpoint everywhere.

If lambda=Lambda, theta_*=1: the scalar endpoint has no remaining
raw-curvature margin but retains the martingale/receiver argument.
For general lambda<Lambda, a nonzero part of the trip to scalar remains
after the available universal signed margin has been exhausted.

## SMH2. Equivalent row changes telescope; re-martingalization is not a reset

Suppose a finite sequence of equivalent actual row changes is performed
on one retained canonical filtered space, with rows q_0,...,q_n and
actual field sources S^(0),...,S^(n). Whenever the jump covariations
are paid as in SMS, their exact transformations are

    S^(j)=S^(j-1)+(1/2)integral(q_j-q_(j-1))D_w U_alpha nu dt.

Consequently

    S^(n)=S^(0)+(1/2)integral(q_n-q_0)D_w U_alpha nu dt. (SMH6)

The source debit depends on the TOTAL row displacement. Dividing one
adverse change into many small changes does not create new margin.
If a step retains a signed margin c_j, its next admissible adverse
amplitude is limited by that remaining c_j, not by the initial c_0.

The tempting re-martingalization makes the same bookkeeping explicit.
If Y=Y_0+M+s-A, then Y+A-s is a martingale and has the same physical
jumps as Y. But the correction A-s is a retained path process, not a
new deterministic sharp field. On a further row change its covariation
is still that of Y, so returning to Y subtracts the SAME old A-s and
recovers SMH6. Moving outward to generate extra decreasing source,
then inward again, spends that extra source on the return trip.

For a sequence of NONEQUIVALENT newly selected laws, SMH6 need not be
an available identity on a common path space. In that case no source
margin may be inherited without a NEW actual decomposition argument.
Such reselection could be useful, but a favorable source or new-law
range bound cannot be imported from the previous law by notation.

## SMH3. A uniform sign-preserving global control class cannot scalarize all probes

This statement is stronger than a limitation of the affine path. Fix a
structural row interval and a fixed C_s. At each alpha let S_alpha be
ANY class of actual laws with the prescribed initial tagged distribution
and an actual decomposition

    Y=I+e_I U_alpha=Y_0+M+s-A,
    A continuous predictable increasing,
    M a true finite-horizon martingale,
    0<=s_t<=C_s alpha for all t<=T.                    (SMH7)

It suffices that s is deterministic increasing; the same conclusion
holds with the directly paid optional slack needed for the argument.
No positive raw-curvature margin is required here. The common initial
deficit and every law's own O(alpha) maximal range overshoot imply

    E|clip U_alpha(tau,Z_tau)-I|<=C alpha              (SMH8)

uniformly at all bounded stopping times and uniformly over this class.
First-L channel marking therefore gives the receiver budget required by
GVR/OLU. Along ULC's common classifier extraction, ALL its limit laws
belong to one fixed receiver-cost class and share one chi(t,x).

Use ULC's smooth matching approximants on an interior band to choose
0<=g_j<=eta such that the tagged mismatch occupations A_j from ENS obey

    sup_(P limit of S_alpha) E_P A_j--->0.             (SMH9)

For every such law the scalar initial-potential mean is at least the
same positive overlap constant kappa, independent of g_j, by ENS5.
Thus the bounded smooth backward-source residual F_j satisfies

    sup_(P limit of S_alpha) E_P F_j<=-kappa/2          (SMH10)

for ONE sufficiently large but then fixed j. The initial laws can first
be restricted to a common convergent subsequence; their inherited
moments and tag masses also give a uniform kappa directly.

This separates the entire uniform sign-preserving class from the
scalar identity for that one source. If compact phase tests are
required, apply ENS13 with one fixed kinetic cutoff R large enough
that its residual error is <=kappa/8. The resulting fixed compact
tagged pair still has a strictly negative summed residual for every
limit law. By tightness and bounded-continuous payoff passage, the
same strict sign holds uniformly for all sufficiently small alpha.

Consequently a global variational principle restricted to SMH7 with
one uniform C_s cannot have zero in the attainable residual set for
EVERY fixed finite smooth family. For the separated residual, its
absolute residual penalty stays bounded below by a positive constant;
allowing an arbitrarily large dual multiplier does not repair missing
feasibility. Convex mixtures and dynamic reoptimization WITHIN SMH7
retain the same obstruction because the receiver bound is uniform.

This does not conflict with FPS. FPS uses the broader enriched class,
allows its cost constant to depend on the chosen family, and need not
retain a globally decreasing tagged source with one uniform slack.
A productive continuation would have to pay a SIGN-CHANGING source
without losing one common quantitative class, or prove a new structural
fact beyond the signed-margin control argument. Repeating the same
supermartingale constraint cannot supply that missing step.

## SMH4. Exact rate-homotopy diagnostic at the margin boundary

This subsection is a marked COUNT model, not the kinetic mark geometry.
Both mark signs increment the same integer counter. It tests universal
claims that a favorable source budget automatically renews along a
rate homotopy.

Fix horizon one and threshold K tending to infinity. Put

    T_K(q)=P(Poisson(q)>=K),
    epsilon_K=T_K(1),    alpha_K=epsilon_K/(1-epsilon_K),
    u_K(t,n)=P(Poisson(1-t)>=K-n),
    U_K=(u_K-epsilon_K)/(1-epsilon_K).

The original rate is k=1, low reference rate q_ref=1/2, and scalar
target rate m=2. These fit lambda=1,Lambda=3, whose affine path is
q_theta=1/2+(3/2)theta and whose margin threshold is theta_*=1/3.
On the low branch n_0=0, U_K(0,0)=0 and its pathwise range is
[-alpha_K,1]. An independent high tag can start at n=K, where U_K=1
forever; it only adds a fixed positive branch mass to the example.

Write Delta U_K(t,n)=U_K(t,n+1)-U_K(t,n)>=0. The original backward
equation gives, under rate q,

    dU_K=dM_q+(q-1)Delta U_K dt.

For q!=1, taking expectations at time one yields the EXACT identity

    E_q integral_0^1 Delta U_K dt / alpha_K
                  =[T_K(q)/T_K(1)-1]/(q-1).           (SMH11)

For q=1, differentiating the tail or directly using Poisson convolution
gives

    E_1 integral Delta U_K dt / alpha_K
          =P(Poisson(1)=K-1)/P(Poisson(1)>=K).         (SMH12)

For each fixed q>0,

    T_K(q)/T_K(1)=exp(1-q)q^K[1+O_q(1/K)].            (SMH13)

This follows by factoring the first term from each Poisson tail; the
sum of successive ratios is 1+O_q(1/K). Therefore the normalized raw
curvature cost in SMH11--12 has three regimes:

    q<1 fixed:      tends to 1/(1-q),
    q=1:            is asymptotic to K,
    q>1 fixed:      is asymptotic to exp(1-q)q^K/(q-1). (SMH14)

The paired raw curvature is twice this quantity. For q<1 the signed
source is -(1-q)integral Delta U_K, so its expected size remains
O(alpha_K) while the raw-cost constant deteriorates at the boundary.
At q=1 the source is exactly zero but raw curvature has lost the
uniform O(alpha_K) bound. Beyond q=1 the source is increasing and
both the source and curvature cost relative to alpha_K grow rapidly.

The boundary layer is also explicit. If q_K=1+u/K for fixed real u,
then

    E_(q_K) integral Delta U_K dt / alpha_K
                 is asymptotic to K (exp(u)-1)/u,      (SMH15)

with the continuous value K at u=0. Thus subdividing the path into
ever smaller rate increments does not remove the cost at the original
rate threshold. These exact formulas substantiate the bookkeeping
obstruction without purporting to realize the kinetic geometry.

Dependencies: corrected TRC and GCV; SMS,
`geometry_signed_margin_stable_variations.md`; ULC,
`geometry_universal_label_and_fixed_cost_approximation.md`; ENS,
`geometry_entropy_budget_source_separator.md`; the earlier BCL count
diagnostic `geometry_bounded_compensator_likelihood_loss.md`.
