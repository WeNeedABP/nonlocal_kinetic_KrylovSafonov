# A common Hunt family retaining the folded curvature ledger

Date: 2026-11-09 UTC. Author: `/root/cohort_decoder`.
Abbreviation: FHC.
Status: **auxiliary fixed-profile selection theorem; independent audit
requested.** This constructs a new common phase family. It does not
declare an arbitrary FCT limit Markov, or prove a quantitative overlap.

The complete FHS theorem and its independent root audit were recovered
and read:

- `research/2026-11-03-evening/comm_fixed_profile_hunt_selection.md`,
  `14bef5e94e3b23037833b936e145fc4dfdbb01c8`;
- `research/2026-11-03-evening/root_audit_fixed_profile_hunt_selection.md`,
  `58f9de8bf760c98a71f27cb92355514c9c5bdf1d`.

FHS already proves the all-birth Hunt selection method for one fixed
continuous raw martingale profile. The new point here is that FCT's
two concave supermartingales and countably many curvature inequalities
form equally closed, stable selection constraints. They preserve the
full curvature and raw-BV ledger while removing a separate immutable
tag from the phase selection.

Further frozen inputs: FCT `b3f34dfd7a48b0688607428c506c076c3ae43a50`,
MRP `24bf43568433987c8b6f000bae1ca60d227d8b25`, and AHB
`1f03dfed40ed048469ae409ca9921d6bc36be82c`.

## 1. Statement on one fixed finite physical strip

Fix a finite terminal time T and one continuous ancient raw profile
U=U_alpha on [0,T] times phase space, with its fixed sub-beta growth
and the MRP all-birth realization. Fix alpha throughout the selection.
The original MRP row bounds are lambda<=k<=Lambda. Put c=lambda/2,

    d(u)=min(u,1-u),
    S_+(u)=d(u)+u,             S_-(u)=d(u)-u,
    E_m={1/m<=|w|<=m},
    a_m(t,z)=(c/2)int_(E_m)|delta_w^2 U(t,z)|nu(dw).
                                                               (FHC1)

There is one Borel family P_(s,z) of actual PHASE path laws from
every birth (s,z), 0<=s<=T, with the following properties:

1. Before T it has X'=V, no continuous velocity martingale, zero
   symmetric-truncation velocity drift, and an actual predictable
   even row in [lambda/2,Lambda+lambda/2]nu.
2. Its space-time phase process is a normal strong Markov Hunt
   family, with absorption at the ACTUAL phase reached at T.
3. Under each birth law, S_+(U), S_-(U), and
   d(U)+int a_m for every m are class-D supermartingales.
4. For each birth law or any admitted initial mixture, its canonical
   decompositions have

       U=U_0+M+B,             d(U)=d(U_0)+M^d-K,
       |dB|<=dK,
       dK >=(lambda/4)int|delta_w^2 U|nu(dw)dt.        (FHC2)

For the original near-bit initial law, with its immutable I retained,
the SAME selected phase kernel is used for either tag at a given
initial phase. Its initial tagged law is unchanged. On its actual
paths all FCT native curvature, raw-BV, clipped variation, full bracket
and branch-change estimates follow again, with AHB's D_alpha(t).

The family may depend on alpha and T. No common choice across all
terminal T, no Feller modulus, no overlap lower bound, and no
Markov property of an alpha->0 weak limit is asserted. A universal
Borel feedback multiplier or universal Revuz version of its clocks
is also not part of the statement; the selected object is the PHASE
law family with admissible actual controls.

## 2. All-birth nonemptiness needs no near-bit hypothesis

MRP2--5 realizes U as a true martingale from any deterministic
space-time phase point. As checked explicitly in FHS1 and its audit,
the near-bit initial premise enters only the later small-error
estimates. It is not needed for existence, the compact approximation,
or the exact-U martingale identity.

At each such birth apply the finite-annulus common-field control

    k_n=k-c s(U)sign(delta_w^2 U)1_(E_n),
    s(u)=+1 for u<=1/2, and -1 for u>1/2.              (FHC3)

FCT's exact identities imply that S_+(U), S_-(U), and
d(U)+int a_m are supermartingales whenever n>=m. The range and
stable-moment estimates give a finite bound for their compensated
clocks on the remaining strip. At a general birth this bound need
not be small: d(U(s,z)) can be as large as 1/2. It is, however,
uniform over compact birth sets. The negative range grows only
with the fixed sub-beta profile envelope.

The FCT annulus compactness then supplies an admissible law with
all the constraints in FHC1--2. This proves nonemptiness from every
birth without assigning a tag to that birth or asserting a small
initial deficit where none is known.

## 3. The closed compact fibers

Use FHS's space-time state E=[0,T] times R^(2d), elapsed-time
canonical paths, and the saturated physical clock S_r=min(s+r,T).
At elapsed time T-s freeze the phase at its actual terminal value.
Retain relaxed controls with the compact weak-star action set of
even rows in [lambda/2,Lambda+lambda/2], based on the finite measure
(1 wedge |w|^2)nu(dw).

Let C(s,z) consist of joint phase/control laws satisfying the smooth
controlled martingale problem and all the supermartingale constraints
in item 3 above. The a_m clocks include the active-time indicator
1_(S_r<T). The fibers are convex and nonempty.

