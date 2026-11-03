# Uniform crossing clocks under the selected first-source law

Date: 2026-11-03. Author: /root/copy_current.
The finite-restart argument was suggested by /root.
Status: auxiliary theorem; independent audit requested.

## GCR1. Full-row scope and the actual selected experiment

Use two independent GSL selected laws Q_0,Q_1 on the SAME slab
[s,T], T-s=ell h<=1, with their immutable labels 0 and 1. Here use
the original FULL stable increment-even rows of UCR/FSG, in scalar
position and velocity. The source j_A is even, supported in a fixed
bounded annulus, and at most half the original lower row there.
Thus BOTH K and K-j_A have common structural full lower and upper
stable bounds. The initial ordinary histories are retained.

At sigma<=1, residual velocity integrals and their splicing below are
read in the symmetric-truncation/bounded-test characteristic sense of
UCR. No globally integrable velocity martingale is asserted there.

GSL and GSC1--5 apply in this scope whenever their original integrable
martingale and endpoint-error premises hold. Those proofs use the
finite source clock, optional sampling, the classical profile identity,
and paid original brackets; they do not require a global velocity second
moment or deletion of the large stable jumps. GSC6's bounded-jump raw
chart conclusion is not being imported into this full-tail statement.

For each particle there is exactly one distinguished source tau_i.
Before it the unselected physical row is K_i-j_A; at it use the actual
annular mark; after it the whole original K_i resumes. The forced hazard
may diverge at T. Its mark is bounded, and its actual number is ONE.

Let U_alpha have FSG's same-time modulus, and suppose GSC supplies

    sup_(actual bounded stopping theta) E_Qi
                        |U_alpha(theta,Z_i(theta))-i|<=C alpha. (GCR1)

For a compensated profile the explicit original source error from
GSC2 must be added and be O(alpha) before asserting GCR1. Define genuine
INDIVIDUAL fidelity deaths

    theta_i=T wedge inf{t>=s: |U_alpha(t,Z_i(t))-i|>K alpha},
    Theta=theta_0 wedge theta_1.

Then Q_i(theta_i<T)<=C/K by GCR1 at the actual first exit. Immediate
exit at s is included. FSG's deterministic support argument gives
fixed a_K,delta_K>0, independent of alpha and h, such that

    |W_t|>=a_K whenever |D_t|<=delta_K and t<Theta,
    D=X_1-X_0, W=V_1-V_0, alpha<=1/(4K).            (GCR2)

This holds for EVERY fresh pair from these same individually surviving
Q populations. It does not assert a gap for different source-age tags
within one immutable-label population.

## GCR2. A lawful residual extension at the next actual source

Fix any stopping time S<Theta of the product filtration. Let rho be
the next still-unrealized distinguished source time after S, or T if
none remains. On [S,rho) both velocities follow their unselected rows,
each either K_i-j_A or K_i according to its current born flag. These
rows retain the common original stable constants.

To apply UCR, construct an admissible extension ONLY for the purpose
of bounding the positive count before rho. Stop the residual velocity
integrals at rho, removing the distinguished increment at rho itself,
and from their actual pre-rho values append an independent symmetric
stable process with a fixed admissible row. Integrate this extended
velocity to define its position. Its paths agree with the actual paths
before rho, and their positions agree also at rho. Its entire row is
predictable and has the common stable bounds.

This construction is legal in the enlarged filtration: the removed
marked source is disjoint from residual marks, its annular mean is zero,
and the residual compensated integrals stopped at rho retain exactly
their residual compensators. The new post-rho noise is independent.
No event concerning the future next source is inserted into a jump
compensator. UCR explicitly permits arbitrary predictable history
dependence and additional independent filtration information.

Apply UCR's uniform conditional future-count bound to this extension,
with the actual stopping Theta wedge rho. Before that stop it has the
actual clearance GCR2. Hence for each |z|<=delta_K/2, its visits to
D=z before the next forced event satisfy

    E[N_z((S,Theta wedge rho)) | F_S]<=C_K,           (GCR3)

