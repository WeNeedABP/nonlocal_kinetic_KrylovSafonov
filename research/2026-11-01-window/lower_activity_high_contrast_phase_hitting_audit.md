# Independent audit of high-contrast kinetic phase hitting

Date: 2026-11-02. Auditor: `/root/lower_activity`.
Verdict: **NO_GAP_FOUND** in HPH1--7 and the corrected HPH9 of
`carrier_packing_high_contrast_phase_hitting.md`, exact blob
`5fea664cee729cfc131301766d3d7c718d3d3969`.
The numerical diagnostic HPH8 is not a proof premise.

The separate actual-law existence input is
`root_scalar_kinetic_timechange_existence.md`, blob
`a97a4cd0eb99ea5f9b710562be3512b38f415d86`, independently checked in
`lower_activity_scalar_timechange_existence_audit.md`.

## 1. Angular construction and its signs

I independently reconstructed the zero-source ODE and its matching.
On the small-amplitude interval, the change of variable
`x=-u/lambda^(1/3)` gives exactly HPH3. The matching function satisfies
`F'(x)=exp(x^3/3)/x^2>0`; its unique root tends to a finite positive
number. The left homogeneous coefficient is consequently negative
and of order `lambda^(-1/3)`. Its integral contributes minus infinity,
whereas the rescaled middle interval contributes a bounded amount.
Thus the logarithmic tail mismatch really is negative at sufficiently
large finite contrast. Smoothing at fixed positive lambda preserves
this sign by the stated integrating-factor convergence.

The correction `k=-exp(A) integral_u^infinity exp(-A)/a` is strictly
negative and solves `a k'-u^2 k=1`. Hence `I=integral k<0`, and
`gamma=-Delta_0/I<0`, with no sign reversal. The corrected integral
is zero, so the two logarithmic tail constants agree. The expansion
`h=1/u-gamma/u^2-1/u^4+O(|u|^-5)` gives
`g=log|u|+C+gamma/u+O(|u|^-3)` and the strict local power inequality.

For the transfer to orders below two, compact convergence of the
normalized stable generator is justified by Taylor expansion and
the power tail `e<sigma`. The absolute second-difference integral
in the tails is `O((1+|u|)^(e-sigma))`, uniformly for sigma in a
fixed left neighborhood of two. The transport term is
`e gamma F_e+O(|u|^(e-2))`. Its negative leading term therefore
controls the tails uniformly. This proves the strict inequality for
one fixed smooth feedback a and all sigma sufficiently close to two.
It is not an all-row Pucci inequality.

## 2. Kinetic lift and the actual-law formula

For `r=((1+sigma)|D|)^(1/(1+sigma))`, differentiating `r` shows
`partial_|D| r=r^(-sigma)`. Reflection when D is negative yields
exactly

    A U = r^(e-sigma)
      [a(u)L_sigma F_e+u(e F_e-u F_e')].

Thus `A U<=-c r^(-sigma)S^e<=-c S^(e-sigma)`, where
`S=|Y|+r`. Equal tail constants give continuity across D=0 and
exclude a spatial delta term. Near a transverse crossing the only
singularity is bounded by a constant times
`|D|^(-sigma/(1+sigma))`, which is locally time integrable.

The amplitude defines an actual law by the separately audited causal
time change. In particular `Y/a(D,Y)` is continuous at the joint
origin by its bound `|Y|/lambda`, and near D=0,Y!=0 the amplitude is
identically one. No anticipative feedback or frozen-law substitution
is used.

The times D=0 have zero Lebesgue measure: D is absolutely continuous,
so Y=0 at almost every such time, and the time-changed stable velocity
has a zero set of zero Lebesgue measure. Compensation on countably
many mark annuli then excludes nonzero velocity jumps at D=0.
Consequently all zeros of D on a stopped compact phase annulus are
transverse. An accumulation would contradict a nonzero one-sided
velocity limit or create a forbidden jump at D=0, so only finitely
many occur.

The current revised Ito passage is sound. Convolve the test only in
D, while keeping the actual current coefficient unchanged. Because
sigma>1,

    (e-2)/(1+sigma)>-1,

the bound for the second Y derivative is integrable in the convolution
variable even at the joint origin. The convolved tests are C2 in Y.
On a compact phase annulus they and their first two Y derivatives
converge uniformly. The generator convergence follows from the local
derivative bound and the e-power tail. Jump martingales converge in
L2: small marks see a uniform local Lipschitz bound in Y and large
marks are paid by `2e<sigma`.

Near each of the finitely many D zeros, the map from time to D is
bi-Lipschitz. Integrability of `|D-z|^(-sigma/(1+sigma))`, uniformly
for small translating z, proves the claimed pathwise L1 convergence
of the transport derivatives. The zero neighborhoods are only a
convergence argument; they are not used as stopping intervals.
This point removes the potential anticipative-localization issue.

If absolute transport variation is localized first, its removal
requires no unsupported expected absolute-variation estimate.
The limiting pathwise drift is nonpositive on the annulus, while
the jump martingale is L2 and U is nonnegative. Fatou after the
localization gives precisely the two supermartingale inequalities
needed below. Equivalently the full stopped identity follows after
the usual localization and the inequalities follow from it.

## 3. Stopping and exact scope

Before annular exit, `A U<=-c R^(e-sigma)`. Therefore stopped Ito
gives the uniform expected exit-time bound, and the nonnegative test
with `U>=c_1 S^e` gives the upper-exit probability bound. Large-jump
overshoots strengthen that bound. Choosing a sufficiently small
nonzero initial phase leaves probability at least one half for each
inner radius.

The inner-before-outer events decrease as the inner radius decreases;
the corresponding exit times increase and have uniformly bounded
expectations. On their intersection the limit time is finite, D is
zero there, and the velocity left limit is zero. The already proved
absence of a nonzero jump at D=0 makes the actual velocity zero too.
This is a genuine positive-probability hit of the phase origin.

I flagged one overshoot qualification in HPH9, and it has been
incorporated in the audited blob: a competing polarity potential
must be bounded below on every possible stopped exit state, not just
inside the outer radius. With that qualification its optional-stopping
contradiction, and its nonnegative Gronwall variant, follow.

The result is a single controlled scalar kinetic law. It does not
identify that law with the difference of two independent particles
for one common physical kernel, does not contradict the proved
near-constant pair estimates, and is not a counterexample to the
requested Holder estimate. It does rule out an unrestricted
single-process phase-polarity principle based on a legitimate
diverging supermartingale of the stated type.

## 4. HPH10 regularity addendum

Independently checked HPH10 in source blob
`0b77ba65b4aeb390dd3250f7694f301e17d2cce9`; the preceding core is
unchanged. The profile F_e is globally e-Holder, and its scaling
gives a Y-Holder constant independent of D. The expansion in HPH7
gives `e F_e-u F_e'=O(|u|^(e-1))` in both tails, hence a global
bound. Differentiating r then yields
`|partial_D U|<=C |D|^(e/(1+sigma)-1)` uniformly in Y. Integrating
on each side of zero and using the common trace proves HPH13,
including points on opposite sides. At Y=0 the spatial power is
exact. At D=0 the velocity trace is a nonzero multiple of `|Y|^e`,
so it fails the classical velocity regularity at the origin.
Thus HPH10's Holder and target-scope clarification also passes.
