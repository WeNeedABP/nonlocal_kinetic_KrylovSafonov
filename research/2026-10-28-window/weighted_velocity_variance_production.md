# Actual weighted velocity variance and the cubic spatial prediction defect

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: auxiliary theorem candidate, author reconstructed; separate review
requested. This is an actual-law moment/variance estimate. It neither
restricts a forward equation to its singular component nor proves the
unrestricted projected-covariance or label theorem.

The qualitative exclusion of a WHOLE occupation graph under spatial
continuity has a separate Palm/time-Lusin proof developed in this window.
The contribution here is a quantitative variance-production inequality
and an explicit cubic prediction remainder. No novelty claim is made
for the general perspective-entropy algebra.

## WVP1. Actual laws, weights, and observation

Let Z=(X,V) on [0,T] be an existing conservative kinetic semimartingale in
dimension d, with X'=V, no continuous velocity martingale, zero symmetric
truncation drift, and predictable even stable multiplier

    lambda<=k_t(w)<=Lambda,       nu(dw)=|w|^(-d-sigma)dw,
    0<sigma<2.

It may depend on the whole past. An additional receiving-jump component
of total rate at most q is allowed; its receiving distribution is arbitrary.
All tests below are bounded, so no receiving moment or initial moment is
needed. The constants may depend on q.

Fix R>0 and a radial smooth velocity weight w, with

    0<=w<=1,       w>0 on B_R,       w=0 outside B_R,

flat to infinite order at the boundary. For example normalize
`exp[-1/(R^2-|v|^2)]` inside B_R and set it to zero outside. Fix also a
positive smooth spatial weight theta with

    0<theta<=1,       |grad theta|<=L_theta theta.

The choice `theta(x)=exp[-sqrt(1+|x|^2)]` is sufficient. Let phi be a
positive smooth probability density on R^d with

    |grad log phi|<=C_phi,       integral |z|^3 phi(z)dz<infinity.

A normalized `(1+|z|^2)^(-m)` with `2m>d+3` works. Put
`phi_r(x)=r^(-d)phi(x/r)`, for 0<r<=1. This is only a spatial observation,
not an added physical noise or a replacement process.

At each physical time, convolve the weighted phase moments in x:

    rho_r(x)=E[theta(X_t)w(V_t)phi_r(x-X_t)],
    m_r(x)=E[theta(X_t)w(V_t)V_t phi_r(x-X_t)],
    P_r(x)=E[theta(X_t)w(V_t)V_t tensor V_t phi_r(x-X_t)],
    b_r=m_r/rho_r,       C_r=P_r/rho_r-b_r tensor b_r,
    U_r=rho_r tr C_r,
    E_r(t)=integral U_r dx,
    J_r(t)=integral rho_r(tr C_r)^(3/2)dx,
    M(t)=E[theta(X_t)w(V_t)].

Ratios at zero total mass are assigned zero. On every nonzero posterior,
`|b_r|<=R` and C_r is positive semidefinite. No phase density is assumed.

There are c>0 and C<infinity, depending only on the displayed structural
parameters and fixed weights, such that in physical-time distributions

    dE_r/dt >= c M(t)-C E_r(t)-C r^(-1)J_r(t).             (WVP1.1)

In particular

    c integral_0^T M(t)dt
       <=E_r(T)+C integral_0^T E_r(t)dt
                        +C r^(-1)integral_0^T J_r(t)dt.  (WVP1.2)

The nonnegative initial variance was discarded only in this last inequality.
All constants are independent of the actual control, the law, r, and any
regularity of a conditional velocity field.

## WVP2. A uniform positive production test

For b in the closed ball B_R define the nonnegative smooth compact test

    psi_b(v)=w(v)|v-b|^2.

There are epsilon_0,c_0,C_0>0, uniform in b and in every admissible even
multiplier k, such that

    L_k psi_b(v)>=c_0 1_{|v-b|<=epsilon_0}-C_0 psi_b(v).   (WVP2.1)

Here L_k is the full original velocity generator, with its centered
second-difference convention. This estimate uses the lower bound as well
as the upper bound.

Proof. At v=b the test is zero and every receiving term is nonnegative.
The stable lower bound gives

    L_k psi_b(b)>=lambda integral w(u)|u-b|^(2-d-sigma)du.

This integral is uniformly positive on the compact set |b|<=R. For example
integrate over a fixed interior ball; its weighted squared-distance integral
has a positive minimum as b varies. The local singularity is integrable
because sigma<2. The generators of this compact smooth family are uniformly
continuous in the base v: the L1 norm of its centered second-difference
change is uniformly small, with second derivatives paying zero and the
stable tail paying infinity. Comparing with the SAME admissible multiplier
at v=b therefore gives a uniform positive lower bound when |v-b| is small.
No continuity of the actual k in v is used.

