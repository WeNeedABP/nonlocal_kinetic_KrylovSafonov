# Inverse residual selection for the full class and a threshold kernel outside HHC

Date: 2026-11-15 UTC. Authors: /root and /root/lag_flux for the
reachable-interval construction; the lag worker supplied the certificate
implementation and the bounded-factor exclusion below.
Abbreviation: **IRC**, version 2.
Status: exact inverse-residual lemma and full-class classical-profile
evaluator, with one explicit coefficient outside HHC. No target
counterexample sequence or unrestricted regularity proof is claimed.

Use FRC version 1, blob `6508ef887a26c8968c6ba816abef4df6be1ad61a`,
and its exact Cauchy normalization c_1=1/pi. The target is d=1,
sigma=1 (s=1/2), with physical ellipticity lambda_0/pi,Lambda_0/pi.
The finite spatial/velocity Fourier function f, with polynomial time
coefficients, is explicit and smooth. Its source is defined from the
chosen row, so no smooth-coefficient evolution or weak-law realization
is required. A bounded MEASURABLE row is sufficient for the exact target.

## 1. Exact finite-band inverse selection

For the fixed complete periodized bands in FRC, put

    A_b(z)=L_b f(z),      T f=partial_t f+v partial_x f,
    c=(lambda_0+Lambda_0)/2,   d=(Lambda_0-lambda_0)/2,
    m(z)=c sum_b A_b(z)=c L_0 f(z),
    r_B(z)=d sum_b |A_b(z)|.                         (IRC1)

As the common sending coefficients q_b range independently in
[lambda_0,Lambda_0], their reachable collision values form EXACTLY
the interval [m-r_B,m+r_B]. Both endpoints are obtained by the
coefficient choices c plus/minus d sign(A_b), and convex interpolation
fills the interval.

Define xi_B=clip((Tf-m)/r_B,-1,1) when r_B>0 and xi_B=0 otherwise.
The measurable bounded row

    q_b(z)=c+d xi_B(z) sign(A_b(z))                  (IRC2)

therefore realizes the pointwise SMALLEST possible absolute source:

    |h_B(z)|=(|Tf(z)-cL_0 f(z)|-r_B(z))_+.           (IRC3)

Here sign(0)=0. The same formula covers d=0 and vanishing A_b by the
stated zero-radius convention. This is one original coefficient row,
not a different row for each color or test direction. It is defined
as a function of the displayed classical profile and the sending
phase, which is permitted when constructing an example.

Since the source is explicitly h_B=Tf-L_q f, f is a classical target
solution even though q_b may have discontinuities. The source remains
bounded and continuous: it is the signed distance to a continuously
varying closed interval. Smoothness of q_b is not needed by this
construction. A fixed B remains in HHC with its stated factor bound.

## 2. The exact reachable interval for ALL even rows

Define the centered increment with its normalization explicit:

    D_w f(z)=[f(t,x,v+w)+f(t,x,v-w)]/2-f(t,x,v),
    nu_0(dw)=(1/pi)|w|^(-2)dw,
    A(z)=int_R |D_w f(z)|nu_0(dw).                 (IRC4)

For every admissible increment-even multiplier q(z,w) in
[lambda_0,Lambda_0],

    L_q f=c L_0 f+int_R(q-c)D_w f nu_0(dw),
    |L_q f-c L_0 f|<=d A.                          (IRC5)

Both endpoint values are attained by c plus/minus d sign(D_w f).
Consequently the FULL-CLASS reachable interval is exactly
[cL_0 f-dA,cL_0 f+dA]. Its scalar clipped selector is

    xi(z)=clip((Tf-cL_0 f)/(dA),-1,1),
    q_*(z,w)=c+d xi(z) sign(D_w f(z)),              (IRC6)

with xi=0 when dA=0. The kernel q_* nu_0 is measurable, even in its
ORIGINAL physical increment, and obeys the same fixed bounds for
EVERY mark. Its exact source is

    h_*(z)=Tf-L_(q_*)f,
    |h_*(z)|=(|Tf-cL_0 f|-dA)_+.                   (IRC7)

This is the pointwise minimum over ALL even measurable rows in the
fixed ellipticity interval, not just over a finite-band ansatz. In
particular every other such row has |Tf-L_q f|>=|h_*| pointwise.
The selector is periodic in w when f is periodic in v, so it can
be evaluated through the full periodization without restricting the
comparison class in IRC5.

