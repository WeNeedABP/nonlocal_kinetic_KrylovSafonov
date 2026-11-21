# HFC36 — Why HNU's uniform contact compact cannot survive the complete current

21 November 2026. Author: `/root/height_particles`.
The precise compatibility question was posed by `/root`.
**Auxiliary interface theorem and exact witness audit, version 2;
review requested.** Version 2 explicitly fixes the exterior-feature
family before any compact-bound claim; the exact first version is
preserved under `../versions/` at blob
`3e0276a8e5300a756f329bee63a4e0576acb7112`.
This does not refute the mathematical target. It proves that one attractive
combination of already established results is unavailable: HNU35's
uniform compact bound for every atom cannot be added unchanged to FMC35's
complete full-residual physical current on a nontrivial live interval.
The obstruction is already visible in one genuine receiving feature.

## 1. The two constructions have different target constraints

HNU35 H17--18 gives, at every common phase center z, pure-color
probabilities mu_(i,z) with EXACT phase mean z, uniformly compact atoms,
and uniformly bounded original own height. They are competitors for the
label-only value because every witness atom has label exactly i. Hence
their label penalty vanishes and H22 supplies a kappa-independent value
bound. H23--28 then localize EVERY active atom, not merely its weighted
mean.

RTM35 R6 instead has physical feature target H:

    V=inf_mu {integral(F+q_z)dmu
                        +(kappa/2)||m(mu)-H||^2},
    m(mu)=integral Psi dmu.                           (HFC1)

Its later complete feature map is injective on probabilities. Matching
only the phase mean of an HNU witness does not match m(mu). Inserting
that witness into HFC1 supplies only

    V(t,z,H)<=C_w+(kappa/2)||m(mu_(i,z))-H||^2.        (HFC2)

The last term cannot be removed. A separate evolving physical target
H_i may be initialized at a particular witness moment, but HNU does not
give a zero-penalty witness for its subsequent target path.

## 2. A common complete target cannot match both pure compact witnesses

Let K_0,K_1 be disjoint compact phase sets and let Psi be a bounded
complete separating feature map as in FMC F1--2. The moment images

    C_i={m(mu):mu is a probability supported in K_i}

are compact and disjoint. Compactness follows from weak compactness of
P(K_i) and continuity of m. If their images met, injectivity would give
one probability supported on both disjoint sets. Thus

    dist(C_0,C_1)=eta>0.                              (HFC3)

For any common target H and any such pair of probabilities,

    ||m(mu_0)-H||^2+||m(mu_1)-H||^2>=eta^2/2.        (HFC4)

The sum of their complete-feature penalties is at least
kappa eta^2/4. Therefore a common arbitrary complete physical target
cannot inherit both HNU zero-penalty witnesses as kappa increases.

This separation can be uniform along the bounded-height native family.
HNU's common atom compact and the native quantitative pair barrier give
a fixed positive Euclidean distance delta between its two pure-color
atom sets, after converting the fixed kinetic metric on that compact.
Consider all pairs (mu_0,mu_1) in P(K)^2 whose product measure is
supported on {|a-b|>=delta}. This is a compact set: product weak
convergence preserves its closed support condition. The continuous
function ||m(mu_0)-m(mu_1)|| is positive everywhere on it by injectivity,
so it has a positive minimum. This proves a uniform version of eta
without differentiating a changing native label.

These are static statements. Allowing distinct complete targets H_i
avoids HFC4; the dynamic compact-support obstruction below still applies
to EACH full current individually.

## 3. One exterior receiving feature forces the physical target to move

Let K be any fixed compact phase set. Choose a nonnegative compact smooth
physical test psi such that

    psi=0 on a neighborhood of K,

while psi is positive on a fixed far receiving velocity ball above
every source position in the spatial projection of K. Explicitly take
psi(x,v)=chi_x(x)chi_v(v), with chi_x=1 on that projection, and chi_v
supported in a ball separated by a positive distance from the velocity
projection of K and equal to one on a smaller ball.

