# Independent audit of directional clock lifting and all-dimensional color freezing

Date: 2026-10-26. Auditor: `/root/alternative_analysis/flatness_independent`.
Result: **NO_GAP_FOUND in the stated auxiliary conclusions**, after the
current DAC input and initial-moment clarifications. This is not a proof
of the repository's target Holder estimate.

## 1. Frozen sources, provenance, and scope of independence

The complete candidate files audited, identified by `git hash-object
--no-filters`, are:

* `directional_actual_clock_lift_20261026b.md` (DAC):
  `eff2877b0b1c1c73ee39f21ab05154cd90128273`.
* `all_dimensional_hessian_color_freezing_20261026b.md` (DCF):
  `a4bfb89701af74c65e784b6d33e3ca46bcd5f801`.

Supporting sources inspected include the complete GCL, GSC, TAD, HCF,
and FCR arguments. Their local snapshot hashes are respectively
`0387284b2010d51f3656c16cd28ef16bcfe72641`,
`a9df951a4008a4d0ff57cc419efcecc88465e9eb`,
`69f57b0ac0ef63265a2586f4d12610e953d899ff`,
`c46df761cc32250de463f1af658eb5b6fb5b251c`, and
`ee5580d7671a020f3b6d2cdf5066f05970c1f1c1`.
These are local source hashes, not repository commit identifiers. Some
materialized older sources have an extra terminal newline relative to
their remote blob. The precise paths are given in the candidates.

The auditor did not author DAC or DCF. There IS related authorship:
the auditor wrote `stable_kinetic_covariance_inverse_moments_20261026b.md`
(SCM), hash `7f24f574abc657cc00cd179d038bf82a651df40f`, which DCF uses.
SCM attributes its primary finite-frame proof to `/root`; its optional
covering proof was derived separately by this auditor. Consequently this
report is not a blind or wholly method-independent review of the
covariance input. The frame and scaling algebra were reconstructed again
below rather than accepted because the auditor authored that input.

The audit checks the actual-law construction, conditional filtration,
energy identity, Gaussian estimate, all-size integrability, and stopped
physical occupation. It does not promote author status labels into
evidence. No candidate file was edited by the auditor.

## 2. DAC: exact orientation and normalization

At a nonzero actual jump w, fair orientation produces the two pairs

    (theta,y)=(w/|w|,|w|), (-w/|w|,-|w|),

each with weight 1/2. Positive-radius polar coordinates applied to these
two terms give exactly

    dr [dtheta/2] |y|^(d-1) K_r(y theta) dy.

The negative-radius term uses K_r(-w)=K_r(w). There is no missing factor
of two. For d=1, S^0 has two atoms, each with mass 1/2, and the two
representations of a scalar jump reproduce its original scalar measure.
The pair maps are identical under theta -> -theta.

Tail comparison gives

    lambda^(1/sigma) z <= T_theta(z)
                             <= Lambda^(1/sigma) z, z>0.

Differentiating the absolutely continuous inverse tail almost everywhere
gives T'(z)=z^(-1-sigma)/k_theta(T(z)), hence precisely

    lambda^((1+sigma)/sigma)/Lambda <= T'(z)
                             <= Lambda^((1+sigma)/sigma)/lambda.

This uses neither a prestate derivative nor an angular derivative. The
Gaussian mixture constant also checks directly:

    int_0^infinity phi_q(z) q^(-1-sigma/2)dq
       = 2^(sigma/2) Gamma((1+sigma)/2) / sqrt(pi)
                                                * |z|^(-1-sigma).

Thus the stated c_sigma is its reciprocal. After the inverse tail map,
the Q_z marking and z=sqrt(q)G change of variables yield the exact
deterministic compensator dr m(dtheta) nu(dq) phi_1(G)dG. In particular,
no angular comparison constant contaminates the original source measure.

## 3. DAC: why the transformed measure is Poisson and what can be conditioned

A deterministic first intensity by itself would be an inadequate proof
of the innovation assertions. DAC supplies the stronger argument needed.
The original jump measure is a simple jump measure (one vector jump at
each physical time), and independent marks and predictable changes of
variables preserve this property. For a deterministic nonnegative test F
supported in a finite-intensity region, its compensated exponential is a
local martingale bounded above by the deterministic exponential of that
region's intensity. It is therefore a true martingale. The conditional
Laplace functional at each deterministic physical time is the Poisson
functional, independent of the existing physical past. Finite step tests
and increasing exhaustion produce the full Poisson random measure
property in the enlarged causal physical filtration. The same conclusion
at bounded stopping times follows by the stopping version of this
martingale argument (equivalently, approximation by decreasing grid
times). This does not assume a new rough SDE law.