All integrals are finite. Near w=0, the centered difference is O(w^2);
the full large tail is integrable because f is bounded. These same
bounds after any base derivative show that A is locally Lipschitz.
Thus h_* is continuous and bounded on the closed equation region,
although q_* can jump along state-dependent mark boundaries. The
function f is itself smooth, so IRC7 is an exact classical solution
with a bounded source. No derivative of q_* is taken.

## 3. The absolute full mark integral is a finite trigonometric problem

Write the finite velocity Fourier expansion at one phase as

    f(t,x,v)=sum_(|m|<=M) F_m(t,x) exp(i pi m v/R).

For theta=pi w/R in [0,pi], let

    D_m(theta)=|m|+2 sum_(k=1)^(|m|-1)(|m|-k)cos(k theta),
    P_z(theta)=sum_(m!=0) F_m(t,x)exp(i pi m v/R) D_m(theta).
                                                               (IRC8)

The function P_z is a REAL cosine polynomial of degree at most M-1.
Its reality follows by pairing conjugate velocity modes after summing
the spatial modes. The squared-geometric-sum identity gives

    D_w f(z)=-2 sin^2(theta/2) P_z(theta).           (IRC9)

The Cauchy periodization from FRC cancels this sine square exactly.
Hence the complete physical formulas are

    L_0 f(z)=-(1/R) int_0^pi P_z(theta)dtheta,
    A(z)=(1/R) int_0^pi |P_z(theta)|dtheta.          (IRC10)

No omitted small-mark ball, receiving-tail cutoff, or lattice symbol
appears in IRC10. Writing P_z=a_0+sum_(k=1)^(M-1)a_k cos(k theta),
an ordinary finite antiderivative is

    a_0 theta+sum_(k=1)^(M-1) a_k sin(k theta)/k.    (IRC11)

Therefore roots can be isolated and signed intervals integrated, or
the following certified subdivision can be used without locating roots
exactly. Bound P on a mark interval using the exact ranges of every
cosine, including any interior extrema. If the bound has one sign,
IRC11 gives its absolute integral directly. Otherwise use

    |int_I P| <= int_I |P| <= |I| sup_I |P|.        (IRC12)

Adaptive bisection and exact outward interval arithmetic then produce
both lower and upper bounds for A. An unresolved root cell enlarges
the enclosure; it does not invalidate it. Multiple roots, endpoints,
and identically zero P are covered by the same rules.

For comparison, fixed complete bands give

    sum_b |L_b f|=(1/R)sum_b |int_(I_b)P_z|<=A.     (IRC13)

Nested band refinement makes this lower approximation nondecreasing
and convergent to A. Uniform convergence on the compact phase region
for a fixed finite f follows from its uniform mark-polynomial derivative
bound. For example, if |partial_theta P_z|<=L uniformly and the largest
theta-cell length is h, then

    0<=A-sum_b|L_b f|<=pi L h/(3R).                 (IRC14)

To see the constant, on a cell of length ell its mean P_bar satisfies
int|P-P_bar| <=(L/ell)int int|u-v|du dv=L ell^2/3.
Sum the cells. Thus a fixed explicit full-class profile can also be
approximated to any requested source tolerance by enough fixed bands;
the number of required bands and its HHC factor bound are not uniform.

## 4. Source sup-norm certification includes the spacetime remainder

For the two-sided global certificate in this section and its code, require
0<L_x(period)<=2. Thus every spatial-period phase has a representative
in the closure of the actual target interval (-1,1). At the endpoint
case L_x(period)=2, continuity of the optimal residual gives the same
essential-supremum bound from interior limits. The preceding inverse
and mark-integral identities do not require this chart restriction.

The implementation uses the same exact Fourier/Bernstein profiles and
integer dyadic backend as FRC. Let N(g) be its maximum Bernstein-level
Fourier coefficient l1 norm, and define

    K(g)=max_j sum_(k,m) (pi |m|/R)|g_(j,k,m)|.

Then A[g](z)<=K(g), by the triangle inequality and the full Cauchy
symbol. The Lipschitz change of A[f] in a base direction is at most
K of the corresponding derivative of f. The same bound applies to
sum_b |L_b f|, with no factor B: sum_b |S_b(m)|=pi |m|/R.

