# BV moving and rotating scalar phases cannot carry an immutable Borel label

Date: 2026-10-28. Author: /root/counter_new.
Status: complete auxiliary derivation; independent audit requested.
This extends MCL's AC translating frame to arbitrary locally BV affine
spatial phases. It does not suppose that BV functions have the Lusin-N
property; the failure of that property is explicitly paid below.

## MBC1. The exact local theorem

Use MCL1's conservative actual kinetic law in any dimension, with two
positive-probability initial tags, the usual even stable bounds, and
X'=V. Let U be a nonempty open subset of (0,T) times R^d. Let

    a:(0,T)->R^d,   c:(0,T)->R

be deterministic locally BV functions. There is NO Borel g:R->{0,1}
for which

    I=g(a(t).X_t+c(t)) for dt times P-almost every point
                              with (t,X_t) in U.       (MBC1.1)

Thus even singular continuous or jump-containing deterministic changes
of scale, direction, and translation cannot make a one-variable Borel
classifier into a local immutable tag. The vector a may vanish, and no
lower bound on its norm is imposed. Equality of the ellipticity bounds
is allowed. No transformed drift or martingale condition is assumed.

Use the canonical cadlag representatives of a,c on each compact time
interval; changing their values on a time-null set does not affect the
premise. Let

    nu=|D^s a|+|D^s c|

denote their singular variation measure. The proof will use a point s
where nu([s,s+h])/h tends to zero, not a uniform small-BV hypothesis.

## MBC2. What replaces the AC Lusin-N implication

Let y:[s,t]->R be cadlag and of bounded variation, and suppose
g(y(r))=i for Lebesgue-almost every r. If J lies between y(s) and y(t),
then

    Leb{z in J:g(z)!=i} <= 2 |D^s y|([s,t]).           (MBC2.1)

Endpoint values and the choice of open or closed J do not matter to
this Lebesgue-measure assertion. Here is a direct proof of both debts.

First, if E is a time-null Borel set, then

    Leb^*(y(E)) <= |D^s y|([s,t]).                     (MBC2.2)

Indeed cover E, except for the two endpoints, by an open set O in
(s,t). On each component interval Q of O,
diam y(Q)<=|Dy|(Q). Covering y(E) by the corresponding intervals in
the target yields Leb^*(y(E))<=|Dy|(O). Outer regularity permits O
with |Dy|(O) arbitrarily close to |Dy|(E); since E is Lebesgue-null,
this equals |D^s y|(E). The two endpoint images are null. The weaker
displayed bound follows. This is a bound on outer measure, so no
unstated measurability of an arbitrary image is needed.

Second, apart from countably many jump endpoint values, every level
between y(s) and y(t) that is omitted from y([s,t]) is straddled by a
jump. For example when y(s)<z<y(t), take the first crossing of level z;
cadlag paths with left limits either attain z or cross it by a jump.
The omitted levels are therefore covered by the intervals between
y(r-) and y(r), over the countably many jump times. Consequently

    Leb^*(J minus y([s,t])) <= sum_r |Delta y(r)|
                                      <= |D^s y|([s,t]). (MBC2.3)

Put E={r:g(y(r))!=i}, a null set. Every wrong-label value in J that
is attained belongs to y(E), and all remaining values are paid by
(MBC2.3). This proves (MBC2.1). Singular continuous variation pays
the null-time image; jump variation also pays skipped values.

## MBC3. The singular coordinate variation is uniformly controlled

On a path segment that stays in |X|<=R, set

    y(r)=a(r).X_r+c(r).

The path X is continuous and absolutely continuous, so BV integration
by parts gives

    Dy = a.V dr + X.Da + Dc.

There is no cross-jump term. In particular

    |D^s y|([s,s+h])
       <= R |D^s a|([s,s+h])+|D^s c|([s,s+h])
       <= (R+1)nu([s,s+h]).                            (MBC3.1)

This bound is deterministic and uniform over all paths in the tube;
large or rapidly varying absolutely continuous derivatives of a,c
do not enter it.

## MBC4. Choose one regular time and cross one common interval

Take a spacetime box (s_-,s_+) times B whose closure lies in U. If
a=0 for almost every time in this interval, (MBC1.1) reduces there to
I=g(c(t)). At each such time the opposite tagged law has positive mass
in B by TFS1.2. Integrating this strictly positive measurable function
of time contradicts (MBC1.1).

Otherwise choose s in (s_-,s_+) where a(s)!=0 and all the following
hold: a,c are differentiable with finite derivatives, they equal their
canonical representatives, and

    nu([s,s+h])=o(h) as h decreases to zero.             (MBC4.1)

These are almost-everywhere properties of locally BV functions and a
singular finite measure, so such a point exists in the positive-measure
set where a!=0. Fix x_* inside B. Choose a finite v_* such that

    a'(s).x_* + a(s).v_* + c'(s) = 1.                  (MBC4.2)

This is possible because a(s)!=0. Along the ballistic segment
q(r)=x_*+(r-s)v_*, ordinary differentiability of a,c at s gives

    a(s+h).q(s+h)+c(s+h)
             - [a(s).x_*+c(s)] = h+o(h).              (MBC4.3)

For small h the segment stays inside the box. Coefficients a are bounded
near s; choose a fixed small velocity tolerance and an initial spatial
tolerance eta h so that every retained actual tube has endpoint phase
errors less than h/16. The usual estimate is

    |a(r).(X_r-q(r))|
              <= sup|a| [initial spatial error+h velocity error].

Thus all retained paths, under either tag, have endpoint phase values
enclosing the SAME deterministic interval J_h of length at least h/2.
The initial velocity box and the increment tolerance can each be half
of the stated total velocity tolerance. TFS full phase support and the
conditional stable-upper-bound tube estimate MCL3 give positive
probability for this tube under each tagged law, for all small enough h.
Its spatial radius is bounded by one fixed R, independent of h.

For almost every retained path of tag i, the local label identity holds
for almost every time in the segment. MBC2 and MBC3 therefore imply
the deterministic bound

    Leb{z in J_h:g(z)!=i}
                <= 2(R+1)nu([s,s+h]).                 (MBC4.4)

Positive probability suffices to select such a path; no probability
lower bound uniform in h is needed. Apply (MBC4.4) for i=0 and i=1.
The two wrong-label sets partition J_h, so

    h/2 <= |J_h| <= 4(R+1)nu([s,s+h])=o(h),

a contradiction. This proves MBC1.

## MBC5. Consequence and limitation

The MCL moving-frame theorem survives deterministic singular BV resets
because their variation has density zero at almost every time, and the
two tags must cross the same interval near one such time. MNC4 alone
would not give this conclusion: it supplies time-erased AC, whereas
MBC2 controls the additional null-time image and jump-gap costs.

An arbitrary Borel spatial label need not have even one local
representation of the form (MBC1.1). Nor is a BV bound retained under
uncontrolled limits of moving phases. These remain separate premises;
the unrestricted Borel-label and Holder questions are not resolved.

Dependencies: MCL1/MCL3 actual hypotheses, tagged TFS1.2 full phase
support, and its elementary conditional velocity-tube proof. All BV
image and singular-variation arguments needed for this extension are
given above; no unqualified BV chain rule for a Borel classifier is used.
