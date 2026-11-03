# The focal terminal obstruction also admits two deterministic spatial starts

Date: 2026-11-03. Author: `/root/communication2`.
Status: complete auxiliary corollary; independent audit requested.
Abbreviation: FTA. This strengthens the initial-source scope of FTS.
It is not a sharp common-profile construction and does not refute the
target estimate.

## FTA1. Precise statement

Fix `0<sigma<2` and `0<lambda<Lambda`. There are one deterministic
time `T in [1,2]` and one Borel increment-even kinetic row in those
fixed bounds with this property. For every `a in (0,2pi)` there are
two deterministic initial phases

    (X_0,V_0)=(y,0),       (y+a,0),
    0<y<2pi-a,

and compatible conservative kinetic martingale laws such that their
actual spatial values X_T are carried by disjoint Lebesgue-null Borel
sets. The common row and T can be fixed before a is chosen. Only the
starting points and the compatible laws need vary with a.

For a=1 a common spatial translation makes the initial phases
`(0,0)` and `(1,0)`, still under one common translated row and the
same fixed ellipticity bounds. Other fixed separations can place both
starts inside any desired nontrivial bounded spatial interval after
the corresponding common translation and kinetic scaling.

Consequently the elementary premises of two separated deterministic
starts, a common Borel physical row, and the original stable bounds
do not by themselves force positive fixed-time spatial overlap for
ALL compatible martingale laws. In particular any closing overlap
theorem for the research problem must retain its common continuous
classical profile or another substantive additional premise. No common
Markov selection is asserted in this corollary.

## FTA2. Disintegrate the existing real-line laws at their true source

Use RLO1--4, frozen
`26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`, in
`comm_real_line_nonkinetic_occupation_obstruction.md`. It supplies
one periodic Borel even real-line row khat in `[lambda,Lambda]`, two
cadlag martingale laws P_i, common uniform initial Y_0 on `[0,P)`,
`P=2pi`, and disjoint periodic null carriers B_i with zero ordinary-
time occupation of their complements.

As in FTS1, choose one deterministic

    Q in [1/(1+sigma), 2^(1+sigma)/(1+sigma)]

from the common full-measure set of times for which
`P_i(Y_Q in B_i)=1` for both i. Fix

    T=((1+sigma)Q)^(1/(1+sigma)) in [1,2].

There is no fixed deterministic jump at Q. These choices are made
once, before a is selected.

Project each supplied law to its canonical real path space if needed;
its state-row martingale identities survive by conditional expectation.
Take a regular conditional distribution P_i^y given Y_0=y. For
Lebesgue-almost every y in `[0,P)`, it has all of the following:

1. Its true initial value is y, and its paths are conservative and
   cadlag.
2. It solves the SAME khat martingale problem, with the same actual
   stable bounds, zero symmetric-truncation drift and no continuous
   velocity covariance.
3. Its terminal value Y_Q lies in B_i almost surely and has no jump
   at Q.

Here is the version-set justification for item 2. Start with a
countable C2-dense collection of compactly supported smooth tests,
rational deterministic time pairs, and a countable collection of
bounded canonical past cylinder tests. Multiply each original
martingale identity by an arbitrary bounded Borel function of Y_0,
which is measurable initially. Disintegration then gives every such
identity for almost every y, on one common full-measure set. The
uniform stable generator bound in the bounded C2 norm extends the
test class; bounded convergence and the cadlag martingale version
extend deterministic times and past tests in the usual way. The
resulting martingale problem identifies the same jump characteristics.
Alternatively retain the countable localized characteristic tests in
the initial collection. No transition semigroup or strong Markov
property is used.

Items 1 and 3 pass by disintegrating their probability-one path events.
For the absence of a fixed jump at Q this is one fixed event, not a
claim about an uncountable exceptional-time union. Thus there are
Lebesgue-full sets E_i contained in `(0,P)` on which all three items
hold simultaneously.

For any `a in (0,P)`, the set

    E_0 intersect (E_1-a) intersect (0,P-a)

has full Lebesgue measure in `(0,P-a)` and is nonempty. Choose y
there. The two conditional laws P_0^y and P_1^(y+a) have the same
khat row, the desired deterministic distinct initial values, and the
disjoint terminal carriers.

## FTA3. The same physical focal embedding keeps both point sources

Apply the already checked FTS construction to these two conditional
real-line laws, now with deterministic initial physical velocity zero:

    h(t)=T-t,
    q(t)=integral_0^t h(r)^sigma dr,
    V_t=integral_0^t h(r)^(-1)dY_(q(r)),
    X_t=Y_(q(t))-h(t)V_t,                 0<=t<T.

The initial phases are exactly `(y,0)` and `(y+a,0)`. The physical
state row is, for BOTH laws,

    k(t,x,v,w)=khat(x+(T-t)v,(T-t)w),       t<T.

This row depends on Q and T, but not on which admissible y or a was
chosen. It retains the exact fixed ellipticity interval and increment
evenness. FTS4's conditional maximal estimate and its terminal
Borel--Cantelli argument apply under each disintegrated law, because
those laws retain the same actual characteristics. Therefore V has
a finite cadlag terminal value, `X'=V` holds through the terminal
face, and

    X_T=Y_Q in B_i almost surely on branch i.

The same constant-row continuation after T supplies conservative
full-time laws. For a=1, replace X by X-y in BOTH laws. Its common
row becomes `khat(x+y+(T-t)v,(T-t)w)` and its terminal carriers become
`B_i-y`. The initial phases are now exactly `(0,0)` and `(1,0)`.

The complete endpoint justification is FTS,
`comm_focal_terminal_spatial_singularity.md`, frozen
`cfc07cc3f7c3f9502dc48a2ccc82f1123bc5bc0a`. Its Gaussian/smooth initial
density variant is a separate stronger initial-density assertion;
the present proof instead uses regular conditional laws at genuine
point sources. No limiting point-source approximation is being made.

## FTA4. Exactly which normalized premises are still missing

A fair immutable tag can select the two initial point laws. It is
measurable from the initial spatial position, and the whole mixture
has the same common Borel physical row. For any fixed a the initial
phase moment bounds are uniform, and one can choose a bounded smooth
deterministic initial function taking values zero and one at the two
starts. These elementary anchor features are therefore present.

What has NOT been constructed is a common bounded classical kinetic
solution extending that function and remaining close to the immutable
tag, or the complete ancient sharp alpha-modulus/range/source package.
The terminal carriers and the choices of compatible laws do not
produce such a field. No conclusion about all-horizon spatial tag
readability, ordinary-time spatial occupation singularity, or the
original Holder estimate follows from FTA.

In particular RWT/CGT/OLU's common-profile hypotheses cannot be
discarded when seeking their remaining overlap lower bound. FTA only
rules out replacing that work by a universal fixed-time overlap
statement about arbitrary compatible laws from compact point sources.
