# Geometric shell bias and a ceiling on strong projected occupation powers

Date: 2026-10-25. Author: `/root/phase_selection`.
Status: complete auxiliary candidate, author checked; independent review
requested. This does NOT refute projected uniform integrability, a small
L^(1+epsilon) occupation estimate, or the target backward Holder theorem.
It does show that sufficiently large integer-replica critical L^N
endpoints can be too strong for the full kernel class.

The baseline `invariant_measure_probe.md`, pinned Git blob
`f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676`, proves existence, smoothness,
uniqueness, and non-Haar bias for the finite-shell circle generators
used below. Its old induction selected increasingly separated frequencies
without a rate. The new Poisson-corrector argument permits one FIXED
geometric ratio, uniformly in the number of shells, and gives the
quantitative spatial/time scales needed for the focus construction.

## GSF1. A fixed microscopic corrector

Fix 0<sigma<2 and 0<lambda<Lambda. Put

    a0=(lambda+Lambda)/2, epsilon=(Lambda-lambda)/2,
    L0 phi(v)=PV integral [phi(v+w)-phi(v)]|w|^(-1-sigma)dw,
    Ln phi(v)=integral_(1/n<=|w|<2/n)
                              [phi(v+w)-phi(v)]|w|^(-1-sigma)dw,
    M=a0 L0+epsilon cos(v)L1,
    psi(v)=-cos v.

All functions here are 2pi-periodic and increments are real. Let pi be
M's unique smooth invariant probability, and let

    b0=integral psi dpi>0.

The positivity is exactly IM2's microscopic bias: stationarity at
frequency one gives a positive multiple of 1+integral cos(2v)dpi,
which cannot vanish for a smooth probability density. In particular
0<b0<=1.

There is a smooth periodic Poisson corrector chi with

    M chi=psi-b0.                                     (GSF1.1)

Here is a construction with enough regularity for the next step. The
fixed positive uniform-reset component of M gives exponential mixing
on continuous bounded tests. Since psi-b0 is pi-centered,

    chi=-integral_0^infinity P_t(psi-b0)dt

converges uniformly. Strong continuity and the semigroup identity show
(P_h chi-chi)/h ->psi-b0 uniformly, so chi belongs to the generator
domain and solves GSF1.1. The operator epsilon cos(v)L1 is bounded
on every periodic Sobolev H^r: L1 has bounded Fourier multiplier and
multiplication by cos shifts only two frequencies. Starting with
chi in L2, the distributional equation
a0 L0 chi=psi-b0-epsilon cos(v)L1 chi gives chi in H^sigma by its
Fourier multiplier. Repeating gives chi in every H^r and hence C∞.
In particular ||chi||_infinity and ||chi''||_infinity are finite
constants depending only on the fixed structural parameters, not on
any later frequency list.

## GSF2. One geometric ratio preserves every microscopic bias

Choose an integer L>2, to be fixed sufficiently large below, and let
n_i=L^i. For each positive integer J define

    b_J(v,w)=a0+epsilon sum_(i=1)^J
                   1_(1/n_i<=|w|<2/n_i) cos(n_i v),
    M_J=a0 L0+epsilon sum_(i=1)^J cos(n_i v)L_(n_i).

The shells are disjoint, so lambda<=b_J<=Lambda and b_J is even in w.
Let nu_J be its unique smooth invariant probability on the circle,
whose existence and uniqueness are as in IM. For each i<=J test
stationarity with chi(n_i v). The baseline and i-th shell give exactly

    [a0 L0+epsilon cos(n_i v)L_(n_i)]chi(n_i v)
                 =n_i^sigma [psi(n_i v)-b0].          (GSF2.1)

The other shells have the uniform bounds

    ||L_(n_j)chi(n_i .)||_infinity
       <=C_sigma ||chi||_infinity n_j^sigma,          j<i,
    ||L_(n_j)chi(n_i .)||_infinity
       <=C_sigma ||chi''||_infinity n_i^2 n_j^(sigma-2), j>i.

The second estimate uses evenness and the centered second difference;
no derivative of an invariant density is used. Divide the stationary
identity by n_i^sigma and sum the two geometric tails. Uniformly in
J and i<=J,

    |integral psi(n_i v)dnu_J-b0|
      <=C_sigma epsilon [||chi||_infinity L^(-sigma)/(1-L^(-sigma))
          +||chi''||_infinity L^(-(2-sigma))/(1-L^(-(2-sigma)))].
                                                               (GSF2.2)

