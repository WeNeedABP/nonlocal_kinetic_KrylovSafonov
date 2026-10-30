# Quantitative endpoint information contraction for the actual Stein bridge

Date: 2026-10-30. Author: `/root`.
Status: proved from the smooth reversible approximations used by SDR,
subject to independent audit. These are conditional, within-one-bridge
information estimates. The incoming-history posterior is not eliminated.

Inputs are SDK, Git blob `793d9e87978f113b1b146d3c265e72f5d867919b`,
and SDR, Git blob `ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4`.
Write `p=f g`, where g is the standard d-dimensional Gaussian density,
`a<=f<=b`, integral p=1, f is even, and the SDK matrix obeys

    ell I<=tau_f<=L I,       div(tau_f p)=-z p.

The actual dilation bridge has `Y_u=sqrt(u) Z_(log u)`, for the stationary
reversible OU law constructed in SDR. Its endpoint is `Y_1=Z_0`.
Let `kappa=a ell/(2b)>0`. Constants below are uniform over all these tilts.

## EIC1. A uniform smooth spectral gap, with all constants displayed

For every smooth h, Gaussian Poincare and comparison give

    Var_p(h)
       <=integral (h-E_g h)^2 p
       <=b Var_g(h)
       <=b integral |grad h|^2 g
       <=(b/a) integral |grad h|^2 p
       <=[2b/(a ell)] E_f(h,h),                         (EIC1)

where `E_f(h,h)=(1/2)integral grad h.tau_f.grad h p`.
The same bound holds for every smooth regularization `f_n` in SDR,
with the SAME a,b,ell. Its reversible Markov semigroup P_t therefore
satisfies, first for smooth h and then by L2 density,

    ||P_t h-E_p h||_(L2(p))
                       <=exp(-kappa t)||h-E_p h||_(L2(p)). (EIC2)

Indeed differentiating its variance gives minus twice its Dirichlet
energy; EIC1 then gives the differential inequality with coefficient
`2 kappa`. Invariance, the smooth semigroup and Gaussian cutoff estimates
needed for this differentiation are already established in SDR2.

The SDK construction preserves parity: `tau_f(-z)=tau_f(z)` for even f.
Thus P_t preserves even functions. For even h, the Gaussian Poincare
constant is 1/2: expansion in the orthogonal Gaussian Hermite basis
has no degree-one component and its first nonconstant even degree is
two. Applying the same comparison proves EIC1 with an extra factor
1/2 on its right. Consequently EIC2 has decay `exp(-2 kappa t)`
on the centered even subspace. This optional parity improvement is not
used for arbitrary endpoint labels.

## EIC2. Pass two-point estimates through the joint SDR construction

At every smooth level, stationarity, reversibility and EIC2 give

    |Cov(phi(Z_s),psi(Z_t))|
       <=exp(-kappa |t-s|)
                         sqrt(Var_p(phi) Var_p(psi)).    (EIC3)

Only a TWO-POINT assertion is needed. There is no need to infer Markov
uniqueness or a strong Markov property for the final Borel coefficient.

Here are details for SDR's single joint-parameter subsequence. Fix its
parameter probability pi. For bounded continuous state tests phi,psi
and a bounded continuous nonnegative parameter weight rho(f), integrate
both signs of EIC3 against rho(f) pi(df). The joint path weak convergence
pays the two-time expectation. Its product-of-means and variance bounds
converge by `p_(f,n)->p_f` in L1, dominated uniformly by the fixed Gaussian
bounds. The right side thus converges by dominated convergence as well.
The inequality holds in the joint limit for all such rho. Approximation
in L1(pi) extends it to bounded nonnegative Borel rho, because all the
tested expressions are uniformly bounded. Hence the pointwise inequality
holds for pi-almost every f. Choose a countable dense collection of state
tests and rational time pairs before taking the common exceptional set.
Continuity of the paths and L2(p_f) density extend the result to every
fixed real time pair and all L2 state functions, on that same full pi-set.

By duality in L2(p_f), the final conditional expectation operator obeys

    ||E[psi(Z_t)|Z_s]-E_p psi||_(L2(p))
         <=exp(-kappa |t-s|)||psi-E_p psi||_(L2(p)).       (EIC4)

For even psi the right side improves to `exp(-2 kappa |t-s|)`.
To see this without assuming a final Markov property, first pass the
smooth mixed correlation estimate with even psi and arbitrary phi;
the even projection of phi is the only part contributing, and has no
larger variance. Then apply the same duality.

Rescaling to the dilation coordinates gives the principal conclusion:

    ||E[psi(Y_1)|Y_u]-E_p psi||_(L2(p_u))
                   <=u^kappa ||psi-E_p psi||_(L2(p)),
    0<u<=1.                                           (EIC5)

The decay is toward the conditional endpoint mean for this frozen row.
It is not decay toward an unconditional mean over incoming histories.

## EIC3. Entropy contraction, proved by the same approximations

The variational formula for nonnegative F is

    Ent_p(F)=inf_(c>0) integral [F log(F/c)-F+c] p.

