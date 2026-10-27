# The exact Hölder estimate for kernels with a bounded Hilbert factorization

Date: 2026-10-27. Author: `/root/actual_evolution`.
Status: complete partial-theorem candidate; independent review requested.
This is the geometric/classical closure of HFA. It adds an explicit coefficient
factor bound and does not resolve the unrestricted target. The scalar and
summably separated cases already had a Hölder theorem in RF; they are not
claimed as newly discovered cases here.

## HHC1. Statement and the additional parameter

Use the exact domain, bounded classical solutions, essential source norm,
increment evenness, and two stable bounds in `launch_message.txt`. Put
`sigma=2s`. In addition, assume that for a real separable Hilbert space H,

    K(t,x,v,v+w)=k(t,x,v,w)|w|^(-d-sigma),
    k(t,x,v,w)=<b(t,x,v),c(t,w)>_H        almost everywhere,
    ||b(t,x,v)||_H<=B,   ||c(t,w)||_H<=C,   c(t,-w)=c(t,w),
    R_H=BC<infinity.                                      (HHC1.1)

The maps are strongly measurable. The original total kernel has the exact
pointwise bounds and increment symmetry required by the target. The displayed
factorization may hold only jointly almost everywhere; this is sufficient.
No regularity in `(t,x,v)` is imposed on b, and c may depend arbitrarily on
physical time. No restriction on Hilbert dimension
is made. The stated classical interface is local C1 in t,x and C2 in v, with
continuous derivatives on compact equation regions, and bounded measurable
exterior velocity values, as in the repository's existing target convention.

Then there are `alpha in (0,1)` and a finite constant `C_*`, depending only on

    d, s, lambda, Lambda, R_H,

such that

    ||f||_(C^alpha((1/2,1) x B_(1/2) x B_(1/2)))
       <= C_* (||f||_(L^infinity(D))+||h||_(L^infinity(Q))). (HHC1.2)

There is no extra martingale-problem-existence assumption in this conclusion.
Every actual law used below is explicitly constructed with a finite adaptive
remainder, with estimates uniform in its small-jump cutoff.

### Complete supporting arguments read

- HFA: `hilbert_factorization_adjoint_entropy_20261027a.md`, frozen
  `c925537ab77f4b2a0c4c42ca44f89dcf37324e93`, and its full FRA argument,
  `finite_rank_nonlocal_adjoint_entropy_20261027a.md`, frozen
  `2f510031b18ab0f23d485fe1b806a6c45185c454`.
- THF: `time_dependent_hilbert_factor_entropy_20261027a.md`, including its
  explicit time-dependent admissible reference vector. It extends HFA to c(t,w).
- Their separate reconstruction:
  `factorized_adjoint_entropy_independent_audit_20261027a.md`.
- RF: `radial_factorization.md`, remote frozen
  `2976bbe198b02b44ac166bae5c9d8d3e36d5a2d3`, especially RF3--RF5.
- CB: `conditional_holder_bridge.md`, the full CB2--CB7 proof. Its
  full-phase null-set repair is used as in RF4, not through a new extremal
  kernel selection, which would generally lose the Hilbert factor class.
- NB: `nonlocal_bridge.md`, especially the complete NB2 tail induction,
  with the corresponding NB2 section of `partial_audit.md`.

The proof below supplies every new interface from HFA to those deterministic
and probabilistic geometric arguments.

## HHC2. Extension and cutoff preserve a uniform Hilbert bound

Since the total multiplier is at least lambda, `R_H>=lambda>0`; zero norms
cannot occur. After balancing the factors, write

    k(z,w)=R_H <b_0(z),c_0(t,w)>,
    ||b_0||<=1, ||c_0||<=1.

Below z=(t,x,v); all increment factors retain their displayed physical time.

Choose bounded Borel representatives, clipping their Hilbert norms if needed,
and replace `c_0(t,w)` by `[c_0(t,w)+c_0(t,-w)]/2` if its even representative requires
repair. This preserves the norm bound and the represented total kernel almost
everywhere. By Fubini, there is a Borel full-measure subset E of the local base
region such that the representation and stable bounds hold for almost every
increment at each base in E. Off E, and outside the local region, extend the
multiplier by the constant lambda.

The represented extension is

    k_ext(z,w)=R_H 1_E(z)<b_0(z),c_0(t,w)>+lambda 1_(E^c)(z),
                                                               (HHC2.1)

