# Independent audit: Gaussian marked-path compactness and retained control

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.
Verdict: **NO_GAP_FOUND**, scoped to GPC27 v1 Sections 2--5 and their
stated actual-prelimit input. This is not formal verification.

Reviewed complete source:
`../notes/joint_current_gaussian_actual_marked_path_compactness.md`,
Git blob **301bfae1437c5d54038be06fd6d1299c1e8f1605**.

The root is separately checking the physical-time graph and common-row
interface in Section 6. This audit does not turn the limiting predictable
row into a state-only martingale problem, and does not prove no-segregation.

## 1. Exact inputs and receiving-channel persistence

The laws start at their actual source record (S,X_0,I), with the SAME
independent eta velocity. A tight family of those records is enough for
the path compactness below. S is retained in elapsed-time coordinates;
physical time is still S+r. The immutable color is not resampled.

The new Gaussian GSN27 source and the actual-law GLG reciprocal are
inherited results. The full GSN source formula and its channel choice
were reread. In particular GSN3 reserves the product half below the
ORIGINAL lower multiplier lambda. Therefore the specified natural
channel a_* eta is dominated for every sender by every q>=lambda,
not merely by the particular prelimit q_n at sampled states. It
survives the row-control limit without an additional pointwise
convergence argument.

The input q_n is predictable and increment-even. The natural ratio
g(v+w)/g(v) is not even. No statement reviewed here identifies those
two notions or deletes the induced canonical drift.

## 2. Endpoint moments pay the full characteristics

GAC1 gives bounds of the form

    |m_q(v)|+tr Gamma_q(v)
                    <=C exp(a|v|^2)<v>^M

for a fixed finite M, uniformly in every permitted original row.
For any p in (1,2), choose pa<b<2a. GEL's deterministic endpoint
bound at b absorbs the polynomial factor and proves GPC3.
The exponent margin is fixed; no uniform assertion as p increases
to 2 is used. The full large first and second receiving moments
are therefore integrable in spacetime, so compensating all velocity
jumps gives the square-integrable martingale in GPC4 with bracket
integral Gamma. Its drift is L_Q V, not the small canonical drift
alone.

For small marks the exact Gaussian ratio is at most
`exp(2a delta |v|)`. The positive bracket over |w|<=delta is thus
bounded in expectation by C delta^(2-sigma). This uses no cancellation
of a signed second moment and rules out concentration of small-jump
quadratic mass in the proposed limit.

For the full large tail split the sender at |v|=R/2. On the inside,
|v+w|>=|w|/2 whenever |w|>R, and the receiving Gaussian pays
`exp(-a|w|^2/4)`; the sender reciprocal is paid by the critical
endpoint moment. On the outside, the full bracket and the crude
large rate are bounded by C exp(a|v|^2) times a polynomial. A fixed
endpoint moment at b>a pays that sender tail exponentially in R^2.
This reconstructs GPC6 for BOTH rate and quadratic receiving weight.
There is no endpoint or exit clipping.

The bounded-test generator has an Lp spacetime bound by Gaussian
conjugation and the same strict exponent margin. This is stronger
than the mere integrability needed for tightness and is sufficient
for uniform integrability in the later martingale argument.

## 3. Random intervals and joint path topology

The random-interval estimate is an actual spacetime Holder argument.
For example

    E int 1_(tau<=r<=tau+h)|m_n(r)|dr
       <=(E int_0^H |m_n|^p dr)^(1/p)
           (E int_0^H 1_(tau<=r<=tau+h)dr)^(1-1/p)
       <=C_H h^(1-1/p).

The same proof applies to tr Gamma. The martingale isometry at the
two bounded stopping times then proves the squared-increment
estimate. Thus a deterministic-age moment was not substituted into
an adaptive interval without justification.

The flag has constant physical rate a_*, so its jump probability in
that interval is at most a_*h. Combining this with the velocity
increment gives the criterion for the JOINT vector (V,U). This
avoids the separate-coordinate J1 synchronization issue. The maximal
Gaussian bound gives compact containment for V, and tight X_0 plus
the kinetic integral gives compact containment and a uniform modulus
for X. No spatial moment is needed for that conclusion.

The primary Aldous draft was opened, and its indexed source text at
condition (4.2) and Theorem (4.4) was checked. Its sufficient condition
is stopping-time increment convergence together with tight fixed-time
marginals; its proof explicitly extends the latter formulation to
Polish state spaces. The conditions here meet that criterion.

Primary source:
<https://www.stat.berkeley.edu/~aldous/Papers/weak-gtp.pdf>.
The same author draft is indexed at
<https://escholarship.org/content/qt62h9w4p0/qt62h9w4p0_noSplash_115f7702612dc43d77a4ca788368334c.pdf>.

On a fixed deterministic interval the endpoint bounds give expected
drift variation O(length) and expected full martingale bracket
O(length). Doob's inequality supplies the corresponding maximal
probability bound. Together with the flag compensator this excludes
a fixed deterministic jump in every path limit. Fixed elapsed-time
evaluation functionals used later are consequently legitimate.

