# The full-height obstacle laws already admit a common state policy

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **CHK35-contact**.
Status: **proved finite-law identification and common killing corollary;
independent audit requested**.

The separate own-height HSC/NHC laws can be realized by ONE policy that
reads the current original phase, together with the ordinary finite
observation/held-control state. No immutable initial color is used by
this policy. The original own-height guards automatically kill every
color-changing velocity edge and keep its ACTUAL original height.
That particular killing event has probability O(alpha), sharper than
the fixed-height guard estimate. All original own-height, full receiving,
natural-clock and TAR resources remain literal.

This identifies a common family; it does not prove that its two spatial
occupation measures overlap. In particular, a common Markov description
does not itself settle the kinetic target.

## 1. Two complete heights and the live selector

Let F_0,F_1 be complete nonnegative original fields on a fixed stage,
each satisfying the HSC source and receiving premises with the same
structural bounds. Suppose globally

    F_0+F_1>=D>2H,                                  (CK1)

where H is the outer original-height guard. Define the deterministic
current selector

    i(t,x,v)=0 if F_0(t,x,v)<=F_1(t,x,v),
             1 otherwise.                          (CK2)

Ties are assigned to zero only to make a total Borel definition. They
cannot occur at a live physical or auxiliary source: if F_i<H, then
the opposite height is at least D-H>H. Therefore

    F_i<H  implies i(t,x,v)=i, uniquely.             (CK3)

For the exact native ZBU fields, use

    D=D_alpha=[2exp(-c_0 alpha)-1]/alpha.            (CK4)

For each fixed H, CK1 holds for all sufficiently small alpha, with the
same complete receiving values and no cutoff substitution. The native
own anchors have F_i=o(1) and the opposite height at least D_alpha-o(1),
so CK2 selects their correct initial tags.

Exact inputs are HSC35
`contact_full_height_stable_obstacle_and_natural_clock.md`,
`0e8249ad3d1424af7cec8284c31d0acd452aa368`, NHC35
`contact_native_full_height_clock_instantiation.md`,
`d99422dbfbe2df3417f760f58a3ba86576e0eabb`, and the original ZBU32
source `13364903477669cc33c67f721b252a011b191c57`.

## 2. One actual policy, including its stopping rule

Fix the deterministic physical mesh, the common source radii, the
finite auxiliary mark cells and observation length. Construct the two
frozen own-height obstacle values S_i exactly as HSC. They are
deterministic Borel functions of their frozen calendar time, position
and initial velocity, with the specified finite-list selectors.

The common rule is the following.

1. At a live physical restart, read CK2 at the CURRENT phase and use
   that height's obstacle and its finite minimizing selector.
2. During an auxiliary excursion, freeze the actual calendar time and
   position. Continue the selected own-height observation policy until
   a contact or its actual original-height/velocity exit. The ordinary
   auxiliary row and observation age are part of the operational state.
3. At a completed contact, resume physical motion only if the same
   inner guards as HSC hold: `|x|,|v|<R` and the selected height is below
   H/2. Between deterministic physical mesh times use the same exact
   constant stable reference.
4. At an actual velocity jump, the common rule kills if its receiver
   changes the selector CK2, or if the actual currently selected
   height/source guard fails. Keep the true receiver and its current
   pre-jump height F_i as the terminal reward. Continuous guard exits
   are kept in the same way.

Rule 4 does NOT add a new killing event to an own HSC law. If a jump
changes the selector from i to j, then `F_j(receiver)<=F_i(receiver)`.
Together with CK1 this implies

    F_i(receiver)>=D/2>H.                          (CK5)

Such a jump is already an actual own-height exit on either an auxiliary
or a physical piece. Its receiver was already retained in HSC. Conversely,
while the own law is live, CK3 says that its immutable own tag equals
the current selector exactly.

A continuous change of CK2 cannot occur before a height exit: it would
pass through a tie, where both heights are at least D/2>H. The original
fields are continuous along continuous phase portions. Thus all possible
live selector changes are actual jump exits, and no additional event is
lost between mesh observations.