as an equality for almost every increment at EVERY base. It has a Hilbert
factorization in `H direct_sum R` with factors

    b_ext(z)=(sqrt(R_H)1_E b_0(z), sqrt(lambda)1_(E^c)),
    c_ext(t,w)=(sqrt(R_H)c_0(t,w),sqrt(lambda)).              (HHC2.2)

Both norms are at most `sqrt(R_H+lambda)`. The admissible extension has
factor product at most `R_H+lambda`. If at a base in E the represented
multiplier violates a pointwise bound on an increment-null set, replace it
there by lambda, taking the union with its reflection. The same repair handles
any remaining pointwise evenness exception. This is a Borel increment-null
repair at EVERY base, so it changes neither its generator nor the represented
posterior for any actual base law, including a singular one. The original
classical equation remains true almost everywhere in its base variables.

For `delta>0` now put

    k_delta(z,w)=lambda 1_(|w|<delta)
                          +k_ext(z,w)1_(|w|>=delta).     (HHC2.3)

Enlarge the Hilbert space once more, with

    b_delta(z)=(b_ext(z),sqrt(lambda)),
    c_delta(t,w)=(c_ext(t,w)1_(|w|>=delta),
                                      sqrt(lambda)1_(|w|<delta)).

Each factor norm is at most `sqrt(R_H+2lambda)`, so their product is at most
`R_H+2lambda`, uniformly in delta. The actual multiplier is pointwise even and
between the ORIGINAL lambda and Lambda. The factor representation holds for
almost every increment at each base, which is all the entropy proof uses.

Kinetic dilation and Galilean translation simply compose b with the transformed
base and replace c(t,w) by c(t_0+r^sigma t,rw). Their norm bounds do not change. Reflection of
x treats the backward-characteristic spatial sign. Thus all normalized boxes
used in CB have one uniform factor bound.

## HHC3. Explicit original-coefficient laws and normalized occupation

For fixed delta, construct the process by the additive symmetric velocity Lévy
noise `lambda 1_(|w|<delta)|w|^(-d-sigma)dw`, together with independent proposals
of increments `|w|>=delta` at intensity
`Lambda |w|^(-d-sigma)dw dt`. At each proposal accept with probability
`k_delta(t,X,V,w)/Lambda`; integrate V to obtain X between and across proposals.
The proposal rate is finite for fixed delta, so this is a literal measurable
recursion, not a solution asserted for a raw infinite-activity state-dependent
coefficient. Independent future driving noises give the strong Markov restart.
The jump formula, symmetric-truncation zero drift, nonexplosion, and backward
physical-time convention are exactly CB7a's verified construction.

Starting from a point in a normalized compact comparison box gives a uniform
initial beta moment for any fixed `0<beta<min(1,sigma)`. The stable upper bound
pays its required finite-horizon moment, as in FRA6. Therefore FRA/HFA, with THF for arbitrary time-dependent increment factors,
apply to
this EXISTING conservative law. They give a phase occupation density rho_delta
with

    int_0^T int rho_delta log_+(rho_delta) dz dt <= C_T,    (HHC3.1)

uniformly in delta and in every normalized starting point/time used below.
If FRA is written with the stable Fourier normalization, divide the physical
multipliers and R_H by the fixed positive normalizing density constant; it
depends only on d,sigma and is absorbed in C_T. This is no additional parameter.

For every phase-spacetime set A of measure a and every M>1,

    E int_0^T 1_A(t,Z_t)dt <= M a+C_T/log M.              (HHC3.2)

It follows by splitting at density M; the same bound holds after any stopping
because stopped occupation is dominated by the conservative occupation. In
particular every joint Lebesgue-null base set has zero time occupation, from
EVERY deterministic starting point.

For a projected set B in a unit time-space box and a process stopped in a fixed
velocity ball U, apply (HHC3.2) to `A=B x U`. Taking `M=|B|^(-1/2)` when
`0<|B|<e^(-2)` gives the normalized projected modulus

    Omega(|B|)<=C sqrt(|B|)+C/log(1/|B|),                 (HHC3.3)

enlarged monotonically for larger sets and set equal to zero at zero.
All constants depend only on the parameters in HHC1 and fixed normalized
geometry. This is exactly the quantitative PO input to CB, with physical time
retained. The full-phase estimate also pays the a.e. source interface next.

## HHC4. Classical comparison without leaving the factor class

