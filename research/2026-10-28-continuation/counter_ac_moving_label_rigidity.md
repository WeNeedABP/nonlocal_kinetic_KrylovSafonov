# No local immutable Borel label can factor through a smooth scalar phase

Date: 2026-10-28. Author: /root/counter_new; local-factorization extension
discussed with /root. Status: complete auxiliary theorem; audit requested.
This excludes arbitrary Borel classifiers of a scalar phase, not merely
null carriers. It remains a restricted geometry theorem for the limiting
label, not the unrestricted Holder estimate.

## MCL1. Actual-law assumptions and conclusions

Let (I,X,V) have the actual conservative kinetic characteristics of LSP1,
with I measurable initially, P(I=0),P(I=1)>0, X'=V, cadlag velocity,
zero symmetric-truncation drift, no continuous velocity martingale, and
predictable increment-even stable bounds of order sigma in (0,2).
Dimension d is arbitrary. Initial-tag conditioning preserves these
characteristics. TFS1.2 gives full phase support under each tagged law
at every positive deterministic time.

Let U be any nonempty open subset of (0,T) times R^d. The following
local representation is IMPOSSIBLE: there exist phi in C1(U;R) and a
Borel g:R->{0,1} such that

    I=g(phi(t,X_t)) for dt times P-almost every (t,path)
                         with (t,X_t) in U.              (MCL1.1)

In particular, an LSP spatial classifier cannot factor through any one
smooth scalar spacetime phase, even locally on one open patch. Neither
g nor its two level sets are assumed continuous, monotone, null, or of
finite perimeter.

There is also a rough-time extension. For every deterministic locally
absolutely continuous c:(0,T)->R and every fixed unit e in R^d, the
local representation

    I=g(e.X_t-c(t)) on {(t,X_t) in U}                  (MCL1.2)

is impossible for any Borel g and nonempty open U. No bound on c' is
needed. This includes arbitrary absolutely continuous translating
classifiers, beyond a rigid affine spacetime phase.

## MCL2. The pathwise Lusin-N observation

Let y:[s,t]->R be absolutely continuous and suppose g(y(r))=i for
Lebesgue-almost every r. Then

    g(a)=i for Lebesgue-almost every a in y([s,t]).     (MCL2.1)

Indeed the exceptional set E={r:g(y(r))!=i} is time-null. An absolutely
continuous real function maps null sets to null sets. Every wrong-label
value a in y([s,t]) has at least one preimage and all such preimages
belong to E, so the wrong-label values lie in y(E), a null set.
Continuity ensures y([s,t]) is an interval. No strict monotonicity,
lower derivative bound, density of a time slice, or conditional value
at a crossing time is required.

Only this forward Lusin-N implication is used. For a general BV y the
image y(E) can have positive measure; thus a singular BV frame cannot
be substituted here merely because MNC4 gives its time-erased absolute
continuity. Those are different assertions.

## MCL3. A positive-probability tube follows any short ballistic segment

Fix s>0, v_*, x_*, and a fixed epsilon>0. For sufficiently small h>0,
uniformly in the actual past,

    P(sup_(s<=r<=s+h)|V_r-V_s|>epsilon | F_s)
                           <= C h epsilon^(-sigma).  (MCL3.1)

This elementary estimate follows by splitting actual jumps at epsilon/4.
The large-jump compensator bounds their occurrence probability by
C h epsilon^(-sigma). Up to the first such jump, the small compensated
martingale has expected bracket at most C h epsilon^(2-sigma), and
Doob gives the same bound. Increment evenness removes the annular drift.
This estimate requires no first moment of the full jump measure.

Consequently, for h small enough and a sufficiently small initial phase
box around (x_*,v_*), the original-law probability of staying in a
prescribed small tube around

    q(r)=x_*+(r-s)v_*,   s<=r<=s+h,

is positive under EACH initially tagged law. Full phase support pays
the initial-box probability. The conditional estimate (MCL3.1), with
its bound less than 1/2, is then applied AFTER conditioning on that box;
it is not subtracted from its possibly tiny unconditional mass.
The position error is bounded by its initial error plus h times the
velocity error. A segment compactly contained in U therefore gives an
event of positive probability on which the entire path stays in U.

