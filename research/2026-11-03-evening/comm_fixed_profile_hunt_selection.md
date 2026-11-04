# An all-point Hunt selection for one fixed continuous sharp profile

Date: 2026-11-04. Author: `/root/communication2`.
Status: complete auxiliary candidate; independent reconstruction requested.
Abbreviation: FHS. The exact target remains `../../launch_message.txt`.

This strengthens EPM's actual-birth selection to one family from every
space-time phase point, for ONE FIXED continuous profile. It does not
give a Feller modulus, an overlap estimate, or a right-process limit as
the profile exponent tends to zero. In particular it does not supply
MAC/MAF's additional whole ordinary velocity-graph premise.

## FHS1. Precise hypotheses and conclusion

Fix `T<infinity`, `d>=1`, `0<sigma<2`, and `0<lambda<=Lambda`. Put
`nu(dw)=|w|^(-d-sigma)dw`. Choose `0<beta<min(1,sigma)`.
Let `U:[0,T] x R^(2d)->R` be continuous with

    |U(s,z)| <= C(1+|z|)^a,       0<a<beta/4.          (FHS1)

Assume that, from every birth `(s,z)` with `0<=s<T`, there is an
actual kinetic law until physical time T with initial phase z,
`X'=V`, zero symmetric velocity drift, no continuous velocity
martingale, an even predictable row in `[lambda,Lambda]nu`, and
`U(s+t,Z_t)` a true martingale. No prescribed Borel coefficient field
is fixed: the row is allowed to be selected within this full class.

There is one Borel family `P_(s,z)` of PHASE path laws with all these
properties, whose space-time phase process is a normal strong Markov
process with cadlag, quasi-left-continuous paths. Thus it is a Hunt
family, in particular a Borel right family, on the original space-time
phase state space. Physical time T is made absorbing as specified
below. For every initial probability with finite beta moment, its
mixture of this ONE family again has the same exact U martingale.

The sharp MRP profiles satisfy the all-birth existence assumption.
In MRP2--5 the arbitrary prescribed initial law is used in the
finite-interlacing construction, tightness, and exact-U limit. The
near-bit part of MRP1.3 is used only AFTER that construction to derive
its small energy and fidelity estimates. Taking a deterministic birth
phase and translating the ancient time strip therefore gives existence
at every `(s,z)`. The compact approximation and tail payment remain
valid on the shorter remaining strip. This uses MRP's already proved
realization, not a new smooth-generator assertion about U.

For the canonical two-anchor initial law with retained bit I, select
the phase future conditionally on its initial phase using this family.
The joint initial law is unchanged. The resulting actual law has the
OWN near-bit, energy, and clipping-source estimates of MRP/EPM. Its
later marginals and source histories need not equal those of an older
realization.

## FHS2. Absorption and a genuinely closed graph of birth fibers

Use elapsed time r on the canonical path space and physical time as
a state coordinate:

    E=[0,T] x R^(2d),
    Y_r=(S_r,Z_r),       S_r=min(s+r,T).                 (FHS2)

After elapsed time `T-s`, freeze Z at its actual terminal value. Thus
every `(T,z)` is absorbing. We do NOT send U(T,z) to a single cemetery
value; doing that would generally destroy its martingale property.

Retain relaxed controls as in MRP/EPM. The action space is

    K={k in L-infinity(m): lambda<=k<=Lambda,
                             k(w)=k(-w)},
    m(dw)=(1 wedge |w|^2)nu(dw),                         (FHS3)

with its compact metrizable weak-star topology. Controls are measures
`eta(dr,dk)` with time marginal dr, in the local weak topology.
Controls after absorption have no physical effect. Define C(s,z) as
the set of joint phase/control laws from `(s,z)` for which the smooth
controlled martingale identities hold before absorption and the
ADDITIONAL process `U(S_r,Z_r)` is a true martingale. The latter is a
path constraint, not an unproved inclusion of U in a smooth domain.