The original physical filtration may contain silent rejected proposals.
They do not obstruct the argument: its jump compensator and exponential
martingale are valid in that filtration as well. Auxiliary marking
uniforms are independent of the original realization and revealed only
at their own events. Revealing a future-dependent enumeration index is
not part of the construction.

Here is the extra justification for conditioning on the ENTIRE uncolored
directional clock. At a stopping atom of any finite-intensity clock
restriction, the current G has the product Gaussian mark law conditional
on its clock coordinates and on physical prehistory. The future clock is
independent of the physical history THROUGH the current event; that
history includes the current G and any actual event information. Thus
conditioning also on finite future-clock cylinders does not alter the
current Gaussian innovation. Finite past-clock cylinders are already in
physical prehistory. Exhaust finite clock restrictions and then extend
the cylinder identity by monotone class. Every atom belongs to some
finite q-threshold restriction on a bounded interval. This handles
infinite activity without a nonexistent first small jump.

The result is conditional Gaussian innovation relative to actual
pre-event physical history, including its correlation with previous
Gaussian marks. It is not a claim that tail maps or prestates are
independent of those earlier marks. The argument also explains why
physical event/channel information must be withheld during its own
Brownian interval: its endpoint could reveal the current G too early.
Revealing that information at interval end cannot predict future G's,
because future clock/mark increments are independent of the then-current
physical history.

First-order physical-time compensation after conditioning on the whole
clock is a different assertion and is generally false. DAC explicitly
does not use it. Its whole-clock conditioning is confined to martingale
interpolation and nonnegative quadratic accounting; seams are compensated
in the causal filtration. DCF uses an independent COPIED clock for its
Gaussian observation. These distinctions are maintained in the candidates.

## 4. DAC: original path identification and graph completion

Oddness of each frozen map makes each jump theta T(sqrt(q)G) centered
conditional on the actual prestate, theta, and q. Its squared norm has
conditional expectation at most L^2 q. The omitted small-q quadratic
variation is therefore at most

    C T int_0^a q nu(dq) = C T a^(1-alpha).

Symmetric physical-size and q cutoffs both have zero drift; their common
small-jump limit consequently identifies the EXISTING original path.
One must localize large-q events if sigma <= 1 or other unconditional
moments are infinite, exactly as DAC does. There is no operation of
recomputing state-dependent coefficients on a truncated trajectory.

With the entire clock fixed, its total q mass is finite almost surely.
Conditional Gaussian innovation, the same oddness, and vector martingale
orthogonality give the conditional Doob bound in DAC3.3. Its bound tends
to zero as the q threshold tends to zero, for almost every fixed clock.
Adding an independent standard bridge to sqrt(q)G produces Brownian
motion on the interval. The heat martingale has coefficient P_(q-s)T'
between l and L. It is the vector theta times this scalar martingale,
with the original prestate map frozen.

Finite retained continuous segment sums are martingales in the stated
operational filtration even though their maps use original prestates
containing omitted previous jumps. Those prestates are revealed in the
physical past and hence cannot predict the current Brownian innovation.
Conditional vector Doob bounds the difference of two retained sums by
four times L^2 times the omitted q mass. They converge uniformly in
conditional L2; localizing the total clock mass and taking a diagonal
subsequence also gives an almost surely uniform continuous version.

The current source correctly subtracts V_0 before asserting conditional
square-integrability. Thus arbitrary initial priors need no moment
assumption on V_0. It also explicitly excludes an additional continuous
martingale or velocity drift from the original input. Without that input
restriction the jump data alone would not identify the entire velocity.
These two precisions were amended before this final audit; the inspected
hash above includes both. No unqualified claim about an arbitrary input
semimartingale is being approved.

For C_t=t+S_t the inverse t(u) is 1-Lipschitz. It is constant on inserted
intervals, while their complement has operational measure T and the
inverse's total increase is T. Hence its derivative is 0 on intervals
and 1 almost everywhere off them. Consequently

    d[Vhat]_u = a(u) A_u^2 theta(u)theta(u)^T du,
    dXhat_u = -b(u)Vhat_u du.

