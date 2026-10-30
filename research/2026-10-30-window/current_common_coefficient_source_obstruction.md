# A common full stable kernel does not propagate the fresh-source curvature budget

Date: 2026-10-30. Author: /root/sharp_current.
Status: written auxiliary consequence of exact saved constructions; self-checked
and independently reconstructed by /root/scalar_defect in
scalar_audit_common_source_obstruction.md. This is an obstruction to a proposed source
estimate, not a counterexample to the classical Hölder target.

## CCP1. Precise assertion

For d=1, every 0<sigma<2 and every strict interval 0<lambda<Lambda, there
is ONE Borel increment-even stable-comparable coefficient k(t,x,v,w) and
two actual conservative kinetic martingale laws for that coefficient such
that all the following statements hold.

1. Their mixture carries an initially measurable fair bit I. The two
   component processes may be realized independently; no common noise or
   interaction is required.
2. There is a literal finite first-receiver channel of the original jump
   measure. Its receiving source has the form

       rho_s(dx,dI,dv)=mu_s(dx,dI) r_ell(v)dv,

   where r_ell is one fixed smooth strictly positive stable-tail probability
   density. On a positive birth interval [0,S], its mass r_s is bounded
   above and below, and each normalized tag mass has a fixed positive
   lower bound.
3. Every descendant follows the FULL original process, with no removal of
   the receiving channel or conditioning on future survival.
4. If D_s(a,h) is the unnormalized Bayes variance of I observed through
   SFC's standard unrevealed kinetic copy of horizon h, then

       D_s(a,h) -> 0 as h -> 0

   for almost every pair of birth time s and positive age a in the
   selected horizon.
5. At the literal birth edge, CBR's normalized curvature bound is uniform:

       integral_0^H B_s(0,h) dh <= C log(1+H/ell^sigma).

   Nevertheless, for every fixed 0<a0<H<A, the normalized positive
   coefficient current satisfies

       lim_(epsilon->0) integral_0^S integral_{
           a>=0, h>=epsilon, a0<=a+h<=H}
               [T_s(a,h)/D_s(a,h)]_+ da dh ds = infinity.       (CCP1)

Here all currents are computed with the original descendant coefficient
and the correct birth-time-conditioned prior. In particular, a universal
source-to-positive-age upper bound using only stable characteristics,
increment evenness, one common state coefficient, literal fresh product
sources, and independent populations is false.

The assertion does NOT include a continuous classical sharp field,
the O(alpha) unclipped field martingale, or its fixed-scale spatial
classifier. In fact this construction has an immediate fresh-velocity
re-encoding interface that such a field must pay. The exact research
target and the sharp-field current estimate remain open.

## CCP2. Frozen dependencies and the actual common coefficient

Use these exact repository sources:

- PTD, ../2026-10-29-window/trace_phase_tag_dense_spatial_foci.md,
  blob 704b0db4d7aa88587ca787530eeca2bac9567e0b, PTD1--6.
- CBR, ../2026-10-29-window/binary_curvature_budget_and_fresh_receiver.md,
  blob 5dd3b3572b229db29b7b87e036d95964a0d24507, CBR1--3.
- CAR, ../2026-10-29-window/binary_campbell_age_rectangle.md,
  blob 9da361ce0edc205eed5a4e49bb0c1246426fb187, CAR1, CAR3--4.
- FSR, ../2026-10-29-window/binary_first_source_sharp_age_rate.md,
  blob 6fb7eaad472123708ea8e09d8c73de2dd1147381, FSR1.
- SFC, ../../standard_unrevealed_future_copy_balance_20261027a.md,
  blob e408d5a447d86aa2e26fb8b807dcd2c12fbe1967, SFC1--3.

PTD constructs raw laws Q_+ and Q_- and disjoint Borel phase carriers
B_- and B_+ satisfying, from every earlier deterministic starting point,

    Q_+((t,X_t,V_t) in B_-)=1,
    Q_-((t,X_t,V_t) in B_+)=1,             every deterministic t>s. (CCP2)

The carrier formula is universal over the starting point and starting
time. The single coefficient

    khat = 1_(B_-) k_+ + 1_(B_-^c) k_-

has both raw laws as actual martingale laws, because its generator agrees
with the corresponding raw generator dt times law almost everywhere.
It retains exactly the prescribed bounds lambda,Lambda and increment
evenness. The construction requires lambda<Lambda; no assertion is made
at the additive endpoint lambda=Lambda.

Start both raw laws from the SAME smooth compact initial phase law, and
form their fair mixture with I=1 on Q_+ and I=0 on Q_-. This makes the
initial tag independent of phase. PTD's universal carriers apply after
every positive deterministic time. They imply phase readability, not
position-only readability in physical-time occupation.

The construction of independent populations is literal: take the product
of Q_+ and Q_-. Their paths and jump measures are independent, and each
still solves the same state-coefficient martingale problem khat. No
uniqueness of that glued martingale problem is asserted or needed.

## CCP3. An original first-receiver channel retains both tags

Fix a small positive horizon T and S,A>0 with S+A<=T. Uniform stable
maximal beta moments, for 0<beta<min(1,sigma), allow a fixed R such that

    P(I=i, |V_t|<=R) >= 3/8,       i=0,1, 0<=t<=T.

Choose a smooth cutoff chi_R equal to one on |v|<=R and supported on
|v|<=2R. Take CBR3's fixed smooth stable-tail r_ell. The lower stable
bound dominates

    J_z(dv') = q chi_R(v) r_ell(v')dv'

