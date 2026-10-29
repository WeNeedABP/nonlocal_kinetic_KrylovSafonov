# Finite actual kinetic laws from scalar stable adjoint subsolutions

Date: 2026-10-29. Author: `/root`.
Status: written auxiliary realization lemmas; independent audit requested.
These are not a regularity theorem or an immutable-label construction.

The purpose is to turn a finite positive adjoint subsolution into an
actual probability law retaining its density from below. Two versions
are proved. A bounded potential preserves the exact Borel coefficient.
A finite positive source permits an unbounded potential from above,
but its compactness construction preserves only the scalar ellipticity
class. Neither version assumes uniqueness for a rough martingale problem.

## NSR1. Conventions and external superposition input

Fix d>=1, 0<sigma<2, and 0<lambda<=Lambda. Let

    I_sigma f(v)=(1/2) integral
       [f(v+w)+f(v-w)-2f(v)] |w|^(-d-sigma)dw,
    L_a f(x,v)=v.grad_x f+a(x,v) I_sigma f(x,v),
    lambda<=a<=Lambda.

A fixed positive normalization such as 2-sigma may instead be included
in I_sigma; every argument is unchanged with the corresponding physical
kernel bounds. The adjoint is

    L_a* q=I_sigma(aq)-v.grad_x q.