There is also a uniform positive lower bound just inside the outer boundary
of B_R. Write a=dist(v,partial B_R). In the part |h|<a/2, the possible
negative centered contribution is at most

    C a^(2-sigma) sup_(|u-v|<a/2) |D^2 psi_b(u)| = o(1)

as a decreases to zero, uniformly in b, by flatness of w. In |h|>=a/2,
the negative part is at most `C psi_b(v)a^(-sigma)=o(1)`.
The positive receiving contribution from a fixed interior ball is bounded
below uniformly in b and in v near that outer boundary: the weighted
integral of |u-b|^2 over this ball has a strictly positive minimum, and
|u-v| is bounded above and away from zero. The lower bound lambda pays
this contribution. Thus L_k psi_b>=0 in one fixed outer collar.

Outside B_R, psi_b(v)=0 and its generator is nonnegative. On the remaining
compact interior, away from |v-b|<=epsilon_0, the value psi_b(v) has a
positive uniform lower bound while its generator has a uniform absolute
bound. Enlarging C_0 proves (WVP2.1) everywhere.

An additional receiving generator R_t of rate at most q satisfies
`R_t psi_b(v)>=-q psi_b(v)`, since psi_b is nonnegative. It therefore
only enlarges C_0; no property of the receiving tails enters this step.

## WVP3. Exact moment and variance identity

Before convolution, apply the actual weak generator identity to the bounded
velocity tests

    f_0=w,       f_1=wv,       f_2=w|v|^2.

Their derivatives, the tests themselves, and V f_j are bounded. Their stable
generators are uniformly bounded by the centered second-difference estimate.
After multiplying by theta and convolving in x, the exact moment equations are

    partial_t rho_r+div_x m_r=s_(0,r),
    partial_t m_r+Div_x P_r=s_(1,r),
    partial_t tr P_r+div_x R_r=s_(2,r),

where

    R_r(x)=E[theta(X_t)w(V_t)|V_t|^2 V_t phi_r(x-X_t)],
    s_(j,r)=phi_r *_x E[theta(X_t)(L_k+R_t)f_j(V_t)
                               +(grad theta(X_t).V_t)f_j(V_t)]delta_(X_t).

Each source has finite total variation uniformly in physical time. This is
the conservative actual law; there is no silently dropped exit term.

Set

    F_r=R_r-2P_r b_r+|b_r|^2 m_r,
    S_r=s_(2,r)-2b_r.s_(1,r)+|b_r|^2s_(0,r).

The perspective chain/product rule gives the EXACT distributional identity

    partial_t U_r+div_x F_r
                   =S_r-2rho_r C_r:grad_x b_r.           (WVP3.1)

For example, subtract the equation for rho_r|b_r|^2 from that for tr P_r;
the unmatched transport derivative is exactly twice the covariance matrix
contracted with grad b_r. Its sign is not discarded in the identity.

Here is a direct regularity justification. At fixed r>0, the convolved
moments have L1 spatial derivatives and L1 physical-time derivatives by
their displayed equations. The perspective derivatives `- |b_r|^2` and
`2b_r` are bounded by R^2 and 2R on the moment cone. The ordinary absolutely
continuous chain rule therefore applies where rho_r>0. On its zero set
all moments vanish and their time derivatives vanish almost everywhere;
one can equally add a small fixed positive reference mass with velocity
zero and pass to zero using the same bounded derivatives. Spatial product
identities follow by the smooth positive convolution and the same convention.

The flux has finite L1 norm: its integrand is
`theta w V |V-b_r|^2`, with |V|<=R wherever w is nonzero. Spatial cutoffs
can therefore be sent to infinity in (WVP3.1), giving its whole-space
integrated version without a boundary term. In particular E_r is absolutely
continuous on the physical interval.

## WVP4. Pay the source and isolate the cubic commutator

At each output x, b_r(t,x) is just a fixed parameter in the hidden source
integral. Hence the collision part of S_r is exactly

    E[theta(X_t)phi_r(x-X_t)
                         (L_k+R_t)psi_(b_r(t,x))(V_t)].

Apply WVP2. Since w<=1, for each posterior

    E[theta phi_r 1_{|V-b_r|<=epsilon_0}]
       >=rho_r-epsilon_0^(-2)U_r.

The spatial-weight source is
`E[(grad theta(X_t).V_t)phi_r psi_(b_r)(V_t)]`; its negative part is at
most L_theta R U_r. Integrating these facts yields

    integral S_r dx>=c M(t)-C E_r(t).                   (WVP4.1)

For the transport term, view the normalized weighted hidden law as a prior
and the spatial convolution as the independent observation O=X+rG, with
density phi for G. Quotient differentiation gives

    grad_x b_r(x)
      =E[(V-b_r(x)) tensor grad_x log phi_r(x-X) | O=x],
    |grad_x b_r(x)|_F<=C_phi r^(-1)sqrt(tr C_r(x)).     (WVP4.2)