where the constant uses the fixed upper bound 1 on slab length and
has NO dependence on h, the incoming velocity, the position, or the
forced hazard. First-hit stopping supplies the same estimate when S
is not itself a level visit, exactly as in UCR1.

At rho return to the ACTUAL process and its full postmark state, and
repeat. At most two distinguished events remain, so there are at most
THREE residual intervals. Tower conditioning and GCR3 give

    E[N_z((S,Theta)) | F_S]<=C_K^*,                  (GCR4)

uniformly at every stopping time S. Adding at most two possible visits
at the distinguished times would already suffice for this bound.
In the buffered nonatomic scope those visits in fact have probability
zero: condition on the complete path of the particle carrying the
distinguished event and use the independent partner's nonatomic
spatial law at that deterministic positive time. The selected marginal
is absolutely continuous with respect to the original marginal, so
the inherited deterministic-time nonatoms are preserved.

The replacement after rho is only an upper-bound device for one
stopped positive count. Every restart uses the actual postmark state;
neither selected law, its future, nor any physical endpoint is replaced.

## GCR3. Exponential counts and linear tube clocks, uniformly in h

The same completed-batch stopping argument as UCR4 now applies using
GCR4 in the ACTUAL Q product filtration. For constants c_K,C_K'>0,

    E exp(c_K N_z((s,Theta)))<=C_K',                 (GCR5)

uniformly in h, alpha and |z|<=delta_K/2. One can first stop after a
finite number of visits; the conditional bound rules out explosion.
An initial or final convention costs at most two visits.

For any nonnegative probability density eta_delta supported in
[-delta,delta], delta<delta_K/2, pathwise area formula and Jensen give

    A_delta=int_s^Theta eta_delta(D_t)|W_t|dt,
    sup_(h,alpha,delta) E exp(c_K A_delta)<=C_K'.      (GCR6)

Cadlag velocity paths are bounded on each finite realized interval,
so the pathwise area formula is legal before taking expectations.
There is no global first-velocity-moment hypothesis in GCR5--6.

At genuine individual deaths, independence and deterministic-time
nonatoms exclude meeting atoms as in FSG14. The same is true at
positive deterministic endpoints and at residual velocity jumps,
by the retained annular compensators. Thus continuous bounded tests
pass from the linear tubes to actual marked transverse crossings in
L1. If the initial pair has an atom at D_s=0, retain its outgoing
one-sided tube fraction exactly as in FSG; do not delete it.

## GCR4. Individual velocity tails and the full-tail binary mass bound

Suppose the original bounded-initial-phase construction supplies its
usual weak-sigma maximal tail on [a,b]. The selected left law differs
by the fixed survival density from GSL9, so it inherits a uniform
weak-sigma velocity tail. Removing the one distinguished bounded mark
leaves a residual process with the original upper row. Its conditional
maximal tail, followed by restoring that bounded mark, gives

    Q_i(sup_(s<=t<=T)|V_i(t)|>r)<=C r^(-sigma)       (GCR7)

for r above a fixed structural threshold, uniformly in h. Equivalently,
one may take the stated uniform left-edge tail as the input to this
step. No bounded support of V_s is asserted after a macroscopic start.

Let rho_r be the first time either individual velocity exceeds r,
including s if it is already outside. A high-velocity crossing must
occur at or after rho_r. Apply GCR4 there and retain one possible
endpoint visit. Together with GCR7 this proves

    E sum_(s<t<Theta:D_t=z)
            1_(max(|V_0(t)|,|V_1(t)|)>r)<=C_K r^(-sigma). (GCR8)

Consequently all individual crossing moments p<sigma are uniformly
finite. For sigma>1 the marked linear tube clocks with weight
1+|V_0|+|V_1| have uniformly bounded p-th moments for every p<sigma:
bound them by A_delta times the velocity maximum, then use GCR6 and
Holder with a velocity exponent still strictly below sigma. These are
the actual selected-law counterparts of FCV1--2.

