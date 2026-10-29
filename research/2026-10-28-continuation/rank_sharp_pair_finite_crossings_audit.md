# Independent audit of finite sharp-pair crossings

CANDIDATE_VERSION: `rank_sharp_pair_finite_crossings.md`, Git blob
`139bace0481dccc02c119bf866fb999184969295`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate complete reading and
reconstruction by `/root/source_geometry`, not the candidate author.
The reviewer read the complete SCL source at main
`334618b78943dc99502a3a640645c4ce9b95ac32`, source blob
`766c76142ace8a00585203303dc942847864ab49`. This audit takes SCL4's
all-coupling clearance bound as an explicit input rather than certifying
the entire preceding sharp-failure construction. It is written
mathematical scrutiny, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: SFC1--SFC4, including accumulation at a
cadlag discontinuity or endpoint, absence of jumps at meetings for the
independent pair, the pathwise Rice formula, stopped small-martingale
exit counts, crossing alternation, and logarithmic count moments. No
conditional crossing-time density, expectation limit in Rice's formula,
or unrestricted Holder conclusion is checked or inferred.

VERDICT: NO_GAP_FOUND under the stated LSP/SCL inputs and actual stable
pair characteristics.

## 1. Phase clearance excludes accumulations of spatial zeros

An infinite zero set of continuous Y on a compact interval has an
accumulation point t*. Since Y is continuous, Y_t*=0. For zeros approaching
from the right, a nonzero W_t* would, by right continuity, give W a fixed
strict sign on a right neighborhood. Y would then be strictly monotone,
which is impossible. Therefore W_t*=0. For zeros approaching from the
left, the same reasoning uses the existing left limit W_(t*-); it must
vanish. Rational times from the relevant side then make both W and Y
arbitrarily small, contradicting positive D. At t*=0 only the right-side
argument is needed, and at T the left-side argument suffices.

The strict tail event P(D<exp(-R))<=C/R implies P(D=0)=0 by decreasing
events as R tends to infinity. Thus SFC1's finite-zero conclusion holds
under every path coupling covered by SCL4. It does not require the
relative velocity to be continuous at all times.

## 2. Independence makes all interior meetings transverse

For the independent conditional-tag pair, the product filtration preserves
both compensators. Independence and the absence of jumps at deterministic
times imply that the two copies have no simultaneous jumps. Their relative
increment kernel is therefore K_0(w)+K_1(-w), with the claimed stable
upper and lower bounds.

Mutual singularity of the two spatial marginals at almost every deterministic
time makes P(X_t^0=X_t^1)=0 at those times. The indicator of Y_t=0 is
predictable because Y is continuous and adapted. Multiplying either
large-jump compensator by that indicator gives expected count zero at
meetings. A countable sequence of increment thresholds excludes every
nonzero velocity jump at every meeting, almost surely.

At an interior meeting t*, W is consequently continuous, and rational
right approximation in the clearance definition gives |W_t*|>=D>0.
The integral identity for Y then has a nonzero two-sided derivative there,
so Y changes sign. Each meeting is isolated and transverse.

For the Rice formula, take disjoint small neighborhoods of the finitely
many zeros on which W has constant sign and is bounded away from zero.
Y is absolutely continuous and strictly monotone on each neighborhood,
with an absolutely continuous inverse. The ordinary one-dimensional
change of variables gives one unit of mollifier mass on each such
crossing. On the compact complement, |Y| has a positive minimum, so a
compactly supported mollifier contributes zero for small r. This proves
the stated pathwise limit. It gives no domination for taking expectations.

## 3. The stopped exit-count bound is valid without velocity moments

The compensated small-jump martingale starts at zero and is square
integrable, with bracket bounded in expectation by CT delta^(2-sigma).
The raw sum of jumps larger than delta has finitely many terms on a
compact interval. Its sizes need not be integrable; its COUNT alone has
expectation at most CT delta^(-sigma). Evenness removes the annular
truncation drift, including at orders with infinite first moments.

For successive delta-exit times of M, first stop after K exits and at T.
The square-integrable martingale increments over the resulting stopping
intervals are orthogonal. Thus the sum of their expected squared lengths
is at most E<M>_T. Every completed exit contributes at least delta^2;
the final incomplete interval is nonnegative and may be discarded. Letting
K increase proves delta^2 E N_M<=E<M>_T. Cadlag paths have only finitely
many such exits on a compact interval: otherwise a one-sided accumulation
would contradict a right or left limit. These observations justify both
the stopping argument and its monotone limiting step.

Interlacing the M-exit times with the large-jump times gives open intervals
on which J is constant and M remains in a delta-ball about one fixed
center. W therefore has range diameter at most 2delta there. On D>=4delta,
each crossing has |W|>=4delta. Consecutive transverse crossings of a real
continuous function have opposite directions. Two crossings in the same
open partition interval would therefore require two W values separated
by at least 8delta, which is impossible. Partition boundary crossings
add at most one per boundary. The candidate's bound

    N 1_(D>=4delta) <= 2(N_M+N_J)+3

is therefore valid with room for endpoint conventions. No measurability
or adaptedness of the global event D>=4delta is needed for this pathwise
inequality or the subsequent unconditional expectation estimate.

## 4. The tail and its limitation have the correct quantifiers

Splitting on D<4delta and applying Markov's inequality to the truncated
count gives C/R+C(1+T exp(sigma R))/n when 4delta=exp(-R), with fixed
factors absorbed in C. Choosing R=log(n)/(2sigma) gives the stated
C/log(n)+C n^(-1/2) tail. Integrating the resulting tail of
log(2+N) proves finite qth moments precisely for 0<q<1 by this estimate.

The argument supplies neither finite E N nor absolute continuity of a
crossing-time distribution conditioned on one path. Finite transverse
crossings are compatible with singular conditional time laws, as the
previously saved free translation diagnostic demonstrates. The new result
does remove accumulation and nontransversality for the sharp limiting
family; the stable-specific conditional time trace remains unpaid.

No correction to the frozen candidate was required.