Choose ONE fixed integer L large enough that this is at most b0/4.
The choice depends only on sigma,lambda,Lambda. Then

    integral psi(n_i v)dnu_J>=3b0/4
                         for every J and every i<=J. (GSF2.3)

Thus no shell-count-dependent frequency separation is needed for this
uniform bias assertion. It is weaker than asymptotic independence of
all microscopic phases, which is not claimed and is not needed.

## GSF3. Exponentially small Haar sets with fixed invariant mass

Put S_J(v)=J^(-1)sum_(i=1)^J psi(L^i v). Since -1<=S_J<=1,
GSF2.3 implies

    nu_J{S_J>b0/2}
       >=(b0/4)/(1-b0/2)>=b0/4=:kappa0.             (GSF3.1)

Under normalized Haar measure H, let F_i be the sigma field generated
by L^i v modulo2pi. Then F_(i+1) is contained in F_i and

    E_H[psi(L^i v)|F_(i+1)]=0.

Indeed, conditional on L^(i+1)v, the preceding phase is equally
distributed over the L inverse branches; the average cosine on those
branches is zero. Conditional Hoeffding's bound for a centered variable
in [-1,1] gives

    E_H exp(theta sum_(i=1)^J psi(L^i v))<=exp(J theta^2/2).

To see the iteration, condition first on F_2: all the terms with i>=2
are F_2-measurable. Repeat through F_(J+1). Consequently

    H{S_J>b0/4}<=exp(-c0 J),      c0=b0^2/32.       (GSF3.2)

This is an exponential small-set estimate, not merely entropy growth.
Also

    ||S_J'||_infinity<=D_J:=J^(-1)sum_(i=1)^J L^i
                         =L(L^J-1)/[J(L-1)].       (GSF3.3)

Thus every point within circular distance b0/(4D_J) of
{S_J>b0/2} belongs to {S_J>b0/4}. The permitted neighborhood radius
is bounded below and above by structural multiples of J L^(-J).

## GSF4. An actual single-focus kinetic law

Fix the spatial period scale a=1/(8pi), so a centered period lies in
[-1/8,1/8]. Fix R=1/4. Choose one small structural T in (0,1/4]
as below, independent of J. On 0<=t<T define the global kinetic kernel

    K_J(t,x,v,v+w)
       =b_J((x+(T-t)v)/a,(T-t)w/a)|w|^(-1-sigma).    (GSF4.1)

At and after T, define its coefficient to be a0. This kernel is
measurable, increment-even, and lies between the original lambda and
Lambda stable bounds, everywhere. For each finite J it gives an actual
nonexplosive process with dX_t=V_t dt and the stated velocity jumps.
One explicit construction uses additive small jumps below
r_min=a/(T n_J), where the coefficient is identically a0, and a finite
dominating proposal process for all larger jumps. Accept each proposal
with its state-dependent probability. The finite proposal rate may
depend on J; that dependence is permitted. Symmetric compensation
introduces no finite-annulus drift.

Start V_0=0 and put X_0/a modulo2pi in law nu_J, choosing the centered
period for X_0. Define the literal real-valued focus coordinate

    M_t=X_t+(T-t)V_t.

Its continuous transport cancels exactly, and a velocity jump w changes
M_t/a by (T-t)w/a. Therefore its circle generator is

    ((T-t)/a)^sigma M_J.                              (GSF4.2)

This is a deterministic time change of the fixed circle process. Its
modulo law is nu_J for EVERY 0<=t<=T, including the terminal limit.
At t=T the identity M_T=X_T is literal, although the estimates below
use a positive-length interval before T rather than a single terminal
law. No residual original jumps have been suppressed.

Let tau_J be the first exit of |V_t|<R or |X_t|<1/4. The standard
even-kernel martingale split gives, uniformly in J and in the initial
position in the specified period,

    P(sup_(0<=t<=T)|V_t|>=R)<=C_sigma Lambda T R^(-sigma).

This follows from the rate of jumps larger than R/2 and Doob's L2
bound for the compensated smaller jumps. Before a velocity exit,
|X_t|<=1/8+TR<=3/16, so no spatial exit is possible. Choose T small
enough that the displayed probability is at most kappa0/4. Then

    P(tau_J<=T)<=kappa0/4.                            (GSF4.3)

