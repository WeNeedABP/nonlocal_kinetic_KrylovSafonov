# Independent check of the common-coefficient fresh-source obstruction

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.

CANDIDATE_VERSION: CCP, `current_common_coefficient_source_obstruction.md`,
git blob `3d7c8ef09b14ecaab742c7acc41abd0179cfb848`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent mathematical reconstruction.
The reviewer read CCP, the complete PTD and CFU sources, CBR, FSR, CAR's
source and directed-balance sections, and the complete SFC source. No
formal proof checker was used. PTD's earlier Floquet construction and
the external copy-score theorem are retained as frozen dependencies;
this is not a fresh audit of every earlier source underlying them.

SCOPE_CHECKED_AND_NOT_CHECKED: actual common coefficient, literal first
receiver, future-cohort carrier inheritance, positive-copy risk trace,
uniform coarse overlap, and normalized strip divergence. No continuous
sharp field, spatial occupation tag, or classical counterexample is
claimed or obtained.

VERDICT: NO_GAP_FOUND within the stated auxiliary scope, conditional on
the frozen established PTD/CFU and SFC analytic interfaces. The stronger
all-positive-deterministic-age wording can be justified by raw-law
restart uniqueness, but the divergence theorem itself needs only an
almost-every-age statement and has the simpler direct proof below.

## ASC1. What the common coefficient actually supplies

PTD (`704b0db4d7aa88587ca787530eeca2bac9567e0b`) gives two raw
even stable rows and disjoint Borel time-phase carriers B_-,B_+.
Its carrier formula is the same for every earlier deterministic start.
Along each raw law, its appropriate carrier has full measure at every
deterministic positive age, and hence at dt times law almost every point.

The glued row khat equals the appropriate raw row on that occupation.
For compact smooth tests the stable generator is absolutely integrable;
therefore replacing the raw row by khat changes no integrated martingale
test. Both raw laws solve one common Borel state-coefficient martingale
problem with the prescribed lambda,Lambda. This does not assert common
transition kernels or uniqueness of the glued problem. Taking a product
of the two raw probability spaces makes the two populations independent
without changing either marginal's characteristics.

Phase readability is sufficient for the SFC zero-copy limit. It is not
sufficient for OLU's position-only classifier. CCP retains that distinction.

## ASC2. First-source mass and product form

Take the two tagged masses equal to 1/2 and choose R using the uniform
stable maximal beta moment so that each tag retains mass at least 3/8
inside |v|<=R. The selected count has intensity at most q. Consequently

    P(N_(s-)>=1) <= qT <= 1/8.

The surviving departure mass of each tag in the cutoff is at least 1/4.
Its first-receiver source mass is at least q/4. The sum lies in [q/2,q],
so every normalized tagged source mass is at least 1/4. The latter
bound follows using the UPPER total mass q, not the lower one.

