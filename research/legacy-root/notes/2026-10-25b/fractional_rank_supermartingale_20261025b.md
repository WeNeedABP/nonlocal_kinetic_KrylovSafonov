# A moment-free fractional rank-crossing supermartingale

Date: 2026-10-25. Author: `/root/rank_spread`.
Status: complete auxiliary candidate; author checked, independent review requested.
This is a fixed-population theorem. It does not pay the membership flux of
spatially reselected populations, and does not prove the target estimate.

## FRS1. Scope and statement

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, and beta in (0,1). Choose a
sufficiently large structural integer N so that the many-copy inverse-spread
barrier MFS holds at exponent beta. Consider an existing nonexplosive joint
kinetic process (X_i,V_i), i=1,...,N, with X_i'=V_i and only single-block
velocity jumps. The block-i predictable kernel is even in its increment and
lies between lambda |w|^(-d-sigma) and Lambda |w|^(-d-sigma). It may depend
on all particles and their past. There is no continuous velocity martingale
part or additional drift. The usual bounded smooth test Dynkin formulas are
assumed; no new martingale-problem existence result is asserted.

Write

    U_i=V_i-N^(-1)sum_j V_j,
    R_epsilon=(epsilon^2+sum_i |U_i|^2)^(1/2),
    R=(sum_i |U_i|^2)^(1/2).

For a unit spatial direction e, let eta_delta be a nonnegative smooth even
probability density on the line, and let

    S_delta(z)=2 integral_(-infinity)^z eta_delta(y)dy-1.

For every deterministic t_*>0 and every stopping time tau with
t_*<=tau<=T, the following bound holds uniformly in delta and in the
initial law:

    E integral_(t_*)^tau sum_(i<j)
       eta_delta((X_i-X_j) dot e)
       |(V_i-V_j) dot e|^2 / R^(beta+1) dt
       <= C t_*^(-beta/sigma).                         (FRS1.1)

The integrand is assigned zero when R=0; that set has zero dt x P measure
at positive times by MFS. C depends only on d,sigma,lambda,Lambda,beta,N.
In particular no velocity moments or independence of the copies are needed.
One common additional stopping is permitted without a terminal inverse-
moment hypothesis. The starting time t_* is deterministic; no inverse moment
at an arbitrary starting stopping time is being inferred.

This extends the mechanism of NMR2 to a fractional normalization below its
critical exponent. NMR2 has the stronger denominator R^2, but pays its
generator through independent auxiliary inverse-spread moments. FRS replaces
that expectation estimate by a pointwise collision supersolution, at the
explicit cost beta<1.

## FRS2. Absolute jump estimate for an arbitrary linear angular factor

Let P remove the block average, let a_N=sqrt(1-1/N), and fix a linear form
ell on the centered velocity subspace, of Euclidean operator norm at most L.
Set

    h_epsilon(U)=ell(U) / R_epsilon^(beta+1).

For every single-block even stable generator, at every U and epsilon>0,

    |L_i h_epsilon(U)|
       <= C_(d,sigma,beta) Lambda L
                         R_epsilon^(-beta-sigma).       (FRS2.1)

Here ell is held fixed during the velocity jump. This is allowed even when
ell depends on the current positions, since positions do not jump.

Proof. A block jump changes U by q=P e_i w, of length a_N|w|. The bound
|h_epsilon(U)|<=L R_epsilon^(-beta) is immediate. Direct differentiation
gives |D^2 h_epsilon(U)|<=C_beta L R_epsilon^(-beta-2).
The radius is one-Lipschitz. On |q|<=R_epsilon/4 the full segment has
radius at least 3R_epsilon/4, so the absolute centered difference is at
most C_beta L R_epsilon^(-beta-2)|q|^2. Its stable integral is at most
C Lambda L R_epsilon^(-beta-sigma), using sigma<2.

For the middle range R_epsilon/4<=|q|<=4R_epsilon put
t=|q|/R_epsilon and b=|U|/R_epsilon in [0,1]. The triangle inequality
and the nonnegative epsilon term give

    R_epsilon(U+/-q)>=||q|-|U||=R_epsilon |t-b|.

Thus the absolute centered difference is at most

    2 L R_epsilon^(-beta) (|t-b|^(-beta)+1).

The radial weight t^(-1-sigma) is bounded on [1/4,4], and
sup_(b in [0,1]) integral_(1/4)^4 |t-b|^(-beta)dt is finite because
beta<1. This pays the possible one-block collapse without an assumption
on the spread of the other blocks. Angular integration is finite.