These are the ordinary actual-law exits, including velocity overshoots.

## GSF5. Quantitative projected occupation concentration

Set

    d_J=a b0/(4R D_J),
    A_J={x in [-1/4,1/4]:S_J(x/a)>b0/4}.

For all sufficiently large J, d_J<=T/2, and

    c1 J L^(-J)<=d_J<=c2 J L^(-J),
    |A_J|<=C_a exp(-c0 J).                            (GSF5.1)

The second inequality follows by covering the fixed spatial interval
by a fixed number of periods and using GSF3.2.

If T-d_J<=t<T and tau_J>t, then |V_t|<R and

    |M_t/a-X_t/a|<=d_J R/a=b0/(4D_J).

On the event S_J(M_t/a)>b0/2, the derivative bound GSF3.3 forces
X_t in A_J. Since the modulo law of M_t/a is nu_J, GSF3.1 and
GSF4.3 yield the uniform lower bound

    P(X_t in A_J,t<tau_J)>=3kappa0/4=:kappa>0
                      for every t in [T-d_J,T).      (GSF5.2)

Let rho_J(t,x) denote the spatial density of the killed one-coordinate
law. Such a density exists at every positive deterministic time for
each fixed J. For completeness, the additive truncated-stable kinetic
semigroup used between finite proposals has a smooth density: its
velocity exponent is bounded below by c|eta|^sigma-C_(r_min), and
the joint kinetic exponent integrates |eta+s xi|^sigma over a positive
time interval, which is coercive in (xi,eta). Fourier integrability
then gives a density. Finite accepted/rejected proposal operations
multiply by bounded measurable probabilities and translate velocity,
preserving absolute continuity; conditioning on the finite proposal
history or using its positive series proves the assertion. Killing
only restricts the law, so its sublaw remains absolutely continuous.
No density constant uniform in J is claimed.

For every q>1, Holder's inequality on A_J and GSF5.2 give

    integral_(T/2)^T integral rho_J(t,x)^q dxdt
       >=d_J kappa^q |A_J|^(1-q)
       >=c_q J exp([c0(q-1)-log L]J).                (GSF5.3)

In particular, with the fixed structural threshold

    q_* =1+(log L)/c0,

the projected occupation L^q norms are unbounded as J tends to
infinity whenever q>q_*. The endpoints and the constants T,R,a are
fixed independently of J, the observation interval begins at the
positive age T/2, and the law is killed inside one fixed bounded
position/velocity region.

The initial spatial distributions above depend on J. This dependence
does NOT restrict the conclusion to mixed starts if one proposes a
uniform point-start L^q estimate. For a fixed J, the mixed law is the
mixture of the actual killed laws starting at each x_0 in its initial
period with v_0=0. Convexity of the L^q integral gives

    ||rho_J^mixed||_q^q
          <=integral ||rho_J^(x0,0)||_q^q nu_J(d(x0/a)).

Hence some starting point in the same fixed interval has L^q integral
at least as large as the mixed value (or arbitrarily close to it).
Thus no structural uniform bound over point starts can hold for these
large exponents either. Each fixed-J point-start law has the same
positive-time absolute-continuity construction just described.

## Exact implication for the research target

This result is a counterexample to an overly strong occupation endpoint,
not to the requested Holder estimate. A family of L^q norms diverging
for q>q_* can still have a uniform L^(1+epsilon) bound for small epsilon,
or a different uniform-integrability modulus. The small concentration
window d_J shrinks to zero, so GSF5.2 does not give a fixed positive
occupation mass on a vanishing spacetime-volume set.

By the exact critical Gaussian-cluster criterion CLE, a uniform critical
logarithmic N-replica estimate would imply projected L^N control. Taking
an integer N>q_* therefore shows that such a bound cannot hold
uniformly over the full kernel class, all actual starts, and the killing
rules stated here for arbitrarily large N. It does not exclude a small
integer endpoint below q_*, a real exponent close to one, or an estimate
using additional initial-data information that is not uniform over starts.

The new invariant-bias proof and the actual focus lift clarify the next
target: a sufficient SMALL occupation exponent or direct solution overlap,
rather than a critical L^N estimate for an unrestricted large population.
