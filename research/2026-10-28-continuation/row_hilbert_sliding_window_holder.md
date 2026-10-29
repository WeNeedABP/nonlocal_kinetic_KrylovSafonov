# Holder regularity from window-local Hilbert approximation and a row square budget

Date: 2026-10-28. Author: `/root/row_budget`.
Status: complete proper-class theorem candidate; full interface audit requested.
This note builds on HGC's Gram compactness and the original-classical
realization mechanism also present independently in the newly advanced
main branch's OCM/AOC/RWV work. No novelty or unrestricted resolution is
claimed. Its Hilbert increment baseline may have arbitrary radial variation.

## HSH1. Exact additional hypothesis and conclusion

Fix d>=1, s in (0,1), 0<lambda<=Lambda, R<infinity and B<infinity,
with R,B>=0. Put sigma=2s and dmu_log(w)=|w|^(-d)dw.
There exist L_*>0, alpha_* in (0,1), C_*<infinity depending only on

    d,s,lambda,Lambda,R,B,

such that the EXACT classical estimate in `launch_message.txt` holds
for every admissible kernel satisfying the following extra hypothesis.

Write K(t,x,v,v+w)=k(t,x,v,w)|w|^(-d-sigma). For EVERY real window
origin q0, there exist a real separable Hilbert space H_(q0), strongly
measurable factors

    b_(q0)(t,x,v) in H_(q0),  c_(q0)(t,w) in H_(q0),
    ||b_(q0)||<=sqrt(R), ||c_(q0)||<=sqrt(R),
    c_(q0)(t,-w)=c_(q0)(t,w),

such that, at almost every equation base (t,x,v),

    integral_(exp(q0)<|w|<exp(q0+L_*))
       |k(t,x,v,w)-<b_(q0)(t,x,v),c_(q0)(t,w)>|^2
                                      dmu_log(w)<=B.   (HSH1.1)

The factors and their Hilbert space MAY change with the chosen window.
Their increment factor depends only on physical time and increment,
not on x,v. No joint measurability in the indexing parameter q0 is needed:
each use below chooses one deterministic window and its corresponding
measurable factors. The row residual may depend arbitrarily on all base
and increment variables. The separate Hilbert summand need not be positive;
the FULL actual coefficient k retains the original stable ellipticity.

The conclusion is

    ||f||_(C^(alpha_*)((1/2,1) x B_(1/2) x B_(1/2)))
       <=C_*[||f||_(L^infinity(D))+||h||_(L^infinity(Q))].
                                                       (HSH1.2)

All domains, source essential norms, exterior velocities, and classical
derivative conventions are exactly those in RSH1 and the target. The
length L_* is existential; no numerical R,B dependence is supplied.

A simpler sufficient case has ONE global factorization

    k=<b(t,z),c(t,w)>+r(t,z,w),  ||b||||c||<=R,
    sup_(q0) integral_(q0<log|w|<q0+L_*) |r|^2 dmu_log<=B

in every row. The theorem also permits window-dependent factors as in
HSH1.1. Neither representation follows from unrestricted ellipticity.

## HSH2. Global Hilbert row budgets exclude the LSP label

Suppose an actual predictable law has the stable characteristics and

    k_t(w)=<b_t,c(t,w)>+r_t(w),
    ||b_t||,||c(t,w)||<=sqrt(R0),
    integral |r_t(w)|^2 dmu_log<=B                      (HSH2.1)

pathwise almost everywhere. The increment factor c is deterministic in
physical time; b_t may retain the whole actual past.

Conditionally average b_t and r_t given the current phase. The norm of
the former stays at most sqrt(R0); conditional Jensen reduces the row
square norm. The resulting Borel state representation describes the
original one-time forward measures and meets EAD's factor/remainder
hypotheses. Consequently EAD gives a full-phase occupation entropy bound.

After a deterministic restart and arbitrary kinetic dilation, the same
factor bounds and global logarithmic row budget hold. Conditioning on
past histories gives the same uniform bound from normalized compact
initial states; it does not require a Markov projection. Therefore every
step of RGL2--RGL4 applies, with EAD's general Hilbert input replacing
its rank-one special case. A nontrivial initial tag I=chi(t,X_t) is
impossible under HSH2.1.

For LSP's removed testing channel write j(w)=J(w)|w|^(d+sigma), with
0<=j<=lambda/2. Then

    k_t^res(w)=<b_t,c(t,w)>-j(w)+r_t(w).

The deterministic correction can be absorbed into one extra Hilbert
coordinate: append sqrt(lambda/2) to b and -j/sqrt(lambda/2) to c.
Both squared norms increase by at most lambda/2. The actual residual
coefficient has lower bound lambda/2 and upper bound Lambda, while
the square remainder is unchanged. Thus the same communication theorem
applies after removal. Alternatively the correction has zero posterior
displacement in the entropy identity.

## HSH3. Exact negation and fixed-alpha inner sequence

Assume no finite L admits any uniform positive classical Holder estimate
for the class HSH1.1 with parameters R,B. Fix once

    0<4alpha<beta<min(1,sigma).

Choose L_j->infinity. By STF2, each failed class has unbounded weighted
same-time alpha seminorm among normalized classical inputs. Choose its
inputs with seminorm tending to infinity fast enough for STF3--5.
Keep alpha FIXED in this entire inner sequence. The normalized classical
functions converge locally uniformly to one sharp ancient profile u_alpha.

After the exact STF Galilean translation and kinetic dilation, choose
HSH1.1's factors on the window corresponding to the central normalized
range -L_j/2<log|w|<L_j/2. Dilation merely shifts the original log-window
origin; the hypothesis provides those factors. Their norms remain R,
and c_j is still deterministic in normalized physical time. They satisfy

    integral_(exp(-L_j/2)<|w|<exp(L_j/2))
             |k_j(t,z,w)-<b_j(t,z),c_j(t,w)>|^2
                                      dmu_log<=B.     (HSH3.1)