It follows inductively, including all within-observation auxiliary
jumps, that the common rule started from the own anchor i has exactly
the SAME law as that own HSC construction up to and including its true
termination. This is an identification of actual finite laws, not a
new post-limit state-kernel assertion.

### Markov scope

The operational construction is a common time-inhomogeneous Markov
family on the ordinary extended state: actual phase, physical/auxiliary
mode, next observation/mesh information, and any held finite action.
The current color is a function of the live phase by CK2. No initial
tag or future information is added to the selector.

Integrating an entire auxiliary excursion produces a common Borel
sub-Markov velocity kernel at each deterministic physical mesh time.
For the unforced NHC construction, these kernels and the constant stable
physical segments give a common phase Markov family at the physical
mesh and in its intervening segments. The detailed paused auxiliary
occupation is retained in the operational extension, rather than
discarded when defining that physical skeleton.

For DAH35, exact `244563e27e9c7ef885fb11d6f86ae4e44527c84d`, the same
identification applies when a bounded physical force is selected by a
common Borel rule of the live restart state. Its held force is included
in the extended state. A pair of prescribed current-color force rules
can be combined using CK2, since it agrees with the own tag before
termination. No arbitrary unregularized feedback SDE is required.

## 3. Literal resource transfer and the sharper flip estimate

Let K_i be the HSC/NHC terminal-height upper budget for the law from
anchor i. All its estimates now concern the corresponding initial
population of this ONE common family. In particular

    E_i F_i(true terminal)<=K_i,                   (CK6)

and the full physical P_(F_i), N_(F_i), original material/collision
action, exact auxiliary height drops and natural stable clock retain
their established bounds. Under DAH, the physical original vertical
gradient and actual bounded-force work retain their bounds as well.
The current own field equals F_i at EVERY preterminal source; the
receiver in CK6 is still F_i even if the terminal selector differs.

Let E_flip be the event that termination is caused by a velocity edge
whose receiver changes CK2. CK5 and CK6 immediately imply

    P_i(E_flip)<=2K_i/D.                            (CK7)

For the native D_alpha and structural K_i this is O(alpha), with H and
the source radius fixed. This estimate is not a conditioning or
reweighting of the rare branch. Its full original terminal height is
included before applying Markov's inequality.

The remaining height-guard failure obeys the ordinary HSC estimate
`2K_i/H`; joint source-box failure has its full stable maximal bound
(or DAH's bounded-drift variant). These latter probabilities can be
made structurally small by fixed H and R. CK7 is a sharper estimate
for one included cause of failure and should not be counted twice
when adding total premature probabilities.

No un-killed color cascade is introduced. Such a cascade could retain
the current minimum height while losing the original INITIAL field's
unscaled terminal-height budget on rare switched branches. Keeping
the honest common edge exit avoids that unsupported transfer.

## 4. Full operational receiver comparison and completed geometry

TAR35, `communication_full_exit_height_operational_receivers.md`,
exact `2f43706812ae8805c856dad27914eac436af7321`, applies to each initial
population without change. Its terminal receiving ball is outside the
outer velocity guard, so every counted jump still terminates the entire
law and its actual F_i reward is paid by CK6. Therefore the SAME common
family satisfies the full operational receiving-height estimate and
the native all-subcoupling logarithmic comparison. The two limiting
operational spacetime projections are mutually singular in TAR's
declared weak-limit order.

For unforced NHC, the common operational family has the original
source-even stable bounds, paused kinetic transport and uniformly
bounded expected clock. CTS/NHC therefore still give half-space
spreading and, in d=1 with distinct initial positions, positive-probability
spatial order reversal and same-physical-time spatial meeting after
the true exit probabilities are made sufficiently small. Both
completed paths retain their initial own tag and fixed original height
cap. Under DAH the same statement has its declared sigma<=1 range.

These facts are compatible. A common state policy does not itself
provide a common positive part of the two spacetime occupations, and
spatial meeting at a possibly singular time does not produce such a
part. The missing lower-overlap or paid-receiving-trace theorem remains
exactly the unresolved step.