The bracket is nonnegative. Taking `c=E_g F`, comparison with g and
Gaussian logarithmic Sobolev give

    Ent_p(h^2)
       <=b Ent_g(h^2)
       <=2b integral |grad h|^2 g
       <=(2b/a) integral |grad h|^2 p
       <=[4b/(a ell)] E_f(h,h).                        (EIC6)

For a positive normalized smooth endpoint likelihood r, the smooth
semigroup entropy derivative is

    d/dt Ent_p(P_t r)
       =-(1/2) integral
              grad(P_t r).tau_f.grad(P_t r)/(P_t r) p.

Putting `h=sqrt(P_t r)` into EIC6 proves

    Ent_p(P_t r)<=exp(-2 kappa t) Ent_p(r).             (EIC7)

The convention `0 log 0=0`, truncation and normalization extend this
to every probability density r with finite relative entropy.

For clarity, EIC7 also passes to the FINAL two-point conditional
expectation operator without requiring a final semigroup theorem.
For bounded continuous nonnegative r with positive normalizing mean,
tilt the smooth two-time joint law by `r(Z_t)/E_(p_n)r` and project to
Z_s. These tilted marginals converge weakly by the joint construction;
their reference marginals p_n converge in total variation. Relative
entropy is lower semicontinuous under weak convergence of BOTH measures,
as follows from its bounded-continuous variational formula. The endpoint
entropy converges directly by dominated convergence. Localizing in the
parameter can equivalently be done using joint relative entropy and its
disintegration, or by the same nonnegative weights as in EIC2.

One detailed joint version avoids incorrectly interchanging a liminf
with parameter disintegration. On a Borel parameter set A of positive
pi mass, normalize pi restricted to A. For a fixed bounded continuous
state likelihood r, normalize it separately by E_(p_(f,n))r. The joint
endpoint and projected measures retain that SAME normalized parameter
marginal. The smooth joint entropy inequality is the integral of EIC7;
the preceding weak convergence and entropy lower semicontinuity prove
it for the limiting joint measures. Their entropy disintegrates as the
integral of the conditional entropy over f. Since A is arbitrary, the
pointwise entropy inequality holds pi-almost everywhere. A countable
dense algebra of positive state likelihoods, followed by approximation
in `L1(p)` and of `r log r`, gives every finite-entropy r on a common
full parameter set. For arbitrary Borel A, approximate its indicator
in L1(pi); fixed parameter marginals and bounded r make the errors
uniform. This supplies the required weak convergence of the restricted
joint measures.

Thus if `r>=0`, integral r p=1, then the final bridge satisfies

    Ent_(p_u)(E[r(Y_1)|Y_u])
                          <=u^(2 kappa) Ent_p(r).       (EIC8)

An especially useful formulation is for a finite-valued endpoint label
B, coupled to Y_1 by any channel, independently of the auxiliary bridge
given Y_1. Apply EIC8 to the endpoint likelihood of each label and
sum with its probability. This proves the strong data-processing bound

    Information(B;Y_u)<=u^(2 kappa) Information(B;Y_1). (EIC9)

Both informations are relative to this one fixed prehistory/row. An
infinite right side makes the inequality vacuous; for a finite label
it is bounded by its ordinary discrete entropy. No pointwise density
bound or total-variation contraction coefficient is asserted.

## EIC4. Exact insertion into an existing physical law

SDR chooses pi from a positive finite weighting of the EXISTING actual
atoms. A pi-null parameter set is therefore encountered at no actual
atom almost surely. All the estimates above apply at every attached
bridge with the same structural kappa. Condition on the actual
prehistory and the independent common clock information used in SLC.
Let F be a bounded functional of the ORIGINAL physical path, including
its future, and let

    psi(w)=E[F | that prehistory, current endpoint Y_1=w].

By the endpoint-disintegrated attachment, the auxiliary bridge is
independent of the remaining original physical data given this endpoint
and prehistory. Therefore EIC5 and conditional Jensen give

    E[ |E[F|prehistory,Y_u]-E[F|prehistory]|^2
                                                   |prehistory]
       <=u^(2 kappa) Var(F|prehistory).                 (EIC10)

The conditional notation retains the clock data and any fixed incoming
parameters throughout. Physical scaling `V_u=V_pre+sqrt(Q)Y_u` leaves
this information inequality unchanged. Similarly EIC9 applies to a
finite-valued original-future label conditional on that prehistory.

In particular the squared centered posterior is integrable against
`du/u` at the bridge start:

    integral_0^1 E[|E[F|prehistory,Y_u]-E[F|prehistory]|^2
                                   |prehistory] du/u
                 <=Var(F|prehistory)/(2 kappa).        (EIC11)

After adding an observation of the INCOMING history, its conditional
mean can vary with that observation. EIC10 does not bound that additional
posterior variation. Nor does it apply directly to a label depending
on the auxiliary current bridge path itself rather than the original
physical data. These distinctions prevent using EIC11 to claim the
chronological incoming-posterior estimate or the exact target.