Only ONE chosen window and ONE factor pair are retained for each j.
No measurable choice over an uncountable family of windows is invoked.

## HSH4. Original classical realization with retained Gram coordinates

Use ROR2's growing compact phase tests from the ORIGINAL normalized
classical equations, including its time pullback, receiver-tail bound,
essential-source convention and vanishing total residual. The newly
advanced main branch's OCM/AOC gives the same original-classical mechanism;
we require no constrained viscosity approximation.

Extend the repaired original multiplier by lambda outside its equation
region and on any exceptional joint base set. Extend the represented
baseline h_j=<b_j,c_j> there also by lambda, using factors

    b_j^ext=(1_E b_j, sqrt(lambda)1_(E^c)),
    c_j^ext=(c_j,sqrt(lambda)).                        (HSH4.1)

Here E is the deterministic good equation base set. Both norms are at
most sqrt(R+lambda). The row residual is zero off E and unchanged on E.
Choose increment-even measurable representatives; increment-null repairs
do not affect the generator or the square integrals at any good base.

For the ACTUAL law use the fixed scalar lambda baseline below delta_j,
and the original multiplier above delta_j, with delta_j->0 chosen AFTER
the individual classical test's Hessian. This is the explicit interlaced
law in TBI/OCM. Its positive-time phase density pays all joint PDE and
representative null sets. The small-jump change has vanishing source.

Retain h_j^ext and its deterministic Gram kernel G_j(t,w,w') as extra
control coordinates. Do NOT assert that the cutoff coefficient has
HSH3.1 below delta_j. That assertion is generally false and unnecessary.
For every fixed annulus A_Q, eventually both delta_j<Q^(-1) and
2 log Q<L_j. On A_Q the actual coefficient equals the original, so

    integral_(A_Q)|k_j^delta-h_j^ext|^2 dmu_log<=B.     (HSH4.2)

All actual triples meet HGC's compact Gram/domination constraints with
parameter R0=R+lambda. Thus joint actual path/control compactness and
HGC yield a limiting actual multiplier with a GLOBAL row budget and
Hilbert representation HSH2.1, using one deterministic time-dependent
increment factor in the fixed space ell2.

The actual martingale passage uses only the k-coordinate and the
original classical tests. ROR5's stopped drift, actual overshoot and
4alpha<beta uniform-integrability argument is unchanged by adjoining
G,h. Hence u_alpha(-t,Z_t) is an EXACT square-integrable martingale.
STE and DSC give MRP's O(alpha) clipped-source, color-energy and initial
tag-deficit bounds, with constants independent of the factor dimensions,
R,B or j. The normalized initial compact is fixed structurally.

## HSH5. Outer alpha limit and contradiction

Complete HSH3--HSH4 separately for each alpha_n decreasing to zero.
Each resulting sharp law has factor bound R0=R+lambda and global row
square budget B. Retain its deterministic Gram, actual baseline and
original multiplier coordinates in LSP's additional path/control limit.
All those compact constraints are uniform in n.

After LSP removes its fixed J, keep the ORIGINAL multiplier coordinate
k as well as h,G; the actual smooth-test generator uses k-j. The latter
is still jointly continuous in the retained k, since j is fixed and
deterministic. HGC applies unchanged to the original pair k,h and gives
the same global residual representation in the outer limit.

Along that SAME actual limit, LSP supplies a nontrivial immutable Borel
spatial tag. The actual residual coefficient has the representation in
HSH2 with one additional deterministic j coordinate, with parameter
at most R+3lambda/2 and the same B. HSH2 forbids the tag. This is a
contradiction.

Consequently some finite L_* admits a uniform positive exponent and
finite estimate constant. This proves HSH1.2 with exactly the allowed
parameter dependence and no remaining coefficient-selection premise,
subject to the stated written-audit status.

## HSH6. Relation to the other saved results and exact limitation

At the same length and budget, a deterministic scalar increment baseline
is a one-dimensional Hilbert baseline, so HSH includes RSH/RTB hypotheses
when R is at least its uniform amplitude. The old HHC class has zero
remainder and therefore satisfies HSH1.1 at every length. EDH's global
square-Dini class supplies its window budgets on small radii; the present
global-window formulation directly includes the global logarithmic
remainder subclass, and unlike it permits infinite total row budget.
Existential sufficient length thresholds of different theorems need not
coincide; no exact threshold inclusion is asserted.

The new main-branch RWV condition controls radial variance around an
angular mean and permits arbitrary angular base dependence. HSH instead
permits arbitrary radial dependence in a bounded Hilbert factor plus a
row remainder. These hypotheses are distinct. For example a bounded
factor h=a0+epsilon b(z)c(log|w|), with a nonconstant repeated bounded
radial pattern c, can have optimized angular radial variance proportional
to window length while its Hilbert norm stays fixed. HSH can additionally
allow an infinite-budget sparse remainder to that baseline. Conversely,
an arbitrary angular family need not have uniformly bounded Hilbert norm.
No claim of strict inclusion of the entire RWV class is made.

The unrestricted target allows Hilbert approximation costs and radial
row errors to grow with the logarithmic window without the fixed R,B
bounds. HSH supplies no quantitative control of L_*(R,B) that includes
such kernels. It remains a proper-class theorem, not a complete answer
to the original exact problem.

Sources: HGC, ROR, RGL, TBI, STF/STE/DSC/LSP and EAD in their referenced
repository files; new-main comparison sources RWV, AOC and ARE at
commit 334618b78943dc99502a3a640645c4ce9b95ac32.