For |q|>=4R_epsilon, both new radii are at least 3|q|/4. The absolute
centered difference is bounded by C L R_epsilon^(-beta), whose stable
tail integral has the claimed size. Combining the ranges and the one-half
factor in the even centered representation proves FRS2.1. The factors
a_N^sigma are bounded above by one; all bounds are uniform for N>=2.

## FRS3. A nonnegative storage with favorable collision and rank transport

Define the position-dependent centered linear form

    ell_X(U)= -sum_(i<j) S_delta((X_i-X_j) dot e)
                                      (U_i-U_j) dot e,
    H_epsilon(X,V)=ell_X(U)/R_epsilon^(beta+1),
    Y_epsilon(V)=R_epsilon^(-beta).

Since |S_delta|<=1, one may use L_N=(N-1)sqrt(N) as a uniform bound
for the Euclidean operator norm of ell_X. Therefore

    |H_epsilon|<=L_N Y_epsilon,
    |sum_i L_i H_epsilon|
       <= C_(d,sigma,beta) Lambda N L_N
                                 R_epsilon^(-beta-sigma). (FRS3.1)

The MFS pointwise estimate is

    sum_i L_i Y_epsilon
       <=-c_M lambda N R_epsilon^(-beta-sigma).       (FRS3.2)

Choose a structural constant

    A>=2 L_N,
    A c_M lambda >=2 C_(d,sigma,beta) Lambda L_N,

and define F_epsilon=A Y_epsilon+H_epsilon. Then

    (A-L_N)Y_epsilon<=F_epsilon<=(A+L_N)Y_epsilon,
    sum_i L_i F_epsilon
       <=-(A c_M lambda N/2)R_epsilon^(-beta-sigma). (FRS3.3)

Its kinetic transport derivative has no velocity-radius derivative and is
exactly

    T F_epsilon=-2 sum_(i<j)
       eta_delta((X_i-X_j) dot e)
       |(V_i-V_j) dot e|^2/R_epsilon^(beta+1).        (FRS3.4)

Thus the full generator is nonpositive, with both the crossing trace and
the inverse-spread dissipation retained on its favorable side. If eta_delta
is additionally chosen as an approximate identity, the formal limit
S_delta->sign records adjacent spatial crossings along e.
No unsmoothed crossing local time is needed for FRS1.1; the uniform
mollified estimate is the asserted result.

## FRS4. Dynkin, positive age, and common stopping

At fixed epsilon and delta, F_epsilon is globally bounded. Its velocity
generator is bounded by a constant depending on epsilon, and its spatial
derivatives are locally bounded. Apply the localized bounded-test Dynkin
formula on [t_*,tau]. The nonnegative terminal storage may be discarded:

    2 E integral_(t_*)^tau sum_(i<j) eta_delta(D_ij)
           |A_ij|^2/R_epsilon^(beta+1) dt
    +(A c_M lambda N/2) E integral_(t_*)^tau
           R_epsilon^(-beta-sigma)dt
       <= E F_epsilon(X(t_*),V(t_*)).               (FRS4.1)

For unbounded eta_delta, localization is removed by Fatou on the two
nonnegative integrals and bounded convergence on the fixed-epsilon
storage. For the usual bounded mollifiers the same argument is direct.
Nonexplosion ensures increasing compact localization exits tend to
infinity; tau is bounded. No moment bound on the terminal storage is
needed because it has the correct sign and is bounded for fixed epsilon.

MFS4 gives, uniformly in epsilon and the initial law,

    E Y_epsilon(V(t_*))<=C t_*^(-beta/sigma).

Hence the right side of FRS4.1 is bounded by the same power times a
structural constant. Let epsilon decrease to zero. Monotone convergence
on the trace and inverse-spread integrals proves FRS1.1 and also

    E integral_(t_*)^tau R^(-beta-sigma)dt
       <= C t_*^(-beta/sigma).                     (FRS4.2)

The latter follows already from MFS; here it is retained jointly with
the crossing charge in one nonnegative storage estimate.

## FRS5. Exact remaining localization obligation

At a coincident pair position the remaining N-2 particles can be far away.
Their velocities may keep R large even if the crossing fiber is nearly
monokinetic. Accordingly FRS1.1 does not dominate unweighted projected
collision density. Replacing the fixed population by the N nearest spatial
ranks adds membership-change terms to F_epsilon; these terms have not
been bounded here.

Moreover beta<1 is essential to FRS2's dimension-uniform radial majorant.
In d=1 the actual middle jump integral can diverge at beta=1 when one
velocity block carries all the spread; increasing N does not remove this
axis-collapse singularity. In d>1 angular integration may allow larger
exponents, but that refinement is not proved here. The theorem provides an actual coupled-kernel
fractional crossing budget, with scope strictly short of projected uniform
integrability or the original Holder estimate.
