# Paired even source cohorts give a positive spatial current with cancelled birth boundary

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: exact all-row auxiliary construction. It retains both actual
source categories, their stopping exits and their true continuations.
No receiving-density or current-locality conclusion is asserted.

## PEC1. A genuinely paired source selection

Use the scalar actual bounded-jump law and PSC's nonnegative compact
eta, cumulative U, source G and chart y=x+U(t,x). Assume |G|<=C and
supp eta contained in [-M,M]. Retain incoming births in a compact
core where eta(V_pre)>=eta_*>0, with the same prehistory-dependent
spacetime cutoff for both signs.

Take a true even annular source category and split it by mark sign.
Choose its retained positive marks w and their negatives so that
all post-source velocities lie in two bounded bands

       V_post,+>=B,       V_post,-<=-B,
       B>max(M,C)+2 delta.

Such a statement is conditional on the displayed category/band
selection; the bounded-jump cutoff must include those annular marks.
No claim is made for a truncation whose available marks cannot meet
that selection. A lower stable channel with a sufficiently large
fixed retained annulus provides it in the corresponding auxiliary
reduction.

For each sign stop the true continuation at age H, its buffer exit,
or its first departure from the enlarged separated band with
V_+>=B-delta and V_-<=-B+delta. Increase B in the source selection if
needed so B-delta>C. The stopping endpoint is retained as a boundary.

Evenness gives equality of the two ACTUAL birth measures after
forgetting the sign and retaining the prehistory and |w|. In
particular their pushforwards to (t,y) agree:

                   B_birth,+ = B_birth,- = beta.    (PEC1)

Their joint birth law retaining |w| has the actual annular mark
density. This is stronger than merely having comparable rates.
It uses no equality or independence between the two future laws.

## PEC2. Exact current subtraction and its cone

Let the two PSC currents be

 J_+=(mu_+, (vbar_++G)mu_+ + n_+),
 J_-=(mu_-, (vbar_-+G)mu_- - n_-),                 (PEC2)

where n_+,n_- are the nonnegative separated eta-partner counts.
Each is a finite normal current with boundary beta-epsilon_+ or
beta-epsilon_-, respectively. Subtract them and put

 J_pair=J_+-J_-=(mu_+-mu_-, d),

 d=(vbar_++G)mu_+ +(-vbar_--G)mu_-+n_++n_-.       (PEC3)

With b=B-delta-C>0 one has

 d>=b(mu_++mu_-)+n_++n_-,
 |J_pair^t|<=b^(-1)d,
 div J_pair=epsilon_- -epsilon_+.                 (PEC4)

Thus y is a positive propagation coordinate for this ACTUAL paired
current, with bounded speed in physical time t. The two birth sources
cancel exactly; no source estimate or asymptotic cancellation is used.
Both stopping exit measures remain. Removing them would be an error.

In physical coordinates its Lipschitz pushforward is

 I_pair=(mu_+^phys-mu_-^phys,
                  vbar_+^phys mu_+^phys-vbar_-^phys mu_-^phys).

Its spatial component is nonnegative and at least
(B-delta)(mu_+^phys+mu_-^phys). Hence physical x also gives a bounded
propagation cone for the paired current.

## PEC3. A legitimate two-arm realization

One can realize PEC3 directly by curves, without changing either
actual future law. Disintegrate the two source-Palm measures over
the common prehistory and |w| birth measure in PEC1. Couple the two
regular conditional future laws over that same base, for example by
their conditional product. Each marginal is its original actual
post-source continuation with its own true stopping time.

Run the lower cohort backwards from its stopping point to the common
birth, then run the upper cohort forwards from the birth to its
stopping point. This is a continuous two-arm curve in physical space
and in PSC's chart. It has no boundary at the birth. Its chart y
increases along both arms: the lower forward differential is
(V_-+G)dt-dN_-<0, and the upper one is
(V_++G)dt+dN_+>0. Its physical x also increases on both arms.

The preceding coupling is only a representation of the difference of
two already specified current measures. It does not assume common
residual noise, Markov dependence on the state, or a source-mark
independent future. In particular no martingale identity is applied
to the lower arm after reversing time.

At the common birth the physical time along the two-arm curve has a
local minimum. The two one-sided physical velocities are the genuine
prevelocity plus or minus the SAME mark magnitude. These are useful
paired geometric data, but their law is not a new even martingale
when the entire curve is parametrized in its increasing spatial
coordinate.

## PEC4. Relation to whole-graph and PSC complementarity