This is a pointwise conditional Cauchy–Schwarz estimate. Positivity of C_r
also gives `|C_r|_F<=tr C_r`. Therefore

    |integral rho_r C_r:grad b_r dx|<=C r^(-1)J_r(t).   (WVP4.3)

Combining (WVP3.1), (WVP4.1), and (WVP4.3) proves WVP1.
The original lower-bound collision production is paid explicitly; it is
not identified with a color-energy error or with an invented smooth law.

## WVP5. Quantitative approximate-graph budget

Let g(t,x) be any Borel field with values in B_R and a uniform spatial
Hölder bound

    |g(t,x)-g(t,y)|<=H|x-y|^eta,       0<eta<=1.

No time regularity is needed. Define its actual weighted prediction defects

    D_p(t)=E[theta(X_t)w(V_t)|V_t-g(t,X_t)|^p],       p=2,3.

Conditional-mean optimality and the conditional L3/L2 inequality give

    E_r(t)<=C[D_2(t)+H^2 r^(2eta) M(t)],
    J_r(t)<=C[D_3(t)+H^3 r^(3eta) M(t)].              (WVP5.1)

To verify the second estimate without assuming a pointwise covariance bound,
use g(t,O) as a comparison value. Then
`(tr C_r)^(3/2)<=E[|V-g(t,O)|^3|O]`. Decompose the error into
`V-g(t,X)` and `g(t,X)-g(t,X+rG)`, and integrate the finite third moment
of the observation. The first estimate is the corresponding square-error
argument. Rare posterior observations cause no loss.

Since |V| and |g| are at most R under the weighted prior, D_3<=2R D_2.
If `delta=sup_(0<=t<=T) D_2(t)` and `Mcal=integral_0^T M(t)dt`, WVP1 gives

    c Mcal<=C[(1+T)(delta+H^2 r^(2eta))
                       +T R delta/r+T H^3 r^(3eta-1)]          (WVP5.2)

for every 0<r<=1. Constants absorb the fixed observation moments and the
structural parameters, not H,delta or r.

If eta>1/3 and Mcal>=m_*>0, first choose r small enough that the two
H-dependent terms are at most c m_*/2. The remaining inequality gives
an explicit strictly positive lower bound for delta, for example

    delta>=c' m_* r/[1+T+TR].                           (WVP5.3)

One permitted r is the minimum of 1 and

    [c_* m_*/((1+T)(1+H^2))]^(1/(2eta)),
    [c_* m_*/(T(1+H^3))]^(1/(3eta-1)),

where c_*>0 is sufficiently small and structural. Placing it inside the
powers keeps the stated dependence explicit as eta approaches 1/3.

This is an approximate-monokinetic budget for the ENTIRE weighted actual
occupation. It has no premise that the law was produced by this graph.
The positive mass m_* is an explicit additional quantitative input. For
compact initial data it is available on a sufficiently short fixed
interval by the stable maximal estimate, choosing R to contain the initial
velocities and using the positive lower bounds of theta,w on that event.
If the optional receiving component is present, also exclude its jumps;
their probability is at most qT and is included in this short-time choice.

## WVP6. What remains without a regular predictor

Suppose the entire weighted occupation is monokinetic with some merely
Borel velocity predictor g, and choose an endpoint T where this holds for
the terminal weighted law as well. Static spatial approximate-identity
prediction gives E_r(T)->0 and integral E_r(t)dt->0. WVP1 then forces

    liminf_(r->0) r^(-1)integral_0^T J_r(t)dt
                                      >=c' Mcal>0.             (WVP6.1)

Thus an actual Borel graph cannot have a vanishing cubic spatial prediction
defect at this scale. The inequality identifies the exact commutator that
can sustain a rough graph; boundedness and pointwise zero-noise prediction
alone do not pay it. Formula (WVP5.1) explains the exponent 1/3 in the
quantitative Hölder sufficient estimate.

This does NOT exclude a graph carried only by the singular part of projected
occupation. Multiplying the moment equations by an arbitrary singular-support
indicator is not legitimate, and the remaining conditional population can
carry variance and transport flux. Nor does a positive averaged covariance
give the determinant tail needed by PWI. A local graph/component theorem
requires a separate localization or trace argument. The existing Palm proof
already excludes a whole spatially continuous graph qualitatively; WVP's
role is the actual quantitative inequality and its explicit remainder.

Next executable obligation: control the cubic prediction term for the
solution-selected law, or localize WVP1 to the candidate singular/low-covariance
component without introducing an uncontrolled source. The full original color
energy does not by itself control this velocity prediction term.
