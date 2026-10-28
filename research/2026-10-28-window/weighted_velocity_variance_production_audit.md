# Independent audit of weighted velocity variance production

Date: 28 October 2026. Reviewer:
`/root/entropy_approximation/square_dini_audit`, an actual separate worker.

CANDIDATE_VERSION: `weighted_velocity_variance_production.md`, Git blob
`27e52adeddb792386f171ec2e2f4fda440e605af`. This updates the original
review of `7307d5edd7e352fbb1ad6451c1ac9c7a3bf08fca` after inspecting
the two clarifications now incorporated in WVP5; the inequalities are unchanged.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the entire WVP1--WVP6 note and
independently reconstructed the production test, quotient balance,
integrability, source payment, cubic commutator and predictor corollary.
This is mathematical scrutiny, not formal verification or peer review.

SCOPE_CHECKED_AND_NOT_CHECKED: the displayed actual-law inequality and its
whole-weighted-occupation consequences, under the stated stable bounds,
weights, finite-rate receiving component and classical test conventions.
No actual law is constructed by this lemma. No restriction to a singular
occupation component, covariance-determinant tail, or unrestricted target
regularity theorem is proved by it.

VERDICT: NO_GAP_FOUND in the mathematical inequalities. Section 7 records
the two clarifications now incorporated in the explicit radius and short-time
mass examples.

## 1. Uniform production for the compact flat weight

For |b|<=R, psi_b(v)=w(v)|v-b|^2 is a uniformly bounded compact family in
every fixed C^j norm. At v=b its value and gradient vanish, and

    L_k psi_b(b)>=lambda integral w(u)|u-b|^(2-d-sigma)du.

This integral is finite since sigma<2. It has a uniform positive lower
bound: on a fixed smaller interior ball, use |u-b|<=2R and the strictly
positive minimum over b of integral w(u)|u-b|^2du. The latter minimum is
positive because a positive density on a ball is not concentrated at one
point.

For every two bases v,v_0, keeping the SAME increment multiplier k,

    |L_k psi_b(v)-L_k psi_b(v_0)|
       <=(Lambda/2) integral |delta_h^2 psi_b(v)
                                  -delta_h^2 psi_b(v_0)|nu(dh).

The right side tends to zero uniformly in b and k as |v-v_0| tends to
zero. To see this, first make the integral over |h|<a small using the
uniform second derivatives and a^(2-sigma); then use uniform continuity
of psi_b on the finite-measure region |h|>=a. Thus positivity extends
to a fixed neighborhood of v=b without requiring any continuity of the
ACTUAL coefficient in its base.

There is also uniform positivity at all boundary bases v_0 in partial B_R.
The test and all its derivatives vanish there. Integrate its nonnegative
receiving values over a fixed ball strictly inside B_R: its distance from
v_0 is bounded above and below, and the same weighted squared-distance
minimum in b is positive. The preceding uniform continuity estimate then
gives a fixed positive collar just inside the boundary. This independently
reconstructs the source's flatness/negative-part proof of the collar.

Outside B_R the generator is nonnegative because psi_b=0 there. On the
remaining compact interior region, away from |v-b|<=epsilon_0, psi_b has
a uniform positive lower bound while its generator is uniformly bounded
in absolute value. Enlarging C_0 proves WVP2.1 everywhere. A receiving
generator of total rate at most q contributes at least -q psi_b, since
every receiving value of this test is nonnegative. No receiving moment
is involved.

## 2. Moment equations and regularity needed for the quotient rule

The velocity tests w, wv and w|v|^2 have bounded derivatives and compact
support; multiplication by V remains bounded. Their original stable
generators have uniform bounds by centered differences, and the additional
receiving generator is bounded by twice q times the test supremum. The
theta source is bounded because |grad theta|<=L_theta theta and its
velocity test is supported in B_R. Thus the displayed sources are finite
signed measures in x with uniformly bounded total variation in time.

Convolution by phi_r gives L1 spatial derivatives, because its bounded
logarithmic score implies |grad phi_r|<=C_phi r^(-1)phi_r. The moment
equations consequently give L1 physical-time derivatives. In particular
the convolved moments have absolutely continuous L1 traces at the two
physical endpoints. No expectation of unweighted |V| is required.

On the moment cone rho>=0, |m|<=R rho, the perspective |m|^2/rho extends
continuously by zero at the origin and is Lipschitz, with bounded
derivatives -|b|^2 and 2b. Its ordinary chain rule applies on rho>0.
On the zero set, the moments and their time derivatives vanish almost
everywhere. Equivalently one can use a positive reference mass with
velocity zero and then take its limit. The source's zero-mass convention
is therefore adequate.

## 3. Exact variance balance and its sign

Writing K_r=rho_r|b_r|^2, direct differentiation gives

    partial_t K_r+div(2P_r b_r-|b_r|^2m_r)
       =2b_r.s_1-|b_r|^2s_0+2rho_r C_r:grad b_r.

