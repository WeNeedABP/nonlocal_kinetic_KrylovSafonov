# Independent audit of paid receiver energy and projected overlap

Date: 2026-10-26. Auditor: `/root/alternative_analysis/flatness_independent`.
Result: **NO_GAP_FOUND in the stated auxiliary reduction**. The needed
positive occupation-overlap lower bound remains unproved.

Frozen candidate: `solution_colored_receiver_energy_overlap_20261026b.md`
(SRE), hash `652ba9c5c4856747a6d84ae367a355a26d606b49`.
The complete candidate was inspected, together with the complete BIR
`boundary_injected_receiver_comparison_20261026b.md`, local hash
`c85df0642ed058a45906b2a71765e3a69a15123d`, and LCO
`linear_common_observation_20261026.md`, local hash
`375e6979aaa8b9be9fed0a9b7248417015094317`.
These identify the inspected local files; they are not commit hashes.
Older imported sources may differ by a terminal newline from their
original remote blobs. The auditor did not author SRE or its BIR/LCO
inputs and did not edit the candidate.

## SRA1. Original testing, terminal records, and the energy calculation

At a fixed receiver cutoff, the original finite kernel has bounded rate.
Symmetric omission of |w|<=epsilon changes the classical original
generator by at most C M_2 epsilon^(2-sigma) on the admitted compact
receiving region. M_2 is an individual-solution bound on a neighborhood
of this region, allowing the omitted small increments. With backward
physical time and X'=-U, the original PDE therefore gives the stated
drift bound |b|<=e_epsilon. The jump bracket is exactly the truncated
original Gamma, including the last velocity exit jump.

The stopped receiver identity is used in the JOINT adapted filtration
of the original sources, predictable injections, and fresh receivers.
Spatial, velocity, collapse, and source-triggered stops are stopping
times there. A source-triggered stop does not add a fictitious velocity
jump or replace the actual terminal f value. At fixed epsilon, bounded
colors and bounded rates make the stopped martingale identities
integrable. Source stopping does not require conditioning on a future
source success event.

Stopped Ito gives

    E int_a^b Gamma_(K^epsilon)(f) dr
       = E(F_b^2-F_a^2) - 2 E int_a^b F_r b_r dr.

Using F_b^2<=F_b, |F_r|<=1, and the first-moment identity gives

    E int_a^b Gamma_(K^epsilon)(f) dr
       <= E[F_a(1-F_a)] + 3 e_epsilon E(b-a).

Thus the coefficient 3 and the initial low-color cost in SRE1.2 are
correct. Applying the same computation to 1-F gives the high-color
version with the SAME energy. No sign of the PDE source is required.

For occupation, extend F after its actual stop by its nonnegative
terminal value. Conditional on the launch information, its first moment
at any subsequent stopped time is bounded by F_a plus e_epsilon times
the expected elapsed alive time. Integrate this identity up to the
deterministic upper horizon, and use F^2<=F and nonnegativity of the
post-stop extension. This gives

    E int_a^b F_r^2 dr <= T E F_a + e_epsilon T E(b-a).

The same derivation is valid for a random predictable launch time by
conditioning on its launch information first. It never multiplies an
unstopped martingale identity by a future survival indicator.

Predictable Campbell integration or integration of the conditional
receiver transition kernels now gives the stated total injection costs.
The bounds c_0<=delta and m<=1/16 are exactly original-source bounds:
the injection intensity is a predictable sub-intensity of the full LCO
common receiving mark. The initial color is evaluated at that actual
boundary state. Adding fresh independent receivers does not modify the
source marginal law or amplify its deficit by a likelihood factor.
For a left-boundary high population, use its own strict incoming gate
and the original high 1-f compensator in the same manner.

## SRA2. Full Gamma and the essential source norm

At the SAME visited receiving state, the omitted energy satisfies

    Gamma_K(f)-Gamma_(K^epsilon)(f)
       <= C M_1^2 epsilon^(2-sigma),

by the individual local velocity gradient bound and
int_(|w|<=epsilon) |w|^2 |w|^(-d-sigma)dw. Integrating this bound over
the finite alive occupation gives an individual vanishing error. This
does not posit convergence of different rough receiver laws. In
particular, full Gamma here is a tested function of the cutoff receiver's
visited states, not an assertion that its actual jump measure includes
the deleted increments.