Under the whole graph, the two ordinary time populations have
opposite separated velocity bands and so are mutually singular on
physical spacetime. Their common-chart absolutely continuous time
components are supported on q=1; the absolutely continuous count
components n_+,n_- are supported on q=0, by PSC. Their common birth
measure obeys

             beta <=(Gamma/eta_*)(1-q)dt dy.        (PEC5)

The pair construction retains all these statements and the exact
cancellation PEC4. It does not make either positive cohort density
absolutely continuous or make a restriction to q=0 normal.

In particular, a source-free interior boundary for J_pair is not a
reason to delete its singular component. The positive y flux may
pass through a critical set while physical-time flux is singular.
The local-minimum birth representation also supplies no unproved
Sard statement for this family of curves. CCV's locality warning
still applies unless the actual velocity/source structure supplies
a further estimate.

## PEC5. Concrete next equation

A possible next action is to use the retained |w| birth density and
the two one-sided martingale laws to estimate the common current's
critical flux, keeping the two exit terms. Such an estimate must be
stronger than the one-cohort cone or the statement that both arms
start at the same point. The present result supplies the exact paired
object to which that estimate would apply.

For comparison, a one-way fixed-velocity emission example can have
SSC's bounded-density birth, singular time occupation and finite BV
cohort current. PEC includes the genuinely paired even source that
that example omits. It still does not prove that paired emission with
an arbitrary actual rough continuation has the required locality.

Supporting versions: PSC direct_partial_spatial_chart_current.md,
ddaf3f6b138e1f3a59ef70a3fd73aac5aa059cdc; SSC
2e89158b8558371a1dbb67d36855fbd4bcf57466; SEB and WSC; and
rank_one_way_partial_coordinate_calibration.md,
50f7ea8e33ab8cccc2d23b20b84b8f11fede1dd5.

## PEC6. Actual short-age concentration, including stopped exits

Let the predictable bracket density of the original velocity be at
most B0. Conditional on the true post-source history of either arm,
its original future is still a martingale. For 0<h<=H, before imposing
the cohort stop, Doob and the position integral give

 E_tau sup_(s<=h)|V_(tau+s)-V_tau|^2 <=4 B0 h,
 E_tau sup_(s<=h)|X_(tau+s)-X_tau-s V_tau|^2 <=4 B0 h^3. (PEC6)

The conditional mean of X_(tau+h) is exactly X_tau+h V_tau. No
conditional independence between the two coupled arms is needed for
these assertions or for their sum/difference bounds. In PEC3's
common prehistory and |w| coupling,

 E[ X_+(tau+h)-X_-(tau+h) | birth data ]=2 h w,
 E[ X_+(tau+h)+X_-(tau+h) | birth data ]=2x0+2h v0,

and the centered second moments of both displayed quantities are
at most C B0 h^3. Each velocity deviation has the corresponding
O(h) second moment. These are statements about the two ORIGINAL
forward laws; the lower current reversal is not used to derive them.

If the retained post-source band has a fixed margin delta0 to its
stopping boundary, the probability of a velocity exit before h is
at most 4B0 h/delta0^2. Retain a fixed initial spatial buffer and take
h below its distance divided by the stopped velocity bound; then
spatial exit cannot occur first. The time buffer is handled similarly.
Thus the actual killed terminal cohort retains mass at least
1-C h. Moreover its centered position first moment differs from the
unrestricted zero value by at most

 (4B0 h^3)^(1/2)(4B0 h/delta0^2)^(1/2)
                                      <=C B0 h^2/delta0.     (PEC7)

This is a useful stopped-face control. The exit measures in PEC4 do
not disappear, even though their lost probability is small.

For a marked source whose conditional positive-mark density is at
most k0, the same actual bound gives a simple finite-scale fan estimate.
For an interval I of length |I| and any e>0,

 P(X_(tau+h) in I | prehistory, retained sign)
       <=k0(|I|/h+2e)+4B0 h/e^2.                   (PEC8)

Indeed if the position error is at most h e, the true mark must place
x0+h(v0+w) inside the h e enlargement of I. Integrate that deterministic
mark set, then use the conditional second-moment estimate for every
actual mark. Choosing e of order h^(1/3) gives
C|I|/h+C h^(1/3), with the fixed density/bracket constants retained.
The same upper bound holds for the killed cohort.

PEC6--8 give quantitative genuine execution of the short-time fan
probe. They do not yield a total-variation overlap or a positive phase
density for a fixed h. A small unbiased second-moment perturbation
alone need not preserve absolute continuity: randomized rounding to
an epsilon grid has conditional mean equal to its input and variance
at most epsilon^2/4, yet sends a diffuse input to a discrete law.
That elementary comparison is not an admissible kinetic example; it
only identifies why the moment bounds cannot replace a source-sensitive
regularity estimate for the actual rough continuation.