For every a=(x,v) in K,

    v.grad_x psi(a)=0,
    Delta_w psi(a)=psi(a+(0,w))>=0.                   (HFC5)

The increment vanishes for every sufficiently small |w| and outside
a sufficiently large |w|, uniformly for a in K. It therefore has a
finite full stable integral, with no compensation or tail ambiguity.
The original residual lower bound gives

    integral psi(a+(0,w))[k(a,w)-lambda_0]nu(dw)
                            >=c_K>0,                 (HFC6)

uniformly on K, where lambda_0=lambda/2. One may take c_K as lambda/2
times the volume of the smaller receiving ball times the minimum of
|u-v|^(-d-sigma) over its compact source/receiver product.

Now suppose an actual finite-stage experiment includes this one physical
feature (with any fixed positive feature weight), and every optimizing
probability remains supported in K up to a live stop tau. Let Y be its
scalar physical target, written without that harmless feature weight.
The ACTUAL target equation is RTM R15/FMC F5:

    dY=integral (v.grad_x+L_k)psi dmu dt
             +integral <mu_-,Delta_w psi>[N-lambda_0 nu dt].

As long as mu is supported in K, HFC5 rewrites this EXACTLY as

    dY=integral dmu(a) integral psi(a+(0,w))
                                      [k(a,w)-lambda_0]nu(dw)dt
           +integral <mu_-,psi(a+(0,w))>N(dt,dw).     (HFC7)

Both terms are nonnegative; the first is at least c_K dt. The ordinary
Poisson integral is legitimate because all its nonzero marks lie in
the fixed annulus just described. Hence, if the initial target matches
a witness supported in K, so Y_0=0,

    Y_r>=c_K r,       0<r<tau,                         (HFC8)

whereas the optimizing moment <mu_r,psi> is identically zero.
If its feature weight is gamma>0, the quadratic mismatch alone costs

    V_r>=(kappa gamma^2 c_K^2/2) r^2.                 (HFC9)

A kappa-independent pointwise value bound cannot coexist with this
fixed contact compact over a nonvanishing interval. One additional
exterior receiving feature already detects the loss; a derivative
bound for a full infinite family is not the issue.

The same argument holds with a finite shared mark baseline. Then the
residual is k-lambda_0 1_(annulus), still at least lambda/2, and every
unshared original mark remains in the positive drift.

## 4. The complete-current version applies to any fixed separating family

The preceding finite-feature illustration may enlarge the feature family
by psi before the experiment. No such enlargement is needed for the
limiting contradiction: FMC F17 holds for EVERY compact smooth psi.

Suppose that an actual complete probability current satisfies F17 and
has mu_r supported in K for all r in [0,tau), where tau>0 almost surely
on a positive-probability live event. Choose psi as above. Since
<mu_r,psi>=0 on that interval, F17 and HFC5--6 give

    0=<mu_r,psi>
       >=c_K r+sum_(shared marks before r)
                                  <mu_-,psi(a+(0,w))>>0         (HFC10)

for every 0<r<tau, a contradiction. The current has simultaneous cadlag
versions for the countable tests needed here, so it may be evaluated
at rational times before tau. A center started strictly inside its live
open set has a strictly positive exit time by cadlag right continuity;
one does not condition its future law to obtain this argument.

True exit receivers are retained in F17. HFC10 uses times STRICTLY before
the exit, so it does not replace the actual exit jump by a bounded state.
Nor does it assume a density of the genuine contact image. The positive
full residual receiver intensity alone contradicts the proposed support.

Consequently HNU's uniform absolute atom compact on a center-interior
region cannot survive into FMC's complete full-residual current while
the center remains there for positive time. HNU's own center/contact
experiment is unaffected: it does not claim that complete physical
current for its contact image.

## 5. Even a compact bound on fixed height stops would be incompatible