The endpoint identity is exact. The diffusion rank on each interval is
ONE, including when all directions occur over a long trajectory. The
conditional weak Fokker--Planck equation follows from Ito against compact
smooth tests and conditioning its bounded diffusion coefficient on the
current phase state. The drift sign is correct for X'=-V: its adjoint is
+div_x(v mu). No ordinary full-rank operational ellipticity is obtained.

## 5. DAC: source color energy is exactly original

For the terminal color F and f_- at the same original prestate,
orthogonality of the Brownian terminal-martingale increment to its initial
mean gives

    E|F-f_-|^2 = |EF-f_-|^2 + E int_0^q beta_s^2 ds.

Integrating in the exact theta,q disintegration recovers
int |f(v+w)-f(v)|^2 K(w)dw. There is no replacement of the actual kernel,
no resetting of the actual state, and no extra source norm. For the first
moment of the seam, oddness and classical symmetric integrability justify
integrating the second difference at small q, yielding the original L_K.
Absolute integrability of unsymmetrized first differences is not assumed.

Stopping may later be applied to original physical occupation. Killing
the process first and then claiming the killed clock still has the full
deterministic intensity would be invalid; neither candidate makes that
claim. The DAC input is the existing full law at a fixed SCI cutoff.

## 6. DCF: covariance and directional precision

The fixed family (-r_i e_k,e_k), r_i=1/4,3/4, spans R^(2d). Its uniform
frame lower bound is deterministic. On sufficiently small disjoint
positive-measure boxes U_j, every unit xi has one box with
|xi dot p| >= kappa/2 everywhere on that box. This selection may depend
on xi; the simultaneous conclusion

    xi^T C_1 xi >= (kappa^2/4) min_j S_j

still holds on each realization for EVERY xi, because the minimum ranges
over all finitely many boxes. Each S_j is a strictly positive stable
mass with Laplace transform exp(-a_j t^alpha). Mellin integration gives
all negative moments. This proves positive definiteness and all inverse
moments without falsely asserting finite positive trace expectation.
Surface caps work for d>=2; in d=1 the sphere atom and two disjoint time
intervals give the same proof.

Under u=hr and q=h^(1/alpha)z the Poisson intensity is unchanged. Since
p(hr,theta)=D_h p(r,theta), this gives exactly

    C_h =_law h^(1/alpha) D_h C_1 D_h.

For e_theta=(0,theta), D_h^(-1)e_theta=e_theta, so the scalar reciprocal
precision A_h scales by h^(1/alpha), with negative moments uniform over
theta. Sherman--Morrison then gives

    e_theta^T (C_h+rho e_theta e_theta^T)^(-1)e_theta
                                                   =1/(rho+A_h).

The kinetic sign in p=(-u theta,theta) agrees with the backward drift.
Only single-h marginal scaling is used in the subsequent integral; no
false pathwise identification of covariances at different h is needed.

## 7. DCF: reconstructing the Gaussian bilinear estimate

Write ell=e^T Sigma^(-1)e and let S_1,S_2 be the first and second
directional Gaussian density scores. Their moments are ell, 3ell^2,
and 2ell^2 as in DCF. With A_j=E[|S_j| | O], Gaussian differentiation
for any bounded label b gives

    |partial_e m_b| <= 2 A_1,
    |partial_ee m_b| <= 2 A_2+4 A_1^2.

Conditional Jensen gives the L2(p) second-derivative bound C ell. For a
possibly signed label a, the posterior covariance has L2(p) norm at most
2K||a||_2. This bounds the first slot of
B(a,b)=2 int p Cov(kappa,a|O) partial_ee m_b.

The reverse slot is not assumed symmetric. If R_b=p Cov(kappa,b|O),
the quotient partial_ee R_b/p is bounded by CK(A_2+A_1^2), hence has
L2(p) norm CK ell. Two integrations by parts give
B(b,a)=2 int (partial_ee R_b)m_a and the required reverse-slot bound.
For the bounded labels used here, compact-cutoff removal is legitimate:
R_b and its first directional derivative have L1 bounds CK and
CK sqrt(ell); the cutoff derivatives are O(1/R), O(1/R^2), and m_a is
bounded. Both limiting main integrals are absolutely integrable by the
displayed score bounds. Thus

    B(b,b)-B(c,c)=B(b-c,b)+B(c,b-c)