## MCL4. Proof for a smooth scalar phase

Work in one connected open ball whose closure is contained in U. If phi
is constant there, (MCL1.1) gives the same fixed value of I throughout
that ball. The opposite tagged law has positive spatial mass in every
nonempty time slice of a smaller spacetime box, by TFS1.2. Tonelli then
gives positive opposite-tag occupation, a contradiction.

Otherwise, after choosing a ball where phi is nonconstant, there is an
interior point (s,x_*) where its full spacetime derivative is nonzero.
Choose a finite v_* with

    partial_t phi(s,x_*)+v_*.grad_x phi(s,x_*)!=0.

Such a vector exists: if grad_x phi is nonzero choose its component
suitably, and otherwise use the nonzero time derivative. Along the
short ballistic segment q from MCL3 this derivative keeps its sign,
by continuity. Thus its two endpoint values enclose a nonempty fixed
compact interval J in their interior. Choose initial and velocity-tube
tolerances small enough that the endpoint values of every retained
path still enclose J and its entire spacetime path remains inside U.
Then shorten h if needed for the conditional tube estimate; equivalently,
choose h first using the local derivative bounds and then the tube
tolerances. The endpoint margins and position errors both scale as h,
so a fixed small velocity tolerance suffices as h decreases.

For each tag i there is therefore positive probability of a path whose
coordinate y(r)=phi(r,X_r) has image containing J. On the compact path
segment y is absolutely continuous by the C1 chain rule and X'=V.
The local label identity holds for almost every r on almost every such
path. MCL2 forces g=i Lebesgue-almost everywhere on J. Performing the
same argument for i=0 and i=1 contradicts the positive length of J.

This proof needs only one short trajectory tube in one open patch. It
does not claim a conditional crossing-time density or use a label
identity at the endpoints of that tube.

## MCL5. Proof for a locally AC translating phase

Choose an interior point (s,x_*) and h>0 so small that the following
segment and a small tube around it remain in U. Let

    B_h=[c(s+h)-c(s)]/h+1,   v_*=B_h e,
    q(r)=x_*+(r-s)B_h e.

Local absolute continuity implies continuity of c, so the spatial
displacement |c(s+h)-c(s)+h| tends to zero with h. Although B_h may
be large, the whole short segment stays near x_*; the velocity-tube
estimate is uniform in its center B_h e. Its phase satisfies

    e.q(s+h)-c(s+h) - [e.q(s)-c(s)] = h.

Take initial spatial error less than h/16 and velocity error less than
1/8. The endpoint coordinate errors are then less than 3h/16, and the
two endpoint values still enclose the same interval J of length h/2
for both tagged laws. Choose h small enough for MCL3 with these fixed
velocity tolerances. Each tag has a positive-probability retained tube.

On every retained path, y(r)=e.X_r-c(r) is absolutely continuous.
MCL2 again forces g=i almost everywhere on J for both tags, impossible.
This proves (MCL1.2) locally, without any regularity of g or bound on c'.

## MCL6. What this settles, and what it does not

This rules out smooth scalar-phase and absolutely continuous translating
label geometries for the conservative LSP limit, including arbitrary
Borel one-variable classifiers and local representations. It uses
genuine actual production through tagged phase support and the
conditional velocity tube. It is stronger than excluding a moving
Lebesgue-null carrier, since both classifier pieces may have positive
Lebesgue measure.

An arbitrary Borel function of (t,x) need not factor through one smooth
scalar phase on any open patch. No such factorization is obtained here.
Nor does compactness preserve absolute continuity of arbitrary moving
frames without extra uniform assumptions. Therefore this result alone
does not yield a uniform Holder theorem for unconstrained families of
frames or resolve the authoritative all-kernel problem.

Dependencies: LSP1 exact actual-law conclusion; TFS1.2 tagged full phase
support, source blob 4485189182ba4780faeb435e6d169f94bf32ab90; the short
velocity-tube reconstruction also appears in SPT2/TCO2. The prior APH
theorem (f742c497161cc621635c0ddb6ffbe7a2e159e534) concerns a uniform
classical estimate for rigid affine profiles; MCL is a different,
qualitative statement about the limiting immutable label.