For this finite-stage assertion, fix the feature family BEFORE the
experiment so that it contains, for every integer R, an exterior test
psi_R of Section 3 vanishing on the phase box of radius R and positive
on a far velocity receiver ball above every source position in that
box. Add these countably many compact smooth functions to a separating
family and choose summable positive weights, exactly as FMC permits.
After a proposed compact K_M is given, choose an ALREADY INCLUDED
psi_R with K_M in its zero region. No feature is added after the
purported compact bound, and no source constants are reset. Section 4's
complete-current contradiction needs no special choice of family.

For the one-feature finite-stage argument, suppose a proposed extension
claimed a kappa-independent contact compact K_M whenever its center is
in U and its nonnegative state bound V is at most M. Assume the actual
uniform source/maximal budget of RTM/FMC and a bounded initial witness.
Before the first center or height exit, HFC9 would force

    tau_kappa<=sqrt(2M)/(gamma c_(K_M)sqrt(kappa)).    (HFC11)

Choose M so large that the source maximal bound makes a height exit on
a fixed short interval have probability less than one quarter. Choose
that interval short enough that the fixed center exits U with
probability less than one quarter. These choices are independent of
kappa. They leave positive probability of survival to the fixed time,
contradicting HFC11 for sufficiently large kappa.

Thus the actual full-target experiment must lose such a pointwise
uniform all-atom compact bound, or else lose one of its asserted
source/current/entrance premises. The established RTM theorem openly
loses the compact bound and retains only weighted relative p-moment
tightness. Its R13 support radius depends on kappa.

## 6. The exact failed line in HNU's old witness proof

HNU H26 drops the endpoint label contribution because

    eta_label(ell-i)>=0

at every atom. Together with q_L>=0 and F_hat>=0, its bounded support
value and bounded phase normal then bound each atom individually.

With a physical target added, the effective obstacle also contains

    <eta_phys,Psi(a)-H>,       eta_phys=kappa(b-H).   (HFC12)

This term has no endpoint sign. In the exterior-feature situation of
Section 3, b_psi=0 and Y>0, so eta_psi=-kappa gamma Y<0. At a receiving
point where psi>0 the physical contribution is NEGATIVE. Dropping it
would reverse the very mechanism by which the exact target asks the
optimizer to put mass at genuine receivers.

The available estimate is only |eta_phys|<=sqrt(2kappa V), exactly the
bound used in RTM R13. It yields a growing contact radius and cannot
recover HNU H26--28 with constants independent of kappa. A small moment
mismatch b-H does not make its multiplier kappa(b-H) small.

## 7. What remains available

HNU remains a useful common-center, pure-label, uniformly compact contact
construction with its own paid receivers. FMC/HSP remain actual full
current/particle constructions with an expected and optional height
budget. Their asserted conclusions are individually compatible; the
extra all-atom compact conclusion cannot be transferred between them.

This theorem does not rule out a different use of HNU's original birth
and receiver work, or a weaker native height regularity that can survive
complete targets. In particular a common-row communication proof must
use information beyond treating those two distinct constructions as
one bounded-height compact particle law.

## Exact sources read

- HNU35, `../../2026-11-20-duality-contact/notes/envelope_harmonic_native_union_and_uniform_label_contacts.md`,
  `c14aa3b066bac8e77338f3b9a506d5b4d9cef99c`, especially H17--28
  and H35--39; its complete source was read.
- RTM35 v4, `../../2026-11-20-duality-contact/notes/root_full_tail_relative_moment_penalty.md`,
  `5969621aa0537aa79c0c861e09593b4d25d8e413`, read in full.
- FMC35 recovered v3,
  `../../2026-11-20-duality-contact/notes/original_complete_relative_moment_current_compactness_recovered_v3.md`,
  `462c1e56a125134f41cd319452cc6fa27f00c0fa`, especially F1--5
  and F17--20, read in full. Its complete-current
  theorem and actual-experiment hypotheses are retained as stated.