The class is nonempty and convex. Uniformly over compact birth sets,

    E sup_(r<=T)|Z_r|^beta <= C_T(1+|z|^beta).           (FHS4)

The stable large/small-mark split also gives Aldous estimates and
excludes deterministic jumps, uniformly up to the absorption time.
These are precisely MRP3/EPM2 estimates; stopping and freezing only
reduce the available jump intensity. The controls are locally compact.

In particular C(s,z) is compact. More is needed for an ALL-birth
selection: if `(s_n,z_n)->(s,z)` and `Q_n in C(s_n,z_n)`, a subsequence
converges and every limit belongs to C(s,z). Here is the time-birth
check. The clocks `min(s_n+r,T)` converge uniformly; the active-time
indicators `1_(r<T-s_n)` converge for Lebesgue-almost every r. The
controlled generator for a compact smooth phase test is bounded and
jointly continuous in phase and action, so its integrated martingale
identities pass to the limit by the same dt-control argument as EPM2.
The moving absorption endpoint creates no boundary contribution.
Uniform stable increment estimates exclude a limiting jump at the
deterministic elapsed time `T-s`; after that time the limit is frozen.
The spatial transport integral passes by cadlag convergence and
compact containment.

At every deterministic elapsed time, the continuous values
`U(min(s_n+r,T),Z_r^n)` converge in law with the past cylinder tests.
The growth FHS1 and FHS4 give uniform fourth moments, because `4a<beta`.
They therefore pass the exact martingale identities by uniform
integrability. This also covers `s=T`, when the available motion time
tends to zero. Hence the graph `{(s,z,Q):Q in C(s,z)}` is closed, and
the family is locally uniformly compact over birth states.

All subsequent fibers have nonempty compact values and Borel graphs.
The elementary measurable-selection input used below is the compact-
section Borel selection/measurable-maximum theorem: a Borel graph with
nonempty compact sections in Polish spaces has Borel selectors, and
maximizing a continuous functional preserves measurability and compact
values. The compact-section hypothesis is supplied here; a bare
analytic graph would not be enough for this assertion.

## FHS3. Stopping-time conditioning and pasting include the initial germ

Use the right-continuous completed canonical filtration of phase and
past control. The smooth controlled martingales are cadlag and bounded
on bounded time strips after subtracting a bounded drift. The U
martingale is cadlag, with the uniform integrability just proved.
Consequently each remains a martingale under the right-continuous
augmentation: for `r_n downarrow r`, apply reverse conditional
expectation and L1 right continuity. Completion changes no identity.
In particular conditioning on the time-zero germ is legitimate.

For a finite stopping time rho, conditional optional sampling on a
countable test/cylinder class shows that the future joint phase/control
law, with elapsed time restarted at zero, belongs to C(Y_rho) almost
surely. Its initial exact-profile value is the deterministic number
`U(Y_rho)`. Conversely attach any measurable kernel of C(Y_rho)
continuations to the ORIGINAL stopped prefix. The smooth martingale
identities and the U identity paste across rho by their conditional
versions. The jump causing rho belongs to the prefix; the new control
starts strictly afterward. Thus the pasted law belongs to the same
birth fiber.

These statements can be implemented on the underlying standard Borel
canonical spaces: completed-filtration random variables and stopping
rules have versions modulo the actual law, and their conditional
probability kernels can be chosen there. No simultaneous conditional
version over all null sets is needed. The assertions are for each
initial law and each stopping rule, as in the strong Markov property.

## FHS4. Discounted optimization gives one universal phase future

Choose a countable uniformly dense subset of `C_0(E)` (and the constant
one), and enumerate its product with the positive rationals as
`(f_n,q_n)`. The chosen functions determine finite Borel measures.
For a joint law Q let

    J_n(Q)=E_Q int_0^infinity exp(-q_n r) f_n(Y_r)dr.    (FHS5)