Stable maximal moments and Aldous bounds give compactness uniformly
over compact birth sets, exactly as in FHS2. The additional closedness
check is explicit. S_+(U), S_-(U) and d(U) are continuous functions
of the space-time phase and have its allowed raw growth. For fixed m,
a_m is also continuous: the mark annulus is finite, U is continuous,
and its full receiving values have a uniform polynomial envelope on
compact departure sets. It has sub-beta growth in the phase.

Under converging birth states and joint path/control laws, phase
evaluation converges at deterministic times after exclusion of fixed
jumps, and each fixed-annulus integrated clock converges after compact
localization. The spare stable moment supplies uniform integrability
for both its field and clock factors. Testing the inequalities against
bounded continuous past cylinders therefore passes every one of the
countably many supermartingale constraints to the limit. A monotone
class argument supplies the full past filtration.

The moving absorption endpoint behaves exactly as in FHS: its active
indicator changes only on a time interval tending to zero, stable
increment estimates exclude a terminal jump, and freezing the ACTUAL
phase preserves all continuous profile values. Thus the entire birth
graph is closed and locally uniformly compact, not merely closed in
one fixed fiber. The compact-section measurable selection and maximum
operations used in FHS consequently apply here as well.

## 4. Conditioning and pasting preserve the curvature constraints

Right-continuous augmentation preserves the class-D supermartingales
by reverse conditional convergence and their L1 right continuity.
It preserves the smooth controlled martingales in the same way.
This includes the initial germ.

At a finite stopping time rho, conditional optional sampling shows
that the restarted future law satisfies S_+ and S_- inequalities
from the deterministic initial value U(Y_rho). For the curvature
constraint, its clock is additive:

    C_m(rho+r)-C_m(rho)
           =int_0^r 1_(S_(rho+u)<T)a_m(Y_(rho+u))du.   (FHC4)

Subtracting the F_rho-measurable past clock therefore gives exactly
the same future constraint from Y_rho. No original history or tag
appears in its definition. Conversely, pasting any measurable
admissible continuation preserves these inequalities by conditional
expectation, since the starting field values agree and the clocks
add. The true jump causing rho remains in the prefix.

This is the essential reason the folded construction admits this
extension. A constraint with an external immutable sign would require
retaining that sign as an additional state coordinate; FHC's constraints
are all functions or additive clocks of the common space-time phase.

## 5. FHS selection and the resulting common phase future

Use exactly FHS4's countable discounted phase objectives

    J_(f,q)(Q)=E_Q int_0^infinity exp(-q r)f(Y_r)dr,

with a countable determining C_0 state core and positive rational q.
They are bounded continuous functionals on the cadlag path-law space;
their tails are uniformly discounted. Successive maximization leaves
nonempty compact Borel fibers.

The conditioning/pasting argument of FHS applies unchanged because
Section 4 has checked those operations for every added constraint.
Replacing a nonmaximizing continuation at rho would increase its
objective by its positive discounted future contribution while
preserving all prior objectives. Consequently the final intersection
is stable under stopping-time conditioning and maximizing pasting.

Equality of its countably many Laplace objectives determines each
one-time phase marginal; right continuity upgrades equality almost
everywhere in elapsed time to every time. Iterated conditioning then
determines all phase finite-dimensional laws and hence the whole
cadlag PHASE law. Projection of a Borel joint-law selector gives the
claimed Borel family. Its conditional phase future at every stopping
time depends only on Y_rho, including in the augmented filtration.
The control law itself need not be unique.

As in FHS5, the dt-density of the actual jump compensator excludes
nonzero velocity jumps on predictable stopping graphs. Position and
physical time are continuous, and absorption creates no jump. Thus
the selected normal strong Markov phase family is quasi-left-continuous
and Hunt. This does not appeal to a Feller theorem for rough rows or
to closure of Markovianity under a weak limit.

## 6. Reconstruct the native ledger on the selected law

For each selected law take the canonical Doob--Meyer clocks K_+
and K_- of S_+(U) and S_-(U), and set

    K=(K_++K_-)/2,              B=(K_--K_+)/2.

This gives |dB|<=dK. The supermartingale d(U)+C_m and uniqueness
of the predictable finite-variation decomposition show that K-C_m
is increasing for every m. Monotone convergence gives the full
curvature domination FHC2. The actual row bounds and fixed profile
then prove the range, L1/L2 clock and clipping estimates directly,
by FCT. The clocks are continuous because the field has no predictable
jumps. No equality with the original preselection path clocks is used.

Now mix the SAME selected kernel over the original joint initial
law (Z_0,I). The future selected phase law depends on Z_0 rather
than a separate value of I. Its supermartingale constraints hold
in the filtration retaining I, by conditioning on that initial pair.
Since d(U_0)<=|U_0-I|, optional sampling and the deterministic
range envelope give E K_t<=C D_alpha(t). Raw-BV domination then
reconstructs both tags' clipped fidelity, their full native energy,
and the cusp/branch-change budgets exactly as in FCT.

Genuine common finite source marks may be constructed on this selected
law with their actual compensators and true POST states. The future
supermartingale estimates are its OWN conditional estimates. This is
not a transfer of the tagged path law or source histories from a
previous realization.

The gain is therefore a common all-birth phase continuation carrying
the folded full-curvature and raw-BV constraints at fixed alpha. It
removes the tag-dependence of the SELECTION while preserving the
native ledger. It supplies no rate of spatial communication, no
conditional line-time density, no universal Borel multiplier, and
no limiting velocity-graph theorem. Those remain separate obligations.