## 4. The random control is compact and has a predictable density

The reference mark measure

    pi(dw)=(1 wedge |w|^2)|w|^(-D-sigma)dw

is finite because 0<sigma<2. Domination by Lambda dr pi makes the
deterministic class of possible C_n tight. Domination above and below
and reflection invariance are closed under weak convergence of finite
measures. The limiting C therefore has the same two bounds and is
even. It gives no mass to a deterministic time or mark sphere.

Only the past restriction of C is revealed in the augmented canonical
filtration. Each cumulative integral against a bounded determining
mark test is continuous and adapted. Its backward-time difference
quotients are predictable, and their a.e. limits yield its derivative.
Equivalently, C is a predictable random measure and its Radon--Nikodym
density against the deterministic dr pi can be chosen predictably.
Bounds and evenness hold outside a product null set and can be imposed
on the chosen version. The resulting q is the density of C itself.

This construction does not take a pointwise limit of q_n evaluated
at varying states. It also does not replace the retained past by
the current phase state. Both distinctions are necessary and are
present in the source.

## 5. Annulus passage, full tails, and martingale tests

On a fixed mark annulus, the paired kernel D_w^g Phi is continuous
in phase and mark variables. Under a Skorokhod representation,
joint J1 convergence gives a common finite pathwise velocity bound
and convergence at a.e. elapsed time. Replacing the prelimit path
inside the integrand therefore creates an error tending to zero
against dr pi; domination of C_n by Lambda dr pi pays that error.

For the remaining integral, the limiting path has only countably
many time discontinuities. C gives those times, the fixed time
faces, and the annulus boundaries zero mass. Weak control convergence
therefore passes the fixed annular integral. This is a valid
almost-everywhere continuity argument against C; it never evaluates
a limiting merely Borel state coefficient through weak convergence.

The full small remainder is bounded by

    C_Phi |w|^2(1+|v|^2)exp(C|v|),  |w|<=1,

so its expected absolute integral is O(delta^(2-sigma)). The large
remainder is paid by the full large rate in GPC6. The limiting
velocity law inherits the required endpoint moments by Fatou at
deterministic ages, and the same q bounds give these tail estimates
for its proposed generator as well. Thus exhaustion of the annulus
identifies the COMPLETE limiting generator. The fixed annular
integrals are uniformly integrable by the stated exponential margin.

Prelimit martingale identities remain true after adding the past
control coordinates, since those controls were predictable in the
actual original filtration. Bounded continuous past cylinders of
source records, path evaluations and cumulative control integrals
then pass to the limit. A countable determining class and monotone
class extend the identity to the full raw canonical past. Cadlag
martingales with the displayed uniform integrability extend to its
usual right-continuous completion. This does not reveal future
control coordinates.

The kinetic integral passes under joint uniform X and J1 V convergence
using a.e. convergence and the common pathwise bound. Initial product
factorization passes directly, retaining the original eta draw and
the source records without future selection.

## 6. Flagged characteristics and exact scope

The paired physical part of GPC10 is the full original-even natural
generator. Its finite correction changes only the flag at a mark
already in the eta channel. Since a flag jump has size two, it is
outside the truncation radius one. The residual drift is therefore
the displayed

    b_small-a_*int_(|v'-v|<=1)(v'-v)eta(dv'),

with the minus sign required to restore the removed compensation.
The limiting nonnegative flagged kernel is well-defined because the
same structural channel remains dominated, as checked in Section 1
of this audit. Local coordinate and bounded exponential tests then
identify its characteristics, including zero continuous velocity
covariance and exactly a_* eta at flag flips. The small-bracket
estimate separately excludes a hidden Brownian concentration.

The deterministic total reset rate gives the Poisson count law;
the marked compensator, rather than independence of future phase
paths, gives the receiver identity. No common Markov continuation
is produced. The actual q may depend on the retained history.

Dependencies read for this review include GSN27 v1
`52f55be84a1069fdd195627714488a30d665ca57`, GLG27 v1
`6b1c9bd46e05b4bc651b473158e90b86c73b57b8`, GAC27 v1
`c5ed7b56f27c1e7e12edbe338dce85758e9c38df`, GEL27 v2
`486f6907661add1641c6785cfb8a856c9f8c3af7`, and NRS27 v1
`583ed9a90d7b500a2c45f8335e213ff59512fdad`. GEL's endpoint proof
was independently audited at v1 in
`audit_pressure_gaussian_endpoint_and_linear_affine_clock.md`,
`23e08358576cd85d6b41f0e94d5b1f9d81bfb449`; v2's schedule addition
does not change that endpoint input.

The checked conclusion is actual marked-path compactness for the
declared Gaussian cohorts, with their predictable control retained.
The separate graph-identification and common-forward-row application
is not treated as automatic, and no unrestricted target conclusion
follows from this compactness statement.