The discount is in ELAPSED time from the current birth. Physical time
is retained in Y and hence in f_n. This is the convention needed for
the inhomogeneous original U. FHS5 is bounded and continuous for weak
convergence of cadlag path laws: on a finite strip Skorokhod convergence
gives convergence at almost every time, and the discounted tail is
uniformly small.

Starting with C_0=C, recursively maximize J_n on each C_(n-1)(y),
and call the maximizer fiber C_n(y). Measurable maximum gives compact
nonempty Borel fibers, and

    C_infinity(y)=intersection_n C_n(y)                 (FHS6)

has the same properties and a Borel joint-law selector.

Conditioning and pasting persist at every stage, for EVERY stopping
time, not only deterministic cuts. The induction is explicit. Suppose
Q is an n-th-stage maximizer and a conditional continuation at rho is
not an n-th-stage maximizer on an event of positive probability.
Replace it there by a measurable n-th-stage maximizer. By the previous
stage's stability this preserves all earlier objectives. The n-th
objective strictly increases, because its future contribution is

    E[ exp(-q_n rho) J_n(conditional continuation) ].    (FHS7)

The stopped part of J_n is unchanged. This contradicts maximality.
Conversely pasting n-th-stage maximizing continuations preserves all
the first n objectives. This proves the induction, including rho=0
in the augmented filtration. After a countable intersection, every
conditional future of a C_infinity law lies in C_infinity(Y_rho).

Any two laws in C_infinity(y) have identical J_n values. Uniqueness
of Laplace transforms, using all positive rational discounts, implies
identical one-time phase expectations for every test in the chosen
countable core. Those expectations are right continuous in elapsed
time; equality almost everywhere therefore gives equality at EVERY
elapsed time. Density of the core gives identical one-time phase laws.
Write their common transition as `P_r(y,.)`.

Conditional future membership in C_infinity now implies that these
one-time transitions depend only on Y_rho, including at stopping times.
Iterated conditioning at successive deterministic times identifies all
finite-dimensional phase distributions. Cadlag paths are determined
by their rational-time cylinders. Hence ALL laws in C_infinity(y)
have one and the same entire PHASE path law, denoted P_y, even if their
relaxed-control laws differ. Projection of a Borel joint-law selector
makes `y -> P_y` Borel. The same conditional argument gives

    E_Q[F(Y_(rho+ .)) | F_rho] = E_(P_(Y_rho)) F       (FHS8)

for every bounded Borel phase-path F. Thus P_y is an all-point normal
strong Markov family. This is not a claim that the whole control path
has a unique conditional law.

For any initial probability, use the selected joint-law kernel and
mix it over that initial probability. Pointwise optimality in each
fiber implies optimality of this mixture for the integrated successive
objectives, so the same stopping/pasting proof applies. In particular
a retained initial bit, and any further filtration enlargement that
preserves the original martingale identities, do not alter FHS8.
No conditional independence of an extra mark from the future is
asserted merely because it was called a source; its enlargement must
preserve those identities.

## FHS5. The stable compensator supplies quasi-left continuity

For each initial state, the selected law has the actual predictable
velocity jump compensator

    1_(S_r<T) k_r(w)nu(dw)dr.                           (FHS9)

Let rho be a finite predictable stopping time in its augmented
filtration. For each epsilon>0, compensation at the predictable graph
of rho gives

    E sum_r 1_(r=rho) 1_(|Delta V_r|>epsilon) = 0.      (FHS10)

Indeed the compensator integrates a singleton in dr. Localization
handles an unbounded rho, and a countable sequence of epsilon's gives
`Delta V_rho=0` almost surely. X and S are continuous. Therefore if
`rho_n<rho`, `rho_n upward rho`, the cadlag left limit is Y_rho itself.
The same statement for general increasing stopping sequences follows
by separating the event of eventual equality from the announced part.
This is quasi-left continuity, on every finite physical strip.