In particular FCV3's exact two-component same-posterior binary algebra
can be applied to these SAME individually surviving Q populations.
The opposite-label term is paid by GCR8. The same-label quadratic
terms are paid, for sigma>1, by the true H^p velocity product identity:
the residual velocity is H^p for 1<p<sigma and the one bounded even
distinguished mark is itself a zero-mean martingale increment, with
uniform H^p maximum. Thus the whole selected velocity is H^p uniformly
in h. The same compactly supported spatial observation as FCV4 avoids
an unpayable Gaussian-tail second-moment estimate.

This gives a finite full-tail BINARY moment-matrix product for the
same alive law on compact threshold strips, uniformly in h at fixed K
and sigma>1. It does not assert that a killed moment matrix is itself
a conservative convex Hessian. Its true deaths remain.

## GCR5. Actual caps, original fidelity, and physical chronology

Every adapted increasing crossing clock capped at a deterministic
K_* is eligible for GSC4. For the actual count clock, or for a weighted
crossing clock when that clock is finite, its partial last atom samples
the TRUE posttime phase. Therefore

    E int [|U_alpha(t,Z_0(t))|+|U_alpha(t,Z_1(t))-1|]
                                                d(A_t wedge K_*)
                                  <=C K_* alpha,              (GCR9)

with the explicit original source compensation retained if required
by GCR1. For the opposite-label pressure clock sum |W|, the full-tail
p-moment argument in GCR4 supplies uniform cap-tail loss
C K_*^(1-p), 1<p<sigma, when sigma>1. A finite velocity cutoff gives
the corresponding elementary bounded-weight statement at all sigma.

On the fidelity-surviving crossings themselves, the pointwise profile
versus immutable-binary error is at most 2K alpha. GCR5 therefore pays
the chronological binary-current comparison by C_K alpha for bounded
crossing tests. In particular this includes compact velocity or
threshold tests at sigma<=1. It does not assert a nonexistent global
velocity-weighted first moment in that range.
The true initial, terminal, distinguished-source and fidelity-death
profile values are paid by GSC's stopping estimates.

The ordered-pair balance can be written using the residual rows
K_i-j_A before birth and K_i after birth, plus the at-most-two actual
distinguished jump terms. At a forced source, position does not jump
and almost surely it is not a meeting, so the ordering indicator keeps
its left value while the phase test takes its TRUE postmark increment.
The positive velocity-interval collision term is the same FSG8 term.
At a death retain the post-stop phase with the left ordering trace.
Alternatively use the full predictable Q row, whose forced part has
finite expected event count; the two formulations agree by its actual
source compensation. No unbounded hazard is silently bounded by an
original uniform ellipticity constant.

These are physical chronology and same-law posterior statements.
They give no automatic positive born-only normal subcurrent in the
mixture chart. The fresh-partner and final pressure-atom allocation
issues in ACS5, and EMD's general source-age tag-difference term, remain
when that is the current one actually seeks.

## Dependencies and novelty

Fully read sources used here:

- GSL `trace_first_source_good_slab_fidelity.md`,
  c31c759024c320ff67c7a42f009d2b4d97ddd1c7;
  GSC `copy_good_slab_conservative_chart_and_energy.md`,
  0d9f76549b6674b673ce454831ec78ad04db80bd.
- UCR `root_uniform_crossing_restart_without_velocity_stop.md`,
  ef151b6dc274e24aa4acc1c7bd1acc4ced13b291.
- FSG `trace_individual_fidelity_stops_cross_current.md`,
  945d82144d96b02ee4b5684f609d5de56c9c48b5.
- FCV `trace_fidelity_crossing_velocity_moments.md`,
  d3093f9291e9c7f3aafd4e7fb1900a94d6a20348.
- ACS `trace_actual_crossing_cap_and_stop_faces.md`,
  f12f07c511d091dff87b433d7fb011262642ec0a.

UCR/FCV already prove the original-law count/tail/cap consequences.
The new interface is GCR2's actual finite-source restart under the
selected law, despite its unbounded terminal hazard, followed by the
already paid SAME-law GSC stopping fidelity. No new unrestricted
Holder or source-sensitive receiving theorem is claimed.