The only external superposition input is M. Rockner, L. Xie and X. Zhang,
*Superposition principle for non-local Fokker--Planck--Kolmogorov
operators*, Theorem 1.5 of the
[author-hosted preprint](https://bibos.math.uni-bielefeld.de/preprints/19-10-562.pdf),
printed page 6, together with Definition 1.1 and condition (1.18).
The theorem, the growth condition, and Remark 1.6 were read on 29 October
2026. It represents every narrowly continuous probability solution by a
cadlag martingale law when the diffusion/small-jump quadratic rate has
quadratic growth, drift has linear growth, and the specified normalized
large-jump logarithmic rate is bounded. It allows degenerate jump measures
and Borel coefficients. Our vertical stable measure satisfies these
conditions in the full phase space: the small-jump second moment is
finite, the large-jump logarithmic moment is finite, and (v,0) is linear.

The relaxed-control compactness argument used below is reconstructed
explicitly in NSR5. It is also the same saved interface as MRP3--4 in
`../../sharp_profile_relaxed_martingale_realization_20261027a.md`, Git blob
`24bf43568433987c8b6f000bae1ca60d227d8b25`.

## NSR2. Bounded potential: retain the exact Borel coefficient

Suppose q>=0 is a probability density, B is Borel and bounded, and

    L_a* q=Bq in distributions,       integral Bq=0.       (NSR2.1)

Then for every finite T there is a conservative actual kinetic martingale
law P with initial q, coefficient a, and one-time measures satisfying

    e^(-Ct) q dz <= P_t(dz) <= e^(Ct) q dz,   0<=t<=T,  (NSR2.2)

where C=||B||_infinity. When C=0 the same assertion follows directly
from ordinary superposition. For C>0, put

    r(z)=C+B(z) in [0,2C],       m_t=e^(-Ct)q dz.

Then partial_t m_t=L_a* m_t-r m_t and
partial_t m_t(1)=-integral r dm_t. We now prove the required weighted
superposition statement for this particular nonlocal class, rather than
importing a local-diffusion theorem with an unpaid jump extension.

Add one flag coordinate y. In R^(2d+1), the active states are (z,1)
and the inactive state is e=(0,0). At an active state, run L_a in z
with no flag motion, and add a jump to e at rate r(z). Set all
characteristics to zero away from the active plane. Choose the canonical
jump truncation radius smaller than one, so the flag-changing jump is
uncompensated and adds no hidden first-order drift.

The probability curve

    bar_m_t=m_t(dz) delta_1(dy)+(1-e^(-Ct))delta_e

solves this conservative extended forward equation. For a compact smooth
test, its active equation is the displayed killed equation, while the
incoming mass at e is integral r dm_t=C e^(-Ct). This proves the
identity directly, including the mass balance.

The extended generator satisfies the cited growth condition. The physical
stable part has the bounds in NSR1. The killing jump has size sqrt(1+|z|^2),
its rate is at most 2C, and its normalized large-jump logarithm is at
most log 2. Its small-jump quadratic contribution is zero under the
chosen truncation. The active drift is linear. All coefficients are
Borel. The curve is narrowly continuous. Thus ordinary nonlocal
superposition supplies an extended martingale law with these marginals.

Let H_t be its active indicator and tau its first inactive time. Generator
tests of the flag show that it jumps only from one to zero, at compensator
rate r(Z_t)H_t dt, and then remains zero. The support assertion also
follows from the closed support of every one-time marginal and cadlag
paths. Therefore

    D_t=H_t exp(integral_0^(t wedge tau) r(Z_s)ds)

is a nonnegative local martingale: the finite-variation term from the
exponential cancels the compensator of H. It is bounded by exp(2CT),
so it is a true martingale with mean one. Define P on the finite horizon
by density D_T relative to the extended law. Under P, tau>T almost
surely. The jump change of measure removes only the flag-changing jump;
it leaves every physical jump unchanged. Equivalently, apply the product
rule to H exp(integral r) phi(Z) for a compact smooth physical test:
the killing terms cancel and its remaining drift is D_t L_a phi(Z_t).
This proves directly that P solves the original physical martingale
problem with no killing and no added velocity drift.

At time t,

    P_t(E)=E[H_t exp(integral_0^t r(Z_s)ds)1_{Z_t in E}].

The multiplier on active paths lies between one and exp(2Ct), whereas
E[H_t 1_{Z_t in E}]=m_t(E). The two inequalities in NSR2.2 follow.
This proof needs bounded r; merely integrable unbounded killing must not
be substituted into the bounded-martingale step.

## NSR3. Finite positive source: statement with relaxed coefficient

Suppose instead that q is a probability density with a finite beta moment
for some 0<beta<min(1,sigma), and that for a constant C>=0,

    R:=Cq+L_a* q is a finite nonnegative measure,
    R(R^(2d))=C.                                      (NSR3.1)

There is then a conservative kinetic law with initial q, a predictable
SCALAR jump multiplier a_t in [lambda,Lambda], no continuous velocity
martingale, and zero symmetric-truncation velocity drift, such that

    P_t >= e^(-Ct) q dz,              0<=t<=T.         (NSR3.2)

Its one-time marginals can also be represented by a law with a Borel
time-and-state scalar coefficient in the same interval. This theorem
does NOT claim that either resulting coefficient equals the original a.

The finite-source hypothesis includes its total mass. In applications,
if L_a*q is locally integrable and L_a*q>=-Cq, it suffices to prove
integral L_a*q=0 by cutoffs. For example, a finite first velocity moment
and the stable bound give

    |integral q L_a chi_R|<=C_1 R^(-1) integral |v|q
                              +C_2 R^(-sigma) ->0

for Euclidean smooth cutoffs chi_R increasing to one. The negative part
is bounded by Cq; monotone convergence then proves that the positive
part is finite and has the same total mass. No upper bound on
(L_a*q)/q is required.

## NSR4. Free-transport mollification and a probability forward curve

Let g_epsilon be a positive smooth Gaussian approximate identity in
phase space, and set

    g_(epsilon,t)(x,v)=g_epsilon(x-t v,v).

This is a probability density and solves
partial_t g+v.grad_x g=0. For fixed finite T it is an approximate
identity uniformly in 0<=t<=T as epsilon decreases to zero. Define

    q_(epsilon,t)=q*g_(epsilon,t),
    a_(epsilon,t)=((a q)*g_(epsilon,t))/q_(epsilon,t),
    m_(epsilon,t)=e^(-Ct)q_(epsilon,t),
    R_(epsilon,t)=e^(-Ct)(R*g_(epsilon,t)).

The denominator is positive. The coefficient is smooth in (t,x,v),
locally Lipschitz, and remains in [lambda,Lambda]. Convolving the
subsolution equation and using the free-transport identity gives EXACTLY

    (partial_t+v.grad_x)m_(epsilon,t)
       =I_sigma(a_(epsilon,t)m_(epsilon,t))-R_(epsilon,t). (NSR4.1)

The velocity in the transport commutator is the mollifier's velocity;
its term is canceled by partial_t g. No artificial spatial drift or
diffusion is introduced. This cancellation is the reason for using the
time-dependent sheared mollifier.

For these smooth coefficients, let Pi^epsilon_(s,t)(z,.) be the
conservative transition law of the associated stable SDE. Existence
can be constructed by Picard iteration for the compensated small-jump
integral with locally Lipschitz amplitude a_epsilon^(1/sigma),
interlacing the finite-rate large jumps and localizing in phase space.
The bounded amplitude and the linear transport prevent explosion:
the usual small-jump L2 maximal bound and large-jump beta-moment bound
give the estimate in NSR5. Pathwise uniqueness after localization gives
a Borel transition family. Symmetry makes the change between the
scaled and fixed compensation radii have zero drift.

Define positive measures

    nu_(epsilon,t)=m_(epsilon,t)
       +integral_0^t Pi^epsilon_(s,t)* R_(epsilon,s) ds.  (NSR4.2)

The notation Pi* means forward propagation of the source measure.
Its mass is e^(-Ct)+integral_0^t C e^(-Cs)ds=1.
The curve is narrowly continuous. Testing the source propagation
against compact smooth functions and using the martingale equation
shows that its source term cancels the negative source in NSR4.1.
Hence nu_epsilon solves the conservative forward equation for L_aepsilon
and has initial q*g_epsilon. All interchanges are justified by finite
source mass and bounded compact-test generators. In particular
nu_(epsilon,t)>=m_(epsilon,t).

Apply the ordinary nonlocal superposition theorem from NSR1 to this
probability curve. It gives an actual law P_epsilon with precisely
these marginals and the smooth scalar coefficient. This avoids an
unproved comparison or uniqueness assertion for the original rough
coefficient, and does not require a bound on the source-to-density ratio.

## NSR5. Actual-law compactness preserves the lower density

Uniform stable bounds and the initial beta moment give

    E sup_(t<=T)|Z_t^epsilon|^beta
                          <=C_T(1+integral |z|^beta q(z)dz).

For a direct estimate split velocity jumps at one. Their compensated
small-jump martingale has uniformly bounded quadratic-variation rate;
large jumps have bounded rate and finite beta moment. Use beta<=1,
then X_t=X_0+integral V_s ds. Splitting at an arbitrary radius also gives

    P(|V_(tau+delta)^epsilon-V_tau^epsilon|>r)
                                     <=C delta r^(-sigma)

for bounded stopping times, with the usual harmless enlargement for
large r. Thus there is compact containment and Aldous tightness.
Spatial coordinates are their continuous transport integrals. These
bounds exclude deterministic jump times in any limit.

Retain the scalar relaxed control

    eta_epsilon(dt,dc)=dt delta_(a_epsilon(t,Z_(t-)^epsilon))(dc)

on the compact control interval [lambda,Lambda]. Its measure space
with fixed time marginal dt is compact. Pass to a joint weak limit of
(Z^epsilon,eta_epsilon). For each compact smooth test phi,

    A^c phi(z)=v.grad_x phi(z)+c I_sigma phi(z)

is bounded and jointly continuous in (z,c). Under a Skorokhod
representation, phase paths converge at almost every time; on their
compact ranges the generator is uniformly continuous in c. Weak
control-measure convergence then passes the integrated generator,
since all control measures have Lebesgue time marginal and a cadlag
path has only countably many jumps. Bounded continuous past tests,
including the past control measure, pass the martingale identities.
A countable smooth core and monotone class give the limit problem.

Disintegrate eta=dt Q_t(dc), obtain a predictable version by left time
averages, and set a_t=integral c Q_t(dc). It lies in [lambda,Lambda].
The controlled generator is affine in c, so this barycenter is the
actual scalar jump multiplier. Local coordinate and jump tests identify
the kinetic transport, zero symmetric-truncation velocity drift and
stable compensator. There is no emergent Brownian component: the
small-jump second-moment rate below r is at most C r^(2-sigma), which
vanishes as r decreases to zero.

At each deterministic t, weak convergence of the marginals is valid
because the limit has no fixed-time jumps. The lower measures
m_(epsilon,t) converge narrowly to e^(-Ct)q dz. Testing against every
nonnegative bounded continuous function proves NSR3.2, for all t.
This is an actual-law conclusion, not only a distributional construction.

Finally condition the scalar flux a_t dt P(domega) on (t,Z_t), obtaining
a Borel scalar coefficient abar(t,z) in [lambda,Lambda]. The unchanged
probability marginals solve its forward equation. The growth condition
in NSR1 is still uniform; a final application of ordinary superposition
provides the claimed time-and-state realization. No colored or tagged
law is involved in this averaging assertion.

## NSR6. Research use and limitations

A stationary homogeneous adjoint density has infinite mass and cannot
by itself refute an estimate on actual finite laws. NSR2 and NSR3 state
two fully specified bridges after finite tempering. In NSR3, the missing
premises are exactly positivity and finite mass of the adjoint source,
plus one initial sub-sigma moment. The method permits fast polynomial
tempering and therefore does not require a bounded positive part of
the potential.

If q has a spatial marginal whose square is nonintegrable on a patch,
the domination in NSR3.2 excludes an L2 occupation density there. The
law may have an additional singular part; that only strengthens this
failure of L2. Positive mixtures of bounded spatial translates retain
the same ellipticity bounds and can place such singularities densely.

None of these conclusions constructs an immutable spatial binary tag,
a near-binary sharp profile, or a bounded classical solution violating
the target. A failure of a universal occupation/pressure shortcut must
not be reported as failure of the requested Holder estimate.