costs CK ell||b-c||_2, without a derivative of kappa or the hidden prior.

For the diffusion form, move one derivative from m_a in
int p E[A|O] (partial_e m_a)(partial_e m_b). The differentiated weight
divided by p is again bounded by C||A||infinity(A_2+A_1^2). The remaining
posterior expectation contracts L2. Polarization and the same cutoff
argument prove DCF2.1. All this uses arbitrary phase dimension and one
direction, so the orthogonal-coordinate reduction is valid.

At an actual directional jump, zeta_s and f_0 are random labels on the
SAME hidden current state and coefficient. Conditional Jensen yields
||zeta_s-f_0||_2 <= sqrt(e_(theta,q)(P)). The independent copied clock
only chooses the external positive Gaussian covariance; its conditioning
does not alter this hidden law. Substitution of the exact directional
precision proves DCF3.3. Using a different state for f_0, a different
prior for each occurrence, or a future-conditioned actual law would
invalidate this application. None occurs in the stated construction.

## 8. DCF: all-size integrals and original occupation

From single-h scaling and the alpha-th inverse moment,

    E int_0^infinity dh/(rho+A_h)
                   <= C rho^(alpha-1),

by h=rho^alpha A_1^(-alpha)z^alpha and the finite integral
alpha int_0^infinity z^(alpha-1)/(1+z)dz. The bound H/rho is immediate.
For B_H, first-inverse-moment Jensen and h=Ht reduce the expression to
H int_0^1 log(1+CR t^(-1/alpha))dt, R=q/H^(1/alpha). Substitution at
R<=1 gives CR^alpha, while R>=1 gives C log(1+R). These bounds yield

    B_(H,theta)(q) <= C H log(1+q^alpha/H)

uniformly in theta. The exact substitution z=q^alpha/H then gives

    int B_(H,theta)(q)^2 nu(dq)
        <= C H int_0^infinity log^2(1+z) z^(-2)dz < infinity.

The sphere has finite m mass. Joint Cauchy--Schwarz over theta AND q
therefore costs C sqrt(H Gamma_P). This is not separate angular
Cauchy--Schwarz requiring an unprovided angular energy density bound.
The actual pre-prior P is the same prior for the exact mixture; its
state-dependent directional maps are those at each hidden prestate.
Thus Gamma_P is exactly the original averaged Gamma_K. The optional
q-dependent-map wording is sound only with its explicit requirement of
the same exact mixture marginal and derivative bounds.

Also B_H(q)<=Cq^alpha, so its square integrated over q<=epsilon is
O(epsilon^alpha). The restricted color-replacement error is therefore
O(epsilon^(alpha/2) sqrt(Gamma_P)), uniformly in H. This estimates the
DIFFERENCE of currents, not either retained current separately.

Finally, causal pre-priors may vary arbitrarily with physical time and
history because the conditional inequality is uniform in that prior.
Using an independent copy at each application and the original stopped
energy, Cauchy--Schwarz in physical time gives C sqrt(H T E); with the
small-current restriction it gives C epsilon^(alpha/2) sqrt(T E).
Filling the stopped part by zero preserves this calculation. No actual
future-clock conditioning enters compensation. Compact logarithmic
averaging in the auxiliary amplitude only changes constants.

## 9. Approved conclusions and unresolved obligations

DAC rigorously lifts each EXISTING SCI approximating law, in every
dimension, to a conditional directional graph diffusion whose physical
endpoints and source Gamma are unchanged. It does not construct a new
limiting rough martingale problem or full-rank operational diffusion.

DCF rigorously replaces the true martingale solution color by the
attached pre-jump solution color in BOTH the covariance/Hessian and
diffusion currents, with absolute integrated error C sqrt(H T E), with
all current sizes and all auxiliary horizons retained. The same-law,
same-observation condition and independence of the copied clock are
essential and explicit.

The surviving attached-prestate current in DCF5.2 remains uncontrolled.
Its label varies with hidden prestate, which also controls the current
map and location. The estimate does not freeze that label to an initial
population color, compare evolving priors, pay copied-clock omitted
charge or exit entropy, or prove projected spatial occupation. Those
obligations, and the complete target Holder estimate, remain open.

No additional gap was found at the frozen hashes above. This conclusion
applies to the precise auxiliary scope, including the input restrictions
and conditioning distinctions recorded here.