Subtracting this from the trace-P equation gives exactly WVP3.1:

    partial_t U_r+div F_r=S_r-2rho_r C_r:grad b_r.

Thus the sign and the factor two of the commutator are correct. The
flux can be written as the weighted conditional integral of
V|V-b_r|^2, and satisfies |F_r|<=R U_r pointwise. Its L1 norm is finite.
Spatial cutoffs therefore remove its whole-space divergence without a
boundary term. For fixed r, the source and commutator are integrable in
time and space, so E_r is absolutely continuous and the endpoint formula
uses its genuine traces.

## 4. Source payment and the cubic remainder

At a fixed output x, treat b_r(t,x) as a constant parameter in the hidden
collision source. The linear combination of f_0,f_1,f_2 is psi_b, giving
the exact collision expression stated in WVP4. The production indicator
is bounded below using

    rho_r<=E[theta phi_r 1_(|V-b_r|<=epsilon_0)]
                +epsilon_0^(-2)U_r.

This uses w<=1 in the near region and the weighted squared defect in the
far region. The negative part of the theta source is at most
L_theta R U_r, because w is supported where |V|<=R. Integrating gives
the claimed positive cM-CE source bound.

For the normalized weighted hidden prior and its spatial observation,
quotient differentiation yields

    grad b_r=E[(V-b_r) tensor grad log phi_r(O-X) | O].

Conditional Cauchy--Schwarz bounds its Frobenius norm by
C_phi r^(-1)sqrt(tr C_r). Positivity of C_r gives |C_r|_F<=tr C_r.
Their product is exactly the cubic remainder C r^(-1)J_r. All quantities
are integrable at fixed r, since |V|,|b_r|<=R under the weighted posterior
and integral rho_r=M<=1. Combining the exact balance and these two bounds
proves WVP1.1. Integration gives WVP1.2 after discarding only the explicitly
nonnegative initial variance.

## 5. Predictor estimates and positive defect

For any specified Hölder predictor g, use g(t,O) as the competitor for
the conditional mean. Then

    tr C_r<=E[|V-g(t,O)|^2 | O],
    (tr C_r)^(3/2)<=E[|V-g(t,O)|^3 | O].

The second follows from monotonicity of conditional Lp norms. Splitting
the error at g(t,X), applying the spatial Hölder bound and integrating
the independent noise gives WVP5.1. The required noise moments have order
at most three and are finite by hypothesis; no estimate on a rare
posterior event is substituted. Also D_3<=2R D_2 because both velocities
being compared lie in B_R under the weight.

Substitution in WVP1.2, using M(t)<=1 and delta=sup_t D_2(t), gives
WVP5.2 including its endpoint contribution. If eta>1/3, both powers
r^(2eta) and r^(3eta-1) tend to zero. Choose r so their H-dependent terms
consume at most c m_*/2. Solving the remaining linear inequality in delta
gives

    delta>=c' m_* r/[1+T+TR],

as claimed. This is a quantitative whole-weighted-population statement
with an explicit positive occupation-mass input. It does not concern only
the singular part of a projected law.

## 6. Merely Borel whole-graph consequence

For a static finite weighted law on a graph V=g(X), bounded continuous
functions approximate g in its L2 spatial measure. Use each such function
as a predictor of X+rG; dominated convergence as r tends to zero proves
E_r(t)->0. Apply this at almost every time and at the selected terminal
time. The bound E_r<=4R^2 permits dominated convergence in physical time.
WVP1.2 then implies the lower bound for liminf r^(-1) integral J_r in
WVP6.1, provided the weighted occupation mass is positive.

This shows exactly which cubic prediction remainder can sustain a rough
graph. It supplies neither its vanishing nor a legal restriction of the
moment equations to a singular-support indicator. The note correctly
keeps both limitations, as well as the distinction between average trace
covariance and the determinant-tail premise in PWI.

## 7. Two clarifications, now incorporated

For an explicit radius uniform in the other data, the small numerical
constant should be put INSIDE the power 1/(3eta-1), for example

    r<= [c_* m_*/(T(1+H^3))]^(1/(3eta-1)),

with c_* chosen from the constants in WVP5.2. Alternatively the source's
outside prefactor may depend on eta. A single prefactor independent of
eta outside that power is not uniformly small enough as eta decreases
to 1/3. This does not affect the existence of a suitable r or WVP5.3.

For the short-time positive-mass example with an additional receiving
component, also exclude its occurrence: its probability is at most qT.
Combine this with the stopped original-stable maximal estimate and choose
the fixed interval sufficiently short in terms of q and the compact initial
geometry. On the resulting positive-probability event, theta and w have
fixed positive lower bounds. No receiving-velocity moment is required.

The revised source places c_* inside both displayed powers and explicitly
excludes receiving jumps with probability cost at most qT. Both revisions
were inspected and address the points above without changing the main proof.

ISSUES: none remaining in the stated scope; no material gap was found in
WVP1--WVP6's production, balance, or predictor inequalities.
