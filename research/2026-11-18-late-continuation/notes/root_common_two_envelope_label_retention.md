# A common two-envelope source law retains its actual low-height color

Date: 2026-11-18 UTC. Author: `/root`.
Identifier: **UFP31**, version 2.
Status: finite-family extension and conditional label-retention lemma;
independent audit requested. No entropy-history sign or target closure.

This uses RAP31 v2, exact blob
`fb217c8fcd68b05fd27c8e870c62a6fc3f8f8e52`, whose complete proof,
conditional passage and receiving-gap consequence were read. The
new point is that a common envelope can choose between two original
fields. A continuous color change and a direct jump color change
have different costs; both are explicitly retained below.

## 1. Precise global input and a common actual center row

Let h_0,h_1 be nonnegative bounded classical fields satisfying
RAP1's GLOBAL derivative and source hypotheses, with common
constants A,lambda,Lambda. Their original even rows may differ.
Let W take values in [0,1] and let alpha>0 satisfy

    h_0(t,y,v)>=W(t,y,v)/alpha,
    h_1(t,y,v)>=[1-W(t,y,v)]/alpha.                     (UFP1)

Assume a uniform SAME-TIME spatial/velocity modulus omega for W
at the phases being compared. A global uniform modulus is a
sufficient stated hypothesis. Local versions require all compared
actual candidate and minimizing phases to stay in its stated
compact, with any exits separately retained.

Use fixed delta,b,T_* and the compatible quadratic Q of RAP2.
Define U_i=inf(h_i+Q), and U=min(U_0,U_1). Put S=max_(0<=t<=T)
|t-T_*|. Use the SAME q_U margin selector as in RAP3, constructed
from the complete velocity second differences of this U.

RAP's construction extends to this finite family: its compact
minimizer set is now a set of triples (i,y,v). Along each finite-
annulus free flight, every active translated h_i branch has the
same directional derivative as U. The original source comparison
is valid for whichever branch is chosen. Minimize its continuous
nonnegative source/curvature cost over the finite union of compact
contact sets. This minimum is lower semicontinuous by exactly the
same subsequence argument. The full continuous-generator, Fatou,
conditional and class-D passages are unchanged. In particular

    E U_tau<=B,        E sum_(s<=tau) G_(Delta C_s)<=C_gap B,
    B=E U_0+(A+C_epsilon)T,
    C_gap=4(Lambda+lambda/2)/lambda,                    (UFP2)

for any bounded honest stop tau<=T. The literal G is computed
using a true active ORIGINAL field and its same-penalty velocity
receiver, as in RAP12--13. One fixed cost-minimizing Borel choice
is used predictably; it is not refitted at a receiving center.

The row q_U is independent of an immutable initial color tag.
One may mix actual q_U laws for the two initial tagged populations;
the same generator identities hold for each. No martingale-problem
uniqueness, common density, or overlap is inferred from having
this common row.

## 2. Low heights determine a unique active color

Fix H>0 and set

    D_H=2 sqrt(2delta H)+2(S+1)sqrt(H/b),
    g=1-2alpha H-omega(D_H).

Assume g>0. If U_0 and U_1 were both at most H at the SAME center,
their true minimizing phases would have Euclidean distance at
most D_H. This follows by adding their two compatible penalty
bounds for velocity and spatial displacement. By UFP1 their W
values would differ by at least 1-2alpha H, contradicting the
modulus. Therefore

    U<H implies exactly one color i has U_i=U.         (UFP3)

The active color is locally constant on the open low-height set
{U<H}, because both U_i are continuous. Multiple minimizing phases
of this same color cause no difficulty.

## 3. A direct low-to-low jump flip pays a true receiving gap

Suppose an actual center mark w changes the active color from i
to 1-i, with U_pre<H and U_post<H. Let (Y,V) be the selected
prejump true minimizer and (Y',V') a postjump true minimizer.
The same-penalty candidate (Y,V+w) and (Y',V') have the SAME new
center and penalties at most H, so their distance is at most D_H.

The postjump field h_(1-i) is at most H. By UFP1 and the modulus,
the original PREJUMP color's value at its literal candidate obeys

    h_i(t,Y,V+w)>=[1-alpha H-omega(D_H)]/alpha.

Consequently its actual nonnegative gap satisfies

    G_w=h_i(t,Y,V+w)+Q_pre-U_post>=g/alpha.             (UFP4)

This is a true receiving value, not a completed spatial contact
point or a mean of contacts. No sender-only truncation is used.

## 4. Honest color-retention bound

Assume the initial immutable tag agrees with the unique active
color and U_0<H. The nonnegative process
`U_t+(A+C_epsilon)(T-t)` is a supermartingale by RAP's conditional
source inequality. Its initial expectation is B. The supermartingale
maximal inequality therefore gives
`P(sup_(s<=T)U_s>=H)<=B/H`, including a supremum attained only at a
left limit. No first-hit-attainment assumption is needed.

On the complementary event the compact cadlag phase range, including
all left limits, lies in {U<H}. The active-color map is locally
constant there, so it can change only at a physical jump. Each
direct low-to-low flip costs at least g/alpha in the positive realized
gap sum. Using the FULL gap budget through T, Markov's inequality gives

    P(high height or an active-color flip by T)
                   <=B/H+(alpha C_gap/g)B.             (UFP5)

An initial bad-tag/high-height mass, or a separately imposed true
source/center exit, must be added with its ACTUAL probability.
Neither is silently discarded. Counting multiple flips only
strengthens the positive-gap estimate.

For example, take H=theta/alpha with fixed 0<theta<1/2, and choose
the metric parameters at the fixed classical stage so that
omega(D_H)<=1-2theta-g_0 for some fixed g_0>0. Then UFP5 is
`C alpha B`, with structural/declared constants. This parameter
choice uses the given modulus; no uniform unknown Holder modulus
of the original target is assumed or proved.

On the live event the selected original field has the immutable
color and h_i<=U. Its own W error is therefore at most alpha U.
Any transfer from that actual minimizing phase to the CENTER W
also retains its explicit omega(D_H) geometric error. The source
budget alone does not make that modulus term small at arbitrary
metric parameters.

## 5. What this adds and what remains

The construction removes the assertion that two separate proximal
policies MUST have different center rows: a union envelope gives
one common admissible row, at the price of tracking its actual
color and paying both high-height exits and direct jump flips.
It retains the same original true-source and full-gap information.

This is a conditional auxiliary route, with the input classical
source, modulus and localization stated explicitly. It does not
establish simultaneous communication of the tagged populations,
positive phase-density overlap, the PES/CRV history covariance
sign, or the unrestricted Holder estimate. A valid next use must
apply the common law with its genuine tag-error budget, rather
than replace its two physical histories by an independent bridge.

Version 1, blob `1f0c20074ade73e1e869712c181b5af0c9413e81`, is
preserved in `../versions/root_common_two_envelope_label_retention_v1.md`.
Version 2 uses the nonnegative-supermartingale maximal event to
cover left-limit high values without an exit-time convention.