Together with normality, the Borel transition family, cadlag paths,
and the strong Markov property in the usual filtration, this gives a
Hunt process on the locally compact Polish space E. In particular it
has the Borel-right status needed by a correctly matched additive-
functional argument. It is unnecessary to infer that status from an
unproved Feller property or from a weak limit of arbitrary Markov laws.

For clarity, the terminology is checked against Albeverio--Ma,
*Necessary and sufficient conditions for the existence of m-perfect
processes associated with Dirichlet forms* (1991), Definition 1.1 and
its remarks on p.375: a normal right-continuous strong Markov process
with Borel semigroup on a Radon state space is in the right-process
class, and Hunt processes are a subclass. No Dirichlet-form theorem
from that paper is being applied to the present nonsymmetric row.

## FHS6. Sharp fidelity survives, but no quantitative graph bridge follows

Let pi_0(dz,di) be the MRP two-anchor initial law. Use the SAME selected
phase/control kernel at a given z for both values of i, and retain i
in the initial filtration. Then U is a true martingale under this new
joint law. Its own stable moment bound and the pointwise STE range
estimate give its own overshoot expectations O(alpha) and O(alpha^2).
The exact signed martingale identity, followed by clipping and Tanaka,
therefore gives the near-bit, energy, and BV-source estimates exactly
as in MRP5--6/EPM8. New honest annular source histories may then be
built on this law. Copied-birth realizations are also possible when
their NEW initial label error and moments have actually been paid.

This theorem closes an all-birth/right-family realization question at
fixed continuous U. It does not control the rate at which its transition
kernel varies with the initial phase, and does not prove that any
particular lexicographic choice mixes opposite labels.

MAC/MAF additionally require the scalar bounded-jump whole ordinary
velocity graph, its regular pressure anchor, and its moment/source
hypotheses. A fixed-alpha MRP law has a near-binary continuous field;
that is not the assertion `V=u(t,X)` almost everywhere. Thus FHS alone
does not activate those theorems at the prelimit. Sending alpha to zero
does not preserve the selected Markov property by ordinary weak
compactness, and the limiting Borel graph constraint is not weakly
closed merely because all prelimit U's were continuous. MSO's distinct
warnings about this passage remain in force.

The next useful obligation is quantitative: either a prelimit pressure
trace with a paid error tending to zero under the full sharp package,
or a stable all-birth selection/occupation theorem for the actual
limiting graph. Neither is supplied here. The actual spatial overlap
and CTE's earlier buffered signed entropy excess also remain open.

## Exact inputs and source scope

* MRP, `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
  frozen `24bf43568433987c8b6f000bae1ca60d227d8b25`, read in full.
* EPM, `../2026-11-02-evening/physical_exact_profile_extreme_selection.md`,
  frozen `2fd20078ff6731c29ad0317dff66f41bcafe94cc`, read in full.
* MAC `b815a99722591aa082cc5daff0a51276dc37580a`, MAF
  `b8e3385b0ca602483780fbd86bb7b566e862fe02`, and MSO
  `e665f42ae4fcf0f5ce1f52986c2b4900ed67d28c`, read in full.
* The discounted selection is the classical Krylov construction. The
  relevant compactness/conditioning mechanism was checked in Costantini--
  Kurtz, https://arxiv.org/pdf/1901.10770, Lemma 2.8 and Section 4, and
  the measurable-maximum and stopping-time selection statements in
  Cardona--Kapitanski, https://arxiv.org/pdf/1707.04778, Theorems 2 and 15.
  Those papers are not invoked with unchecked hypotheses: the needed
  controlled cadlag version, continuous-U constraint and varying births
  are reconstructed above. In particular the latter paper's continuous
  path-space presentation is not silently applied to jump paths.
* Right-process terminology source:
  https://www.numdam.org/item/SPS_1991__25__374_0.pdf, p.375.

The selection method itself is established mathematics. The repository
contribution here is the checked all-birth continuous-profile application,
its initial-germ and absorption conventions, and the precise separation
from the still-unpaid whole-graph/overlap limit.
