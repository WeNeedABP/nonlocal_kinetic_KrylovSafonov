# Independent audit of the full-tail bounded-coordinate pressure anomaly

Date: 2026-11-16 UTC. Auditor: /root/fourier_contrast.
Source: ../notes/challenge_full_tail_bounded_coordinate_pressure_anomaly.md
Frozen source: a8eda3f32da694480ca8efe1026b265aac70f543 (BPA v1).

Verdict: **NO_GAP_FOUND in the displayed identities, quantitative
full-tail remainder estimates, and conditional whole-graph anomaly
theorem**, subject to one wording-only correction stated in A1.
This is not a native overlap theorem or a singular-component
localization theorem.

The complete BPA, QSA (0457857c602737b0d97683748c45b621afe84807),
and VRA (1c1074ccb05c9b24736a8fd283602551414c3578) were read.
The earlier arctan/current mechanism in MC and the physical-moment
warnings in RPM were inspected for provenance. No external
regularity theorem is needed for the new identities.

## A1. One wording correction; no formula change

Immediately after BPA15 the sentence

    The nonnegative quantity is J, not in general pi

is false if read literally: pi is a conditional variance and is also
nonnegative. The intended statement, confirmed by the author, is

    The transport covariance is J; it generally differs from the
    nonnegative variance pi. Both are nonnegative.

All displayed formulas already use the correct J. This correction
does not alter a theorem or a proof step. Preserve frozen v1 before
making the wording-only revision.

## A2. Full-tail ground bounds without an unweighted moment

Put g(v)=<v>^(-1-sigma), beta(v)=arctan v. Both g and |v|g are
bounded and |v|g<=C R^(-sigma) for |v|>R>=1. Thus every displayed
bounded-coordinate moment and its physical flux is finite for an
arbitrary initial probability; no velocity or position moment is
being silently used.

For |w|<=1, ratios g(v+theta w)/g(v) and relative derivatives of g
through order two are bounded uniformly in v and theta in [-1,1].
The functions 1,beta,beta^2 have bounded derivatives. Original
increment evenness therefore turns the generator into a centered
second difference bounded by C g(v) w^2, integrable for sigma<2.

For |w|>1 and large |v|, split at |w|=|v|/2. On the first region
g(v+w)<=C g(v). On the second, |w|^(-1-sigma)<=C g(v), while
int g(v+w)dw is finite. This proves the relative full-tail
generator bound BPA7. It implies bounded V_g and L^g beta;
the exact square identity gives

    Gamma_g beta=L^g(beta^2)-2 beta L^g beta.

The canonical small drift of L^g is retained and cancels in this
square remainder. Original evenness is not incorrectly passed to
the ground operator. A compact interval of positive marks gives
the strictly positive lower bound for Gamma_g beta on each fixed
velocity compact.

## A3. Actual moment equations and the conservative factor

At fixed epsilon all spatial convolutions are smooth in y.
The bounded functions g beta^ell and bounded fluxes v g beta^ell
justify the actual weak equations

    p_t+j_y=c0,    m_t+r_y=c1,    (m2)_t+s_y=c2.

Their sources satisfy |c_ell|<=C p. Fixed-epsilon derivatives of
the fluxes are bounded on compact y sets. Thus these moments
have local absolutely continuous time representatives.

The original marginals are narrowly continuous at deterministic
times, and the bounded phase tests defining p are continuous.
The Gaussian convolution and g>0 make p jointly continuous and
strictly positive; on a compact time/space patch its minimum is
positive. Consequently the quotient/product rules used below
are legitimate locally. They can equally be obtained through
time mollification on the stated birth-free interior strip.

With b=m/p and pi=m2-pb^2, expansion gives

    pi_t = c2-2b c1+b^2 c0-s_y+2b r_y-b^2 j_y.

For K=s-2br+b^2j and J=r-bj,

    pi_t+K_y+2J b_y=c2-2b c1+b^2 c0.                    (A1)

The coefficient two is correct. Ground-product algebra turns the
right side into

    E[k_epsilon g Gamma_g beta]
      +2E[k_epsilon g(beta-b)L^g beta]
      +E[k_epsilon g V_g(beta-b)^2].

This is exactly BPA13--14. Cauchy--Schwarz under the same weighted
observation gives the remainder C sqrt(p pi)+C pi.

The covariance has the symmetrized representation

    J=(2p)^(-1) int int
           (v-w)(beta(v)-beta(w)) dmu_y(v)dmu_y(w)>=0.

Its sign uses one-dimensional monotonicity of beta. It does not
make J b_y nonnegative, and BPA does not assert that sign.

## A4. The quantitative full-tail flux payment

Integrating the absolute defining integrand of K over y and physical
time gives, for every R>=1,

    ||K||_1 <= R int pi
                  +4||beta||_infinity^2 int |v|g(v)1_(|v|>R) dM dt
             <=R e_epsilon+C R^(-sigma).

All convolution masses integrate to one. The last bound uses the
original cohort mass and the POINTWISE decay of |v|g, not a moment
of M. Optimizing at R=e_epsilon^(-1/(1+sigma)) for e_epsilon<=1
gives the exponent sigma/(1+sigma), with both terms having exactly
that exponent. If e_epsilon=0, sending R to infinity gives K=0.

The source remainder has norm at most C(sqrt(e_epsilon)+e_epsilon)
by global Cauchy--Schwarz and the uniformly finite weighted mass.
Thus BPA17--19 retain every stable tail and apply at all 0<sigma<2.

Under whole readability beta(V)=b0(t,X), approximate b0 in L2 of
the finite weighted spacetime measure rho by bounded continuous
predictors. Evaluating each at X+epsilon Z gives an admissible
noisy predictor. Continuity and bounded convergence remove the
noise, and conditional expectation minimizes the weighted square
error. The order of these two limits proves e_epsilon->0 without
a density of X or a derivative of b0. Since g>0, the weighted and
original whole-population almost-everywhere graph assertions are
equivalent. No graph on only a singular component is substituted.

