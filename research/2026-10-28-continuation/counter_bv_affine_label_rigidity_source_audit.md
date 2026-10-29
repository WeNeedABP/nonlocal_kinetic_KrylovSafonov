# Independent audit of BV affine phase rigidity

Date: 2026-10-28. Auditor: /root/source_geometry.
Source: `counter_bv_affine_label_rigidity.md`, reviewed Git blob
`b889c8bffeade7d706db8047c1822f96f17055a8`.
Verdict: **NO_GAP_FOUND** in MBC1--5.

## 1. The BV substitute for Lusin-N is valid

For a canonical cadlag BV function y and an open interval Q,
diam y(Q)<=|Dy|(Q). A null Borel time set E can be covered by an
open O with |Dy|(O) arbitrarily close to |Dy|(E); its two endpoint
images are irrelevant. The countably many component intervals of O
therefore cover y(E) by intervals of total length at most |Dy|(O).
Because E is time-null, |Dy|(E)=|D^s y|(E). This proves MBC2.2
as an outer-measure assertion, including singular continuous variation.

Any level strictly between the two endpoint values and not attained
by a cadlag path lies in a jump interval, apart from a countable set of
jump endpoint values. To check this, use the first time the path reaches
or passes the level; if that time is continuous the level is attained,
and otherwise the left and right values straddle it. The sum of all
jump interval lengths is bounded by the singular variation. Combining
this skipped-level cost with the null-exception-image cost proves the
factor 2 in MBC2.1. The proof never assumes the full BV Lusin-N property.

## 2. The singular variation budget is uniform over the path tubes

X is continuous and AC. Hence the BV product rule is

    D(a.X+c)=a.V dt+X.Da+Dc.

There is no cross-jump term. On |X|<=R, the singular part is bounded
in total variation by R|D^s a|+|D^s c|, exactly as stated. The AC
variation of a,c, however large, is not included in this exceptional
image budget and need not be controlled there.

## 3. A suitable time and common image interval exist

If a=0 a.e. in a time box, the representation is a deterministic
time-only label there. At every deterministic time both tagged laws
have positive mass in the spatial box, by the already audited TFS
support theorem. Integrating the wrong-tag mass gives the immediate
contradiction claimed in MBC4.

Otherwise {a!=0} has positive time measure. Almost every point of that
set has finite derivatives of a,c and zero Lebesgue density of their
singular variation measure. Thus a time s satisfying all displayed
requirements exists. The equation choosing v_* is solvable because
a(s)!=0. Differentiability at that ONE point gives the endpoint
gap h+o(h); continuity of derivatives on the segment is unnecessary.

Local boundedness of a gives one fixed velocity tolerance and a
spatial tolerance proportional to h for which endpoint phase errors
are at most h/16. Full phase support supplies positive initial-box
mass under each tag. The conditional stable increment estimate gives
positive tube probability under both tags for small h. The resulting
phase images have endpoint intervals containing the same J_h of
length at least h/2, while spatial paths stay in one fixed ball.
No probability lower bound uniform in h is required.

## 4. The final contradiction does not condition the source law

The dt-times-law label identity holds along almost every retained
path by Fubini. The positive probability of each tube permits one
such path of each tag. Applying the deterministic BV image estimate
to these paths gives two wrong-label subsets of J_h with total
length at most 4(R+1)nu([s,s+h]). They partition J_h because g is
binary. This contradicts |J_h|>=h/2 and nu([s,s+h])=o(h).

No compensator is asserted after conditioning on a future staying
event. Source estimates are used first under the actual laws; the
remaining selection is purely deterministic. The proof covers vector
directions a(t), including zeros, rotations, singular continuous
variation and jumps, in every dimension.

## 5. Retained limitation

The conclusion excludes a local representation by one deterministic
BV affine phase and an arbitrary Borel scalar classifier. It does not
assert that a general Borel spatial label has such a representation,
nor that arbitrary limiting phases retain BV variation. These are
proper scope restrictions, so the unrestricted target remains open.
