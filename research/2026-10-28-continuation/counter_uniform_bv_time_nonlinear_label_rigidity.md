# Nonlinear spatial labels cannot use a uniformly BV moving scalar frame

Date: 2026-10-28. Author: `/root/counter_new`.
Status: auxiliary rigidity candidate; independent review requested.
This extends MBC beyond affine spatial phases. It is not the arbitrary
Borel spatial-label theorem and is not a resolution of the exact target.

## UBF1. Precise statement

Let `(X,V,I)` be an actual conservative limiting law of the LSP class:
`X'=V`, V cadlag, no continuous velocity martingale part, zero symmetric
truncation drift, and an actual predictable even jump compensator with
fixed positive stable lower and upper bounds. The binary initial tag I
has both probabilities positive. Assume the tagged full-support property
TFS at positive deterministic times.

Let `O=J x B` be any nonempty product patch with J an open positive-time
interval and B an open connected spatial ball in R^d. Let the real phase
phi have these local properties:

1. On every compact time interval and compact spatial ball inside O,
   its spatial sections are Lipschitz with one finite common constant L.
2. On those sets the map `t -> phi(t,.)` is a cadlag bounded-variation
   path in the supremum norm of continuous functions of x.

The canonical cadlag time representative is part of the hypotheses;
arbitrary modifications at time-null sets are not being allowed. If
g is any Borel map from R to {0,1}, then it is impossible that

    I=g(phi(t,X_t))

for dt times law almost every `(t,omega)` with `(t,X_t)` in O.

Thus a nonlinear repeated-focus scalar frame with these uniform local
spatial Lipschitz and temporal BV bounds cannot maintain an immutable
spatial tag under full actual stable production. This includes singular
continuous time motion and countably many jumps. It imposes no
differentiability in time, no smooth spatial gradient, and no regularity
of g. It does not cover a spatially non-Lipschitz frame or one with
infinite variation in the local spatial supremum norm.

## UBF2. Composition and the singular-image budget

Fix one compact patch and let nu be the total-variation measure of the
supremum-norm BV path. For any AC spatial curve x(t) remaining in that
patch, `y(t)=phi(t,x(t))` is cadlag and BV. Indeed, along every partition,
split each increment into its time change at the later spatial point
and its spatial change at the earlier time. Taking variation gives

    |Dy| <= nu + L |x'(t)|dt

as measures on every interior subinterval. Consequently

    |D^s y| <= nu^s,                                    (UBF2.1)

where the superscript s denotes the part singular with respect to dt.
No Banach-valued Radon--Nikodym derivative is needed; the scalar
variation inequality suffices.

Recall the elementary scalar BV image budget proved in MBC. If y is
canonical cadlag BV on [a,b], g(y)=i for almost every time, and A is an
interval between y(a) and y(b), then

    Leb{z in A:g(z) != i} <=2 |D^s y|([a,b]).            (UBF2.2)

For clarity, attained wrong-label values lie in the image of a
time-null exceptional set. Covering that set by open intervals and
using image diameter at most variation bounds its image outer measure
by the singular variation. Values between the endpoints that are not
attained lie in the union of the scalar jump gaps; their total length
is bounded by the jump variation, also at most singular variation.
This proves (UBF2.2), including both singular continuous and jump parts.

## UBF3. Select one useful time and spatial derivative

If phi(t,.) is constant on B for almost every time in J, the asserted
label becomes a deterministic function of time on this patch. At each
positive deterministic time both tags put positive mass in B by TFS.
The wrong tag therefore has positive patch mass for almost every time,
which contradicts the proposed dt-almost-everywhere identity.

Otherwise, by exhausting the patch by countably many compact time
intervals and smaller connected spatial balls, choose one such compact
patch for which the spatial section is nonconstant on a positive-measure
set of times. For almost every time s its finite variation measure has

    nu([s,s+h]) <= C h        for all sufficiently small h>0,
    nu^s([s,s+h])=o(h),                                  (UBF3.1)

for some finite C depending on s. This is Lebesgue differentiation of
the absolutely continuous and singular parts of nu. Choose s with
(UBF3.1) and a nonconstant Lipschitz spatial section.

A nonconstant Lipschitz function on a connected ball has a
differentiability point x_* with nonzero spatial derivative p: otherwise
its weak gradient vanishes almost everywhere and it is constant.
Choose a finite velocity v_* such that

    p dot v_*=C+4.

For this fixed velocity, spatial differentiability at x_* and the
time-variation bound give, for small h,

    phi(s+h,x_*+h v_*)-phi(s,x_*)
       >= (C+4)h+o(h)-nu([s,s+h]) >=3h.                (UBF3.2)

All points lie in the chosen compact patch after reducing h. The large
but finite choice of v_* is legitimate: actual stable increment bounds
are uniform in the velocity center, and TFS supplies both tags there.

## UBF4. Two actual tubes cross more levels than singular variation can pay

Put `a=phi(s,x_*)`. Choose positive fixed numbers r,eta small enough
that `Lr<1/8` and `L(r+eta)<1/4` (the L=0 case cannot occur for the
selected nonconstant section). For either tag use TFS to restrict the
state at s to

    |X_s-x_*|<r h,       |V_s-v_*|<eta/2.

Each restriction has positive probability. Conditional on the past,
the original stable maximal estimate gives

    P(sup_(s<=t<=s+h)|V_t-V_s|>=eta/2 | F_s)
                  <= C_stable h eta^(-sigma).

For small h the conditional tube probability exceeds one half. Thus
each tag has positive actual mass on paths that remain in the patch
and satisfy `sup|V-v_*|<eta`. Along these paths,

    |X_(s+h)-x_*-h v_*| <=(r+eta)h,
    y(s)<a+h/8,
    y(s+h)>a+11h/4.

Both scalar endpoint pairs therefore bracket the SAME deterministic
interval `A_h=(a+h,a+2h)`, of length h. By the assumed label identity
and pathwise Fubini, almost every retained path of tag i satisfies
g(y(t))=i for almost every time in [s,s+h]. Combining (UBF2.1)--(UBF2.2)
on any such path gives the deterministic bound

    Leb{z in A_h:g(z) != i} <=2 nu^s([s,s+h]).

There exists a retained valid path for each tag because each tube has
positive mass. Every z in A_h is wrong for at least one of the two tags.
Adding the two inequalities yields

    h <=4 nu^s([s,s+h])=o(h),

a contradiction for sufficiently small h. This proves UBF1.

## UBF5. Relation to existing results and the remaining obstruction

MBC is the special case `phi(t,x)=a(t) dot x+c(t)` with locally BV
coefficients: on each spatial compact its supremum-norm variation is
bounded by a fixed multiple of `|Da|+|Dc|`. The locally Lipschitz
spacetime phase theorem LSL is another special case. UBF allows general
nonlinear spatial dependence and genuinely singular BV time motion
together, while using only one spatial Rademacher point.

The result does not classify every Borel spatial tag supplied by LSP.
In particular it says nothing about a candidate carrier map with only
Sobolev spatial regularity, or with no common local time-variation
measure. Those are substantive remaining obligations, not negligible
exceptional-set adjustments.

Sources: `counter_bv_affine_label_rigidity.md` and its independent
source audit; `source_lipschitz_scalar_label_rigidity.md`; NDF2;
the inherited TFS full-support theorem. No external theorem beyond
ordinary scalar BV variation, Rademacher differentiation, and Lebesgue
differentiation is used.