## A5. The diffuse positive segment source

Taylor's integral remainder at a jump from a=beta(v) to b=beta(v+w)
is

    eta(b)-eta(a)-eta'(a)(b-a)
       =int_(between a and b) eta''(xi)|b-xi|d xi.

It gives exactly BPA21--23, including the factor

    int m_(v,q)(d xi)=(1/2)Gamma_g beta(v).

The small canonical drift cancels in this Bregman remainder.
The bound from A2 makes the positive source finite on finite time
strips. At each finite v the variance production is positive, so
every positive weighted-population region has positive source mass.
Tonelli with the explicit Lebesgue d xi factor shows that the source
gives zero mass to ANY Borel graph xi=b0(t,x). No weak-convergence
claim on a discontinuous graph is used.

On NCM's same original compact population, g has a positive minimum
and Gamma_g beta has its compact positive lower bound. Integrating
that genuine compact mass proves BPA26, up to the harmless factor
one half already included in its constant. This does not condition
the future law on survival or replace its row.

## A6. All velocity-coordinate entropies and the exact anomaly

The first two moment equations imply

    p b_t+j b_y+J_y=c1-b c0.

Therefore

    [p eta(b)]_t+[j eta(b)+eta'(b)J]_y
      =eta'(b)c1+[eta(b)-b eta'(b)]c0+eta''(b)J b_y.

Subtracting from the eta moment equation gives BPA28 with the
displayed sign and coefficient. Substituting the ground chain
rule gives exactly BPA29; no posterior coefficient is factored.

Because E_mu_y(beta-b)=0,

    D_eta=E_mu_y[eta(beta)-eta(b)-eta'(b)(beta-b)].

Likewise F_eta equals the same Bregman expression multiplied by
the physical velocity v. Taylor's theorem therefore gives

    |D_eta|<=C_eta pi,
    |F_eta|<=C_eta E_mu_y[|v|(beta-b)^2],

and the source remainder is C_eta sqrt(p pi)+C_eta pi.
The flux estimate in A4 pays F_eta. This verifies BPA30 globally
on each compact physical-time buffer.

After testing against compact smooth psi, the D and F divergences
are paired with derivatives of psi and tend to zero under whole
readability. The remaining spatial approximate-identity error is
at most epsilon times the source mass and the Gaussian first
moment. Thus the four terms in BPA32 are exactly

    epsilon,  sqrt(e_epsilon),  e_epsilon,
                         e_epsilon^(sigma/(1+sigma)).

For any smooth compact coordinate test q, choose eta''=q on the
bounded beta interval. This proves BPA31 with no convexity
restriction on q. At eta(z)=z^2 it reduces to A1 and the factor
2 source anomaly. The existence of the required limit does not
bound its absolute variation uniformly.

## A7. The entropy-divergence argument retains the correct measures

The reference nu_epsilon is supported at the observed coordinate b;
the signed anomaly B_epsilon and its positive magnitude A_epsilon
have that SAME support, and

    A_epsilon=f_epsilon nu_epsilon,
    f_epsilon=(J/p)|b_y|>=0,     |B_epsilon|<=A_epsilon.

At every fixed epsilon these measures are finite after the compact
psi/chi cutoffs, by the local regularity in A3. The prediction
convergence from A4 and the approximate identity imply

    nu_epsilon -> psi chi(b0) rho delta_(b0).

To see this directly, replace observed b by the true beta(V)=b0(t,X)
in a bounded continuous test using the integrated square error;
then replace X+epsilon Z by X. All cutoffs are bounded and no
unweighted velocity moment enters.

If int ell(f_epsilon)dnu_epsilon were bounded on a sequence,
superlinearity and bounded reference masses would bound the
masses of A_epsilon. Their support is contained in one compact
(t,y,xi) set. Weakly convergent subsequences A and B therefore
exist. The displayed convex dual formula for finite-measure
relative entropy gives joint lower semicontinuity, hence
A absolutely continuous with respect to the graph reference.
Passing the positivity of A_epsilon+/-B_epsilon yields |B|<=A.

BPA31 determines B on products of smooth spacetime and coordinate
tests. Such products determine finite measures on the common
compact support, so B=psi chi M_beta. This is a nonzero positive
measure by the cutoff choice. It gives zero mass to the graph by
A5, contradicting B<<A<<nu_*. The argument therefore excludes
every bounded-entropy subsequence, proving divergence to infinity
rather than merely an unbounded limsup.

For each r>1, ell(a)<=C_r(1+a^r), while the reference masses are
uniformly bounded. A bounded r-th-power subsequence would imply
a bounded entropy subsequence. This proves BPA36.

## A8. Provenance and remaining mathematical scope

QSA already has the whole-population pressure anomaly and its
conservative factor two. VRA already has the velocity-resolved
source and the variational relative-entropy divergence mechanism.
MC already uses arctan in a full-tail monotone covariance chart.
BPA credits these inputs and does not present them as new.

The new checked payment is the endpoint-grounded full-tail
implementation together with the explicit flux power
e_epsilon^(sigma/(1+sigma)); it permits the same anomaly argument
without changing to a bounded-jump law or assuming a third velocity
moment. The relative ground potential and canonical drift remain
visible.

The whole-graph premise is essential. A native immutable spatial
BIT does not imply readability of the entire beta(V), and the
displayed transport identities cannot be restricted to a Borel
singular carrier without paying its incoming and outgoing flux.
Even under whole readability, BPA proves necessary commutator
concentration, not an upper estimate that rules it out. Those
remaining obligations are stated correctly in the source.