Put B_0=f_t-cL_0 f and B=B_0+v f_x. On |v|<=1, proved Lipschitz
constants for H(z)=(|B(z)|-dA(z))_+ are

    L_t=N(partial_t B_0)+N(f_xt)+d K(f_t),
    L_x=N(partial_x B_0)+N(f_xx)+d K(f_x),
    L_v=N(partial_v B_0)+N(f_x)+N(f_xv)+d K(f_v).    (IRC15)

The first terms retain coefficient cancellation in B_0. Absolute
values and positive parts are 1-Lipschitz, so the bound holds across
their zero sets without a differentiability assertion there.

At each midpoint of a uniform n_t by n_x by n_v grid, let the interval
calculations provide bounds H_low,H_high. The time grid covers [0,1],
the spatial grid one complete period L_x(period), and the velocity
grid [-1,1]. Then

    max_grid H_low <= ||h_*||_(L_infinity(Q))
       <=max_grid H_high+L_t/(2n_t)
                    +L_x(period)L_x/(2n_x)+L_v/n_v.             (IRC16)

The left inequality also gives a lower bound for the residual norm
of EVERY even admissible q for this same explicit f. H is continuous,
so evaluating it at one grid point is legitimate for the essential
sup norm as well. The upper bound constructs an actual admissible
q_* and source with the claimed norm. The integral tolerance affects
only enclosure width; even when a requested tolerance is not reached,
IRC12 and IRC16 remain rigorous.

The same norm formula with A replaced by sum_b |L_b f| certifies the
finite-band selector IRC2. In either mode the certificate reports the
actual global solution bound, two true interior values and their
distance, and Delta/[(M+H)delta^alpha] as specified by FRC15. A low
source value at one point is not promoted to a global source bound.

## 5. A two-mode selector need not have any bounded Hilbert factorization

The full-class selector does more than leave the factor norm unmeasured.
There is an elementary explicit example for which no finite HHC factor
norm exists, even for an almost-everywhere representation.

Take R=4, lambda_0=1, Lambda_0=3, and the stationary smooth function

    f(v)=-3 cos(pi v/4)+cos(pi v/2).                 (IRC17)

Write phi=pi v/4. On 0<v<1/2, cos(2phi)>0. Its mark polynomial is

    P_v(theta)=b(v)[cos(theta)-r(v)],
    b(v)=2 cos(2phi)>0,
    r(v)=3 cos(phi)/(2 cos(2phi))-1.                (IRC18)

The function r is strictly increasing for v>0 there: its phi derivative
is (3/2)sin(phi)[2cos^2(phi)+1]/cos^2(2phi)>0. Also r(0)=1/2 and
r(1/2)>3/4, using the elementary half-angle values. Hence a nonempty
interior velocity interval is mapped bijectively onto (2/3,3/4).

On this interval L_0 f=(pi/R)b r>0 and
A=(b/R)J(r), where J(r)=int_0^pi|cos(theta)-r|dtheta.
Since J(r)<=2+pi r<2pi r for r>2/3, the scalar in IRC6 saturates
at xi=-1. Formula IRC9 then yields the exact coefficient

    q_*(v,w)=2+sign(cos(pi w/R)-r(v)).              (IRC19)

Restrict the mark coordinate y=cos(pi w/R) to (2/3,3/4). Both changes
of variable v to r and w to y are smooth with nonzero derivative on
smaller closed subintervals. Thus a bounded Hilbert factorization of
q_*, even jointly a.e., would give one for the threshold kernel

    (r,y) -> 1_(y>r)                               (IRC20)

on a nonempty open square. Subtract the constant and divide by two;
this only adds one bounded scalar Hilbert coordinate. Fubini handles
any additional time/space variables in an alleged HHC representation.

Here is a self-contained exclusion of such a factorization. Suppose
1_(y>r)=<b(r),c(y)> a.e., with strongly measurable bounded Hilbert
vectors. Choose ordered shrinking intervals I_n,J_m above the same
interior point, with their scales proportional to 4^(-n), such that
every y in J_m exceeds every r in I_n exactly when n>=m. For example
take rescaled copies of I_n=(4^(-n),(3/2)4^(-n)) and
J_m=(2*4^(-m),(5/2)4^(-m)). Their normalized Bochner averages b_n,c_m
remain bounded, and Fubini gives

    <b_n,c_m>=1_(n>=m).