The essential source norm requires qualitative absolute continuity.
This follows from BIR's flight construction even without its later
detailed-balance hypothesis. At a fixed final time, the injection
time/velocity map has nonzero spatial Jacobian on the strict incoming
gate. The bounded time/velocity injection measure consequently produces
an absolutely continuous first-flight phase law. A surviving straight
flight cannot have two different incoming preimages without the earlier
one hitting the same boundary at the later injection time; killing
removes that multiplicity. Existence of a density also follows directly
from the one-dimensional area formula on the strict gate.

Each finite-rate gain step integrates an existing phase density against
the Borel velocity jump density; subsequent free flight preserves phase
absolute continuity. The convergent positive flight/jump expansion
therefore gives an absolutely continuous alive phase law. Killing and
additional source stops only restrict it. No cutoff-uniform density
bound, adjoint invariant density, or detailed-balance weight is used.
The finite jump kernel likewise supplies the needed density of retained
velocity overshoots. Thus null sets in the essential source bound do not
invalidate the occupation calculation. This is a qualitative density
argument, not the false full-class quantitative domination blocked in
the earlier exit-law route.

The boundary/source geometry cited from BIR and LCO is scalar. The
abstract stopped energy and velocity-average inequalities apply in any
dimension where their admitted injection and absolute-continuity
interface has been supplied; SRE does not by itself construct a new
all-dimensional analogue of the BIR/LCO source geometry.

## SRA3. Fixed velocity averages are controlled without receiver densities

For u in J_0 and v in J, the bounded-set diameter choice gives

    K(S,x,u,u+v-u) >= lambda D^(-d-sigma)

away from the irrelevant diagonal. Hence full Gamma controls the
unweighted J integral of |f(v)-f(u)|^2. The elementary inequality
f(v)^2<=2|f(v)-f(u)|^2+2f(u)^2 and boundedness of H give

    int H(v)f(v)^2dv <= C Gamma_K(f)(S,x,u)+2f(S,x,u)^2.

The calculation for 1-f is identical. It does not assume that the alive
receiver's velocity law dominates H or even has a bounded density. If
one retains only truncated Gamma, the omitted ball has H mass at most
C||H||infinity epsilon^d; alternatively the full-Gamma comparison above
gives the stated individual classical error. All constants have exactly
the compact-set, H, and ellipticity dependence declared in SRE.

## SRA4. Common-record measures and projection are legitimate

Both populations may be realized using fresh receiver randomness over
the SAME original source record. Define their occupation measures by
first integrating their alive time/position/velocity distributions and
then recording the source outcome omega. Fubini gives SRE3.1 from the
unconditional energy and color bounds. Retaining the complete source
record at this measure-definition stage is not an optional-stopping
claim under conditioning on that future record.

The functions A(S_r,x) and B(S_r,x) depend on the same deterministic
solution, the same physical time S_r, and the same spatial position;
they do not depend on omega. Therefore pushing BOTH measures through
(omega,r,x)->(r,x) leaves their two cost integrals unchanged. This is a
common deterministic projection, with no renormalization, success-event
conditioning, or reweighting of the original source law. Overlap may
increase under projection, which is precisely why the projected
comparison can be easier to use.

For either choice of common record space, let mu=nu_0 wedge nu_1.
Then mu<=nu_i and A+B>=1/2 pointwise because H is a probability density.
Consequently

    (1/2)||mu|| <= int(A+B)dmu
                  <= int A dnu_0 + int B dnu_1.

This proves the upper overlap bound with the factor 2 in SRE3.2.
Different receiver cutoffs cause no problem; retain the two individual
consistency errors separately. Receiver velocity concentration likewise
does not affect the proof, since it uses full Gamma at actual occupied
states rather than a velocity density upper bound.

## SRA5. Precisely what remains unresolved

If a structural positive lower bound on this overlap were proved
uniformly in the receiver cutoffs, the verified upper bound would give
a near-extremal exclusion after choosing those cutoffs for the fixed
classical solution. No limit of the receiver laws would be necessary.
That lower bound is absent. Individual transverse crossings, ballistic
closeness in a weak metric, and positive injected mass do not themselves
imply positive overlap of the two space-time occupation measures.

SRE therefore supplies paid receiver energy, paid fixed velocity color
averages, and an exact necessary small-overlap condition for near-extremal
solutions. It does not supply positive projected overlap, generic
exit-law domination, a new all-dimensional source construction, or the
target Holder estimate. Within this stated auxiliary scope, no gap was
found at the frozen candidate hash.
