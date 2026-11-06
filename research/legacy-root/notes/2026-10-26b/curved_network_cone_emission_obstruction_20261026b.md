# A singular curved network with all-cone emission and projection bounds

Date: 2026-10-26. Author: `/root/entropy_flux`.
Status: auxiliary geometric counterexample, self-checked. It is NOT an
original stable-kernel process or a counterexample to the target.

The purpose is precise: the cone-emission conclusions of
`original_renewal_cone_emission_20261026b.md`, even supplemented by
fixed-moving-projection strip bounds and isotropic Fourier decay, do
not alone force absolute continuity or two-population overlap. The
original increment-even jump mechanism must supply another ingredient.

Post-construction reconciliation: the complete historical
`terminal_velocity_barrier.md` (46ebd30b42b974c06cb65a1b933ec09c62d2e3bf)
was subsequently read. TVB4 already excludes countable deterministic
absolutely continuous curve networks for actual original processes;
TVB6 proves a quantitative tube estimate about any deterministic Borel
moving center. Thus the present network is excluded by an EXISTING
stronger original-law theorem. Its scope is only the weaker geometric
interfaces explicitly named above; it does not identify an additional
unresolved obstacle for TVB4 itself.

## CNO1. The singular carrying measure

Fix c=1/16. Enumerate rational pairs (a_k,b_k) in [-3,3] x [-4,4],
without repetitions. In D=(0,2) x (-4,4), put

    G_k = {(t, b_k+a_k t+c t^2): 0<t<2} intersect D,
    E = union_k G_k,
    nu(A)=sum_k 2^(-k) int_0^2
       1_D(t,b_k+a_k t+c t^2)1_A(t,b_k+a_k t+c t^2)dt.

This is a finite nonzero measure carried by a planar Lebesgue-null set.
Distinct curves intersect at most once, since their quadratic terms
cancel. The countable set of all intersections has nu-measure zero.
Thus nu has a unique tangent (1,a_k+2ct) at nu-almost every point.
The corresponding phase lift with velocity equal to this slope is
monokinetic. With the repository's backward convention, negate the
velocity; all conclusions are unchanged.

Every time-parametrized curve which consists of countably many pieces
of the G_k has occupation absolutely continuous with respect to nu.
Indeed nu(A)=0 makes the time length of A on EVERY G_k zero, because
every coefficient 2^(-k) is strictly positive.

## CNO2. Full-length emission with any prescribed initial velocity

Take a birth (t_0,x_0) in [1/4,3/4] x [-1,1], any initial slope
u in [-1,1], and a cone tolerance 0<a<1/4. There is a number
ell=ell(a)>0, independent of the birth and u, and a curve x(t),
t_0<=t<=t_0+ell, such that

    x(t_0)=x_0,
    x(t) belongs to E for every t>t_0,
    x'(t_0+)=u,
    |x'(t)-u|<a wherever the derivative exists.

Its right-continuous velocity is cadlag, has finite total variation,
and tends to u at the birth. This is stronger than a positive-probability
cone-survival assertion, but only for the constructed geometric paths.

Here is an explicit measurable construction. Choose ell small enough
that 2c ell<a/8 and ell<1/8. Write d_n=ell 2^(-n), n>=1. Select rational
times tau_n in (t_0+d_n,t_0+9d_n/8). These intervals are ordered and
tau_n decreases to t_0. Select rational xi_n with

    |xi_n-[x_0+u(tau_n-t_0)+c(tau_n-t_0)^2]|
                                      <a ell 2^(-2n)/100.

Selecting the first admissible rational in a fixed enumeration makes
each selection Borel in the birth and u.

For tau_(n+1)<=t<=tau_n, let x(t) be the unique quadratic
c t^2+A_n t+B_n through the two selected vertices. Since c, the times,
and the vertices are rational, A_n and B_n are rational. For the exact
comparison parabola through the birth, the linear and constant
coefficients are

    A_*=u-2ct_0,   B_*=x_0-u t_0+c t_0^2.

The time gap is at least (7/16)d_n, so the two vertex errors give

    |A_n-A_*| <= C a 2^(-n)/100,
    |B_n-B_*| <= C a 2^(-n)/100,

with an absolute C<10 for the displayed numerical choices. In
particular all (A_n,B_n) lie strictly inside the enumerated parameter
box. The velocity on this segment is 2ct+A_n. It converges to u as
t decreases to t_0 and stays within a/4 of u. Extend the n=1 parabola
from tau_1 through t_0+ell. It has the same velocity bound (with room
to spare), and the entire curve remains in D.

At a joining time use the velocity of the following segment. The jump
sizes are bounded by C a 2^(-n), hence their sum is finite. The
continuous velocity variation is 2c ell. This proves the asserted
cadlag and finite-variation properties. Every positive-time segment
is part of a rational-parameter parabola in E.

Consequently, from every admitted birth base one may sample any
bounded velocity density H in a narrow cone and emit a length-ell
curve with that initial velocity. Every resulting child occupation is
absolutely continuous with respect to the SAME singular nu. Restricting
the birth distribution to any measurable subset does not change this
conclusion. This models the direction and support of the renewal
domination, not its original probabilistic dynamics.

## CNO3. Fixed moving projections still obey a uniform strip estimate

For any real A,B and 0<epsilon<1,

    nu{|x-A t-B|<epsilon} <= C sqrt(epsilon/c).       (CNO3.1)

On one curve the defining polynomial is
c t^2+(a_k-A)t+(b_k-B). A quadratic with positive leading coefficient
c spends time at most C sqrt(epsilon/c) in the interval
(-epsilon,epsilon). This follows by completing the square; if the
vertex lies outside that interval, the two component lengths are
maximized as the vertex approaches one of its endpoints. Restricting
to D only decreases the time. Sum the bound using sum 2^(-k)=1.
Also nu{|t-t_*|<epsilon}<=2epsilon.

Thus a uniform fixed-linear-moving-frame occupation modulus is
compatible with this singular measure. The estimate is about tubes
around fixed affine lines, not arbitrary small-area sets.

The Fourier transform also satisfies

    |nu_hat(omega,xi)| <= C(1+|omega|+|xi|)^(-1/2).   (CNO3.2)

For each k, the integration set in t has at most two intervals and
the phase is omega t+xi(b_k+a_k t+c t^2). If |omega| is sufficiently
large compared with |xi|, its first derivative has constant sign and
magnitude >=|omega|/2; elementary integration by parts bounds the
integral by C/|omega|. Otherwise |xi| is comparable to the frequency
size and the nonzero constant second derivative 2c xi gives the
usual quadratic oscillatory-integral bound C|xi|^(-1/2), obtained
also by scaling the Fresnel integral. Constants are uniform because
|a_k+2ct| is bounded on D. Sum over k. No claim about stronger
multifocus restrictions is made.

## CNO4. Why this does not realize an original kernel

These paths have a planned continuous acceleration 2c and planned
velocity jumps at their joining times. For the displayed rational
construction, every joining time is rational. Such deterministic
velocity drift and a fixed countable jump calendar do not describe
the original increment-even stable generator, whose jump compensator
is absolutely continuous in physical time. The construction does not
supply any lower stable quadratic-variation production, actual Dynkin
identity, bounded PDE source, or original-law color budget.

In particular this example must not be used to refute time-integrated
overlap for actual near-extremal solution populations. It only rules
out completing that proof from the one-way cone-occupation domination,
positive-length persistence, monokinetic singular-part geometry, and
the fixed-projection/Fourier estimates in isolation. An argument using
actual symmetric jump production could still exclude the network.
In fact TVB4 already does, as recorded in the reconciliation paragraph.