for a sufficiently small q>0. Decrease q until qT<=1/8. Mark this
channel on the ORIGINAL full jump measure and record its first jump tau.
Its receiving source at s is exactly

    rho_s(dx,dI,dv')
       = q E[1_(N_(s-)=0) chi_R(V_s) delta_(X_s,I)](dx,dI)
                                                     r_ell(v')dv'.

Each tag source mass is at least q(3/8-1/8)=q/4. Therefore

    q/2 <= r_s <= q,

and each normalized tag mass is at least 1/4. The source also has a
uniform spatial beta moment, since its birth rate is bounded and the
original phase moments are uniform. The normalized receiving velocity
has the fixed r_ell law, independently of the source position and tag.

The no-earlier-selection factor is past-measurable. It does not depend
on the new receiving mark and does not alter the future jump law.
All jumps after the recorded receiver remain present. CAR1's optional
sampling and disintegration prove the exact future martingale identities.

The carrier transfers to these original source records without ANY
restart or uniqueness assertion. Let bad(t) indicate failure of the
phase-carrier identity for the retained branch. PTD and Fubini give
integral_0^T bad(t)dt=0 almost surely. Pathwise one therefore has

    1_(tau<=S) integral_0^A bad(tau+a)da=0.

Taking expectations and disintegrating in tau proves carrier readability
for almost every (s,a) under the actual post-birth cohort. This is exactly
the quantifier needed for the strip/Fatou argument below. It is also the
recorded-cohort argument CAR2 uses for spatial labels. No uniqueness of
the glued coefficient, conditional restart representation, or exceptional
stopping-time trace is inserted.

## CCP4. The initial curvature is finite, but the descendant label is exact

At birth, rho_s is precisely the product prior in CBR2. Hence, regardless
of the attached coefficient or of the spatial source measure,

    integral_0^H B_s(0,h)dh <= C log(1+H/ell^sigma).          (CCP3)

The coefficient may retain the branch in its latent history; the current
is also compatible with the common-state representation khat. CBR2
explicitly permits such attached coefficients.

For almost every birth-time/positive-age pair, the transferred carrier
assertion makes I a Borel function of the phase. For a finite phase probability mu and
a bounded Borel label I=b(Z), convolution observation Z+G_h with
G_h->0 in probability has Bayes risk tending to zero. Indeed approximate
b in L2(mu) by a bounded continuous function g, use g(Z+G_h) as an
estimator, and pass h->0 before the approximation error. Therefore

    D_s(a,h) ->0,            a>0,                         (CCP4)

for the correct conditional source priors.

For h>0 both convolved tagged densities are strictly positive. Thus
0<D_s(a,h)<=r_s/4. At birth, both tag masses and the spatial moment
bound put fixed positive mass of both tags in a common compact phase
ball. Positivity of the stable-copy density on compact differences then
gives a uniform lower bound

    D_s(0,h)/r_s >= c_(a0,H)>0,       a0<=h<=H.          (CCP5)

No density or common carrier of the two spatial source laws is used.

## CCP5. Exact directed identity and divergence

The immutable tag has no live field cross or source. SFC/CAR give

    (partial_a-partial_h)D_s(a,h) = -T_s(a,h).          (CCP6)

For each epsilon>0 this is the usual positive-copy-horizon identity;
all currents on the displayed compact strip are integrable. Put
d_s=D_s/r_s. Integration of the logarithmic identity on the strip gives

    integral_{a>=0,h>=epsilon,a0<=a+h<=H}
        T_s(a,h)/D_s(a,h) da dh
      = integral_a0^H log d_s(0,h) dh
          - integral_(a0-epsilon)^(H-epsilon)
                                      log d_s(a,epsilon) da. (CCP7)

Both sloping boundaries are tangent to the directed vector (1,-1);
their contributions cancel, and all remaining edges appear in (CCP7).

The first term is bounded below uniformly in s by (CCP5). On every
fixed compact positive-age subinterval of (a0,H), (CCP4) and Fatou
applied to -log d_s imply divergence of the negative second term.
Since d_s<=1/4, the same Fatou argument applies after integrating in
birth time over [0,S]. The positive part of the left integrand dominates
the full signed integral. This proves (CCP1).

The same argument shows that a universal finite bound for CBR's finer
positive-before-mark current R_s or its curvature envelope B_s is
impossible under these restricted inputs, since T_s/D_s<=R_s<=B_s.

For comparison, the unnormalized triangle identity is

    integral_{a>=0,h>=epsilon,a+h<=H} T_s da dh
      = integral_epsilon^H D_s(0,h)dh
          - integral_0^(H-epsilon)D_s(a,epsilon)da.

Bounded convergence and (CCP4) give a strictly positive limit. This is
an exact actual-law coefficient-revelation budget from a genuine fresh
product source. It does not transfer or modify the classical field.

## CCP6. What this rules out, and what it leaves available

This consequence makes the remaining input separation concrete.
The required positive-age current upper bound cannot follow solely
from a common Borel coefficient, full original stable characteristics,
a common fresh velocity density, source moments, and independence of
the two populations. All of those are present above, together with
finite literal birth curvature and divergent interior normalized current.

A sharp-family proof must additionally use its CONTINUOUS unclipped
martingale field and quantitative spatial classification, or another
property that excludes PTD's instantaneous phase re-encoding. PTD does
not provide that field. The Borel phase carrier is not an admissible
substitute: it is discontinuous, and its values at literal fresh
receivers are not justified by dt occupation identities.

This is not evidence that the exact Hölder estimate is false. It is
a scoped obstruction to a source-propagation shortcut. The next target
action is to derive an upper bound that explicitly contains the
original sharp field or its spatial classifier and vanishes with
alpha; a statement involving only the common coefficient would be
contradicted by CCP1.