Let g be a bounded nonnegative classical supersolution in the compact regions
used for CB's growth argument, nonnegative at all receiving velocities. First
apply the essential-bound clipping and normalization in CB7b to the original f:
interior continuity preserves all interior values and derivatives, and Fubini
preserves the equation almost everywhere when exterior values on a joint null
set are clipped. Thus for either required sign,

    g=1 +/- u+H(t+1)>=0,        Tg-L_k g>=0 almost everywhere,

where `H=||h_normalized||_infinity` is the essential source bound.

Choose the fixed smooth cutoff chi(v), equal to one near the closed comparison
velocity ball and supported strictly inside the classical velocity region, and
put `G=chi g`. Since g is globally nonnegative in velocity, at all comparison
bases

    G=g,  TG=Tg,  L_k G<=L_k g.

For this ONE classical test and its fixed compact comparison region K, the
centered second difference gives, almost everywhere there,

    |(L_(k_delta)-L_k)G|
       <=C Lambda ||D_v^2G||_(L^infinity(K')) delta^(2-sigma)
       =epsilon_delta ->0,                              (HHC4.1)

where K' has a slightly larger velocity margin. The bound need not be uniform
over different solutions. The corrected test

    G_delta=G+epsilon_delta(t+1)

is globally nonnegative and satisfies `T G_delta-L_(k_delta)G_delta>=0` almost
everywhere on the comparison region. Its only discarded base exceptions have
zero occupation by (HHC3.2). The stopped jump formula therefore supplies the
required supersolution comparison for G_delta from every starting point.

This is the ORIGINAL represented coefficient, truncated only below delta.
No Pucci/minimizing kernel is selected, so no unbounded coefficient-factor norm
is introduced. The compact velocity support makes the jump formula legitimate
without any exterior derivative assumption; the added velocity-independent time
term has zero collision operator. Spatial/time cutoffs may be placed outside
the fixed stopping region exactly as in RF4 and CB7a.

## HHC5. Growth, covering, tails, and the target norm

CB2's controlled finite-jump support bound uses only the stable characteristics;
its probability is independent of the proposal rate in HHC3. The half-box
occupation estimate (HHC3.3), strong Markov restart, and HHC4 comparison supply
CB3's high-density-to-stack implication. CB4 then gives its polynomial upper
bound on the radii of high-density cylinders. These are precisely the two
hypotheses of CB5's verified geometric ink-spots recurrence.

For each fixed supersolution, cylinder, and finite expansion chain, apply those
comparisons to G_delta and send delta to zero. This first gives the exact stack
inclusion and radius bound for the ORIGINAL g, with the same structural
constants. Only after that passage run the deterministic covering recurrence.
Thus an early half-measure high set forces `g>=c_*` on the fixed late cylinder.
Choosing the normalized essential source `H<=c_*/2` gives one-scale oscillation
contraction for u. Every comparison point lies where chi=1; exterior velocity
exits retain nonnegative values rather than an invented zero boundary value.

The class HHC1 is invariant under the translations, kinetic scalings and
velocity-tail clippings used in NB2. The latter change the function, not the
coefficient. NB2's nested-interval induction pays the exterior clipping source
using only the stable upper bound and chooses an intrinsic exponent
`0<beta<min(1,sigma)`. At each fixed scale its own delta is sent to zero before
the next step; no uniform solution Hessian or common cutoff sequence is assumed.
The resulting Euclidean exponent is `alpha=beta/(1+sigma)`, and the initial
normalization by the solution and source essential bounds gives (HHC1.2) on
exactly the requested interior domain.

All supporting geometric and tail arguments apply with their structural
constants additionally depending on R_H through (HHC3.3). This proves the stated
partial theorem with no remaining PO or actual-law-existence premise.

## HHC6. What this does and does not settle

HFA/THF's actual-law entropy hypothesis has now been connected to the complete
classical Hölder conclusion for its coefficient class, including a.e.
representations, source essential norms, original-kernel cutoff, and infinite
Hilbert dimension. A finite shell family benefits from HFA3's square-root
factor bound instead of a direct sum bound when that factorization is available.

The exact unrestricted target supplies no uniform R_H. HFA4's fixed-ellipticity
Walsh family forces `R_H>=epsilon sqrt(N)-a_0`, so the present constants need
not remain bounded over all admissible kernels. This is a proper extra-parameter
result, not an unconditional target proof or a target counterexample. The
unrestricted same-clock projected-overlap obligation remains open.
