# One geometric-shell kernel has a stationary fractal component

Date: 2026-10-25. Author: `/root/phase_selection`.
Status: complete auxiliary candidate, author checked; independent review
pending. This is a circle stationary-law result, not a kinetic Holder
counterexample or a projected spacetime non-UI example.

Use the fixed geometric ratio L, bias b0, invariant probabilities nu_J,
and functions S_J from the frozen source
`geometric_shell_focus_integrability_20261025c.md`, Git blob
`1e212dc58dc9425eef19c04ab04c1bd068d9f6f1`. Its GSF1--3 are the
only mathematical dependencies. Write c0=b0^2/32 and kappa0=b0/4.

## GSL1. A positive fractal component in every weak limit

Compactness of the circle gives weak subsequential limits nu_infinity
of nu_J. For each fixed i, the continuous test psi(L^i v) has mean
at least 3b0/4 under every nu_J with J>=i. Hence the same holds under
nu_infinity. Averaging the first k tests yields

    nu_infinity(E_k)>=kappa0,
    E_k={S_k>b0/2},       F_k={S_k>b0/4},
    H(F_k)<=exp(-c0 k).                                  (GSL1.1)

It follows that nu_infinity(limsup_k E_k)>=kappa0: every union of
the tail E_k has at least that mass, and those unions decrease to the
limsup. Since E_k is contained in F_k and the Haar masses of F_k
are summable, this limsup is Haar-null.

There is also a quantitative Hausdorff dimension bound. Put

    r_k=b0/(8D_k),   D_k=k^(-1)sum_(i=1)^k L^i.

Then r_k is comparable to k L^(-k). Every circular ball of radius
r_k about a point of E_k lies in F_k, by the derivative bound for S_k.
Take a maximal r_k-separated set of centers in E_k. Its balls of
radius r_k/2 are disjoint and contained in F_k, so their number is
at most C exp(-c0 k)/r_k. Its balls of radius r_k cover E_k.
For every

    delta>D_*:=1-c0/log L,

the sum of their delta-dimensional covering costs is bounded by

    C sum_k exp(-c0 k)r_k^(delta-1)<infinity,

because its exponential factor is
exp([(1-delta)log L-c0]k). Taking the tail of these covers gives
zero delta-dimensional Hausdorff measure for limsup E_k. Therefore

    dim_H(limsup E_k)<=D_*<1,
    nu_infinity(limsup E_k)>=kappa0.                       (GSL1.2)

This proves a positive singular component with a structural dimension
deficit. It does not claim that all of nu_infinity is singular or that
all of its microscopic phases are independent.

## GSL2. The single infinite-shell generator

The disjoint-shell coefficient

    b_infinity(v,w)=a0+epsilon sum_(i=1)^infinity
            1_(L^(-i)<=|w|<2L^(-i)) cos(L^i v)

is well defined: at most one summand is nonzero for every nonzero w.
It is even in w and lies in [lambda,Lambda]. On smooth periodic tests
define

    M_infinity phi=a0 L0 phi
                    +epsilon sum_(i=1)^infinity cos(L^i v)L_(L^i)phi.

Evenness and Taylor's formula give the uniform tail estimate

    ||(M_infinity-M_J)phi||_infinity
      <=C_sigma epsilon ||phi''||_infinity
                     sum_(i>J)L^(-(2-sigma)i) ->0.       (GSL2.1)

In particular M_infinity phi is continuous, as a uniform limit of
continuous functions. Stationarity of nu_J and weak convergence give

    integral M_infinity phi dnu_infinity=0
                       for every smooth periodic phi.   (GSL2.2)

The passage uses the uniform generator convergence, not an exchange of
an unbounded Fourier series against a varying invariant measure.

## GSL3. Existence of an actual stationary martingale solution

For completeness, GSL2.2 can be realized by stationary paths rather
than being used only as a formal generator identity. Let Z^J be the
actual finite-shell circle process started in nu_J. Its real-increment
construction, stopped over an interval of length h after any stopping
time tau, has the uniform estimate

    P(dist_T(Z^J_(tau+h),Z^J_tau)>eta)
                          <=C h eta^(-sigma), 0<eta<1.  (GSL3.1)

Split increments larger than eta/2 and use their rate bound; the
remaining symmetric compensated martingale has quadratic variation
at most C h eta^(2-sigma), which gives the other term by its L2
maximal inequality. The estimate does not depend on J or on the
starting state. It also gives uniform stochastic continuity at each
deterministic time.

Compact containment is automatic on the circle. The stopping-time
increment bound gives tightness of these cadlag laws on each bounded
time interval by the Aldous criterion. Choose a subsequence with
initial weak limit nu_infinity and then a path-law limit. Uniform
stochastic continuity makes deterministic evaluation times continuity
times of the limit almost surely. Thus its finite-dimensional
distributions inherit time-shift stationarity from Z^J, and its
one-time marginal is nu_infinity.

For a smooth phi, the finite-J martingales are

    phi(Z^J_t)-phi(Z^J_0)-integral_0^t M_J phi(Z^J_s)ds.

Their values are uniformly bounded on bounded time intervals because
the test and all its generators are uniformly bounded. By GSL2.1,
M_J phi may be replaced by the continuous bounded M_infinity phi
with a uniformly vanishing integral error. Under cadlag path
convergence, the time integral of that continuous bounded function
converges, as do deterministic-time evaluations. Testing the martingale
identity against bounded continuous cylinder functions of past values,
then applying a monotone-class extension, passes the identity to the
limit. Consequently the limit is an actual stationary solution of the
martingale problem for M_infinity on smooth periodic tests.

This asserts existence, not uniqueness, of that stationary martingale
solution. It has the probability marginal and fractal component from
GSL1. No unproved general martingale-problem theorem for every rough
kernel is being imported; the solution is obtained from this specific
finite-shell approximation and its uniform test-generator convergence.

## Exact scope

The quantitative geometric-shell corrector construction produces both
the finite-J actual kinetic occupation example GSF and this single
circle generator with a stationary fractal component. The latter does
not by itself define the literal transport v partial_x on a velocity
circle, and no such kinetic interpretation is made here. It also does
not refute regularity of bounded backward solutions. The unresolved
full target still requires a sufficient small projected occupation
exponent or a separate solution-overlap argument.