Extract weakly convergent subsequences of both bounded Hilbert
sequences, with limits b,c. For each fixed n, the limit as m tends
to infinity is zero, giving <b,c>=0 after the other subsequence limit.
For each fixed m, the limit as n tends to infinity is one, giving
<b,c>=1 in the reverse order. This is a contradiction. Weak sequential
compactness here also has the elementary orthonormal-coordinate diagonal
proof in a separable Hilbert space. Averaging the intervals is what
makes the argument immune to jointly null modifications.

Therefore IRC19, and hence this exact full inverse selector, has NO
bounded HHC factorization. This statement does not depend on the size
of a finite Fourier truncation: f has only two velocity frequencies.
The coefficient remains in the original fixed ellipticity class.

This is a coefficient-class example, not a failure of Holder regularity.
The displayed f is smooth and has a perfectly finite source. It shows
that the full inverse evaluator is not inadvertently confined to the
already proved bounded-factor class.

## 6. Implementation and exact calibration

Code: `../code/lag_full_cauchy_inverse_residual_certificate.py`, using
the frozen FRC backend `lag_full_cauchy_fourier_residual_certificate.py`,
blob `f82b53607d2d8549cc31904563852b8c3db4ddef`.

Its self-test checks constant-sign and sign-changing absolute cosine
integrals, including the non-dyadic root of cos(theta)-1/2, the full
Cauchy normalization, and an independent exact two-mode formula.
The results are in
`../results/lag_full_cauchy_inverse_certificate_self_test.json`.

The complete profile definitions and certificates are

    ../results/lag_cauchy_full_inverse_profile_input.json
    ../results/lag_cauchy_full_inverse_profile_certificate.json
    ../results/lag_cauchy_one_band_inverse_profile_input.json
    ../results/lag_cauchy_one_band_inverse_profile_certificate.json.

They both use IRC17, with a 256-point velocity grid and the full
physical source-domain remainder. At v=0 the full-class selector has

    A(0)=sqrt(3)/2+pi/12,
    |h_*(0)|=5pi/12-sqrt(3)/2,

while a single complete band has minimal source pi/4. This is a real
pointwise improvement from the state-dependent mark selection.

The GLOBAL minimum source norm is nevertheless the same in this
calibration:

    ||h_*||_(L_infinity(Q))=3pi/(4sqrt(2)).          (IRC21)

Indeed A>=|L_0 f|, so IRC7 with Tf=0 gives |h_*|<=lambda_0|L_0 f|.
On |v|<=1, L_0 f=(pi/4)[3cos(phi)-2cos(2phi)] is positive and
increasing with |v|. At the endpoint |v|=1, cos(2phi)=0 and P has
one sign, so equality holds in the limiting supremum. This proves
IRC21. The fixed one-band selector has |h_B|=|L_0 f| throughout.

Both rigorous grid certificates enclose the exact value by

    1.66154650062987755795177
       <= ||h_*|| <= 1.71214749975655639852686.

The global norm did not improve just because the central value improved.
The new substantive deliverables are the exact full-class reachable
interval, the complete mark integral certificate, and the proof that
its moving-threshold selector can leave HHC. The next research use
is to extract or construct a finite smooth f whose GLOBAL normalized
oscillation survives the certified minimum-source cost, and test a
sequence against the exact every-exponent criterion FRC16.

Version note: v1, blob `a429a0221b5ae26490d9399a3ad7678a2b86e564`,
is preserved as `../versions/lag_inverse_residual_selector_v1.md`; its
code, blob `7a8d51a304e559c44a745b9d0dd59885523eff07`, is preserved
as `../versions/lag_full_cauchy_inverse_residual_certificate_v1.py`.
The independent reviewer identified that a whole-period grid gives
the claimed LOWER target-source bound only if its spatial phases are
represented in the target chart. Version 2 imposes 0<L_x<=2 in
Section 4 and in the inverse code. The upper bound was unaffected,
and every saved calibration already has L_x=1. The underlying full-
class selector and the Hilbert-factor exclusion are unchanged.