For fixed departure v, the selected receiving density is precisely
q chi_R(v) r_ell(v'). The no-earlier-selection event is predictable and
independent of the *new receiving mark conditional on the departure*
in the compensator calculation. Hence the source factors exactly as
mu_s(dx,dI) r_ell(v')dv'. This does not assert independence of future
coefficients. The generally non-even selected subchannel is only marked;
it is never subtracted from the physical process. Thus no hidden velocity
drift or loss of evenness enters the descendant law.

Dividing the departure beta-moment bound by r_s>=q/2 supplies a uniform
spatial beta moment for the normalized source. Its receiving velocity
has the fixed stable-tail density r_ell and a finite beta moment.

## ASC3. The fragile restart/readability step

There are two valid proofs, with different scopes.

### A. The direct occupation proof needed by the divergence

Let E(t,omega) be the indicator that the raw branch is outside its
appropriate PTD phase carrier at physical time t. PTD and Fubini give

    int_0^T E(t,omega)dt=0 almost surely.

At the first selected birth tau, for S+A<=T,

    E[1_(tau<=S) int_0^A E(tau+a,omega)da]=0.          (ASC3.1)

The left side is bounded pathwise by the zero physical-time integral.
Disintegrating the first-receiver measure in s yields phase readability
for almost every pair (s,a), with a>0. No Markov theorem, stopping-time
carrier assertion, or value of the Borel carrier at the receiver itself
is needed. The tag may be unreadable immediately at birth.

This almost-every-(s,a) statement is enough for the later Fatou argument.

### B. The stronger every-positive-age statement

CFU (`316e2ecae8f709b4aeb392beafb5d2961febe594`) establishes uniqueness
of the raw martingale law from every deterministic time and every initial
probability. Optional sampling of a countable compact-test/rational-age
martingale core at tau, followed by disintegration in tau=s, shows that
for almost every s each tagged future cohort solves the corresponding
RAW time-inhomogeneous martingale problem with its actual receiving
initial law. The full original process is continued after birth.

Uniqueness of that raw problem identifies the entire future path law;
this is stronger than a separate assertion for one future endpoint.
PTD's universal carrier property then gives readability at every fixed
deterministic age a>0 for that identified law. The exceptional set of
birth times is chosen before specifying a, using the path-law martingale
core. This argument uses uniqueness of the raw rows, not of khat.

Thus the wording in CCP can be maintained. Proof A is sufficient and
avoids making this stronger restart interface load-bearing.

## ASC4. Initial curvature, positive-copy overlap, and the zero-copy trace

CBR's product-prior theorem allows the attached coefficient to depend
arbitrarily on tag, phase, and latent history. It therefore applies to
the literal receiving source and gives the claimed finite curvature
edge at age zero. It does not claim the product factor survives later.

For positive copy horizon h, both smoothed tagged densities are positive.
For a fixed source-age prior where I is Borel readable from phase,
approximate its bit by a bounded continuous estimator in L2 of that
phase law. The SFC copy tends to zero in probability. The estimator's
copy error therefore vanishes; bounded convergence and then L2
approximation give D_s(a,h)->0. No phase density of the prior is needed.

The uniform initial overlap on h in [a0,H] follows quantitatively from
tag masses and source moments. A fixed compact phase ball contains at
least a fixed positive mass of EACH tag. On a fixed observation ball,
the copy density has a positive minimum on all compact differences and
h in [a0,H], and a finite maximum. Therefore

    D_s(0,h)/r_s >= c_(a0,H)>0.

The same compact-mass argument yields a positive lower bound on any
fixed epsilon strip if needed to justify division by D. SFC's ordinary
positive-horizon current integrability then supplies the logarithmic
identity. The inherited directed-balance analytic interface is used
here; a first velocity moment is not silently inserted for sigma<=1.

## ASC5. Reconstructing the logarithmic divergence

For the immutable tag there is no live-field jump cross and no source.
The exact SFC/CAR identity is

    (partial_a-partial_h)D_s=-T_s.

The birth mass r_s is independent of descendant age. With d_s=D_s/r_s,
integrating the directed derivative of log d_s over

    a>=0, h>=epsilon, a0<=a+h<=H

gives exactly

    int T_s/D_s
      =int_(a0)^H log d_s(0,h)dh
          -int_(a0-epsilon)^(H-epsilon) log d_s(a,epsilon)da.

Both sloping edges are tangent to (1,-1). The incoming h=0-adjacent
edge has the displayed minus sign, which is decisive.

Choose any fixed nonempty compact age interval J strictly inside
(a0,H). For all small epsilon it lies inside the last integration
interval. Since 0<d_s<=1/4, the functions -log d_s are nonnegative,
and by ASC3--4 tend to infinity for almost every (s,a) in [0,S]xJ.
Fatou therefore makes their birth-age integral diverge to infinity.
The first edge is bounded below uniformly in s by the coarse overlap.
Replacing T_s/D_s by its positive part can only increase the integral.
This proves the claimed normalized positive-current divergence.

Likewise bounded convergence in the unnormalized triangle identity
removes its small-copy edge and leaves the strictly positive initial
uncertainty edge. The bounds T_s/D_s<=R_s<=B_s transfer the obstruction
to those finer positive-before-mark/curvature budgets.

## ASC6. Consequence and limit of this audit

The construction rules out a finite positive-age normalized current
bound derived only from the listed common-coefficient, stable-law,
fresh-product-source and independence inputs. It is a useful negative
result because all those inputs hold for these actual laws.

It does not refute a bound using the original continuous sharp field,
its true martingale and O(alpha) source/energy, or its quantitative
position-only classifier. A discontinuous PTD phase carrier is not such
a field. The exact classical Holder target remains unresolved.

## ASC7. Final narrowed revision checked

The reviewer inspected the final CCP revision with git blob
`b45c255fbaedf80a82b1316029a68181beb149ab`. It now states only
almost-every-(birth, positive-age) readability and uses the direct
pathwise occupation argument of ASC3.A. The extra raw-law restart
assertion is removed from the theorem and its proof. This narrowing
does not change the normalized divergence, which needs exactly that
almost-everywhere statement. The verdict NO_GAP_FOUND applies to this
revised version in the same frozen-dependency scope.
