# Uniform switching: a compression-free moment entropy probe

Written by `/root/uniform_switching`, 2026-10-25, during the window starting
07:12:16Z. **Auxiliary written calculation; not a proof of UTA or of the target.**
The exact target and procedure were recovered first. The premise UTA in
`time_freezing_reduction.md` remains unproved. Root owns the shared index,
checkpoint and synchronization.

## US1 — What a switching argument must retain

APOD's one-phase estimate bounds the occupation on a time piece of length
`l` by `min(l,omega(|E_piece|))`, uniformly in its deterministic incoming
state. Summing it over arbitrary pieces treats each actual incoming law
as an arbitrary point mass. This loses all regularity or information
created before a switch. For equal pieces it gives no vanishing bound
uniformly in the piece count. The packing argument APP avoids the loss
under an extra quantified condition; that condition is absent from UTA.

A potential mechanism for arbitrary switching is therefore a *common*
storage functional of the actual incoming law whose decrease pays an
occupation cost. It must be common to all the autonomous coefficients,
not a different entropy chosen after each switch. The following exact
calculation tests a natural storage quantity using only low moments.

## US2 — Compression cancels in a Gaussian-moment entropy

This subsection has a diagnostic scope: a smooth positive kinetic
density on the spatial torus, with finite third velocity moment and a
finite second jump moment. Assume its collision operator preserves the
zeroth and first moments. Write

    m=int f dv,       j=int v f dv,       q=int v^2 f dv,
    u=j/m,           theta=q/m-u^2>0,
    p=m theta,       c3=int (v-u)^3 f dv.

Let `A=int f int w^2 K(w) dw dv` be the local second-moment production.
The exact mass, momentum and pressure equations are

    m_t+(mu)_x=0,
    (mu)_t+(mu^2+p)_x=0,
    p_t+(up+c3)_x+2p u_x=A.

These imply, with `D_t=partial_t+u partial_x`,

    D_t log m=-u_x,
    D_t log theta=A/(m theta)-c3_x/(m theta)-2u_x.

Consequently the quantity

    S(t)=int m log(theta/m^2) dx

satisfies exactly

\[
 S'(t)=\int {A\over\theta}\,dx
       -\int {c_3\,\theta_x\over\theta^2}\,dx.
 \tag{US2.1}
\]

Proof: use the mass equation to differentiate the mass-weighted
integral. The two occurrences of `u_x` cancel. On the torus integrate
`-c3_x/theta` by parts; its contribution is
`-c3 theta_x/theta^2`. No derivative of the collision coefficient is
used. A finite time partition introduces no extra term when the law is
continuous across its interfaces: integrate US2.1 on the open pieces
and telescope S. Thus the switch count is absent from the identity.

This cancellation is exact but not a closure. The remaining signed
heat-flux term has no bound yet. The full stable target has infinite
second jump moment, so US2.1 must not be applied directly to its
untruncated polynomial moments. Bounded moment tests give additional
finite sources; the next subsection uses them explicitly for a genuine
full-kernel diagnostic at one initial time.

## US3 — An actual full-kernel obstruction to a pointwise storage bound

There are smooth initial probability densities for the SAME constant
admissible full stable kernel on `T_x x R_v` for which the bounded-moment
version of `S'(0)` tends to either positive or negative infinity, while
all moment values, all bounded collision source terms and the velocity
support at time zero remain uniformly controlled. Hence a pointwise
upper or lower bound on the signed heat flux cannot be obtained from
those quantities alone.

Here is an explicit construction. Choose a nonnegative even smooth
bump `rho_0` supported in `(-2,2)`, positive on `[-1,1]`, with integral
one. Choose an even smooth nonnegative bump `b` supported in `(-1,1)`,
not identically zero. Set

    rho_2=b'',          rho_1=-b'''.

Integration by parts gives

    int rho_i=0,                    int v rho_i=0,
    int v^2 rho_1=0,                int v^2 rho_2=2 int b=:a>0,
    int v^3 rho_2=0,                int v^3 rho_1=6 int b=:c>0.

Choose a fixed `epsilon>0` so small that
`rho_0+epsilon(cos y rho_2+sin y rho_1)>=0` for every `y,v`, and so
`theta_0-epsilon a>0`, where `theta_0=int v^2 rho_0>0`.
For each positive integer n define

\[
 f_n(0,x,v)={1\over2\pi}
 [\rho_0(v)+\varepsilon\cos(nx)\rho_2(v)
                    +\varepsilon\sin(nx)\rho_1(v)].
 \tag{US3.1}
\]

Then `m=1/(2pi)`, `u=0`,

    theta(x)=theta_0+epsilon a cos(nx),
    c3(x)=m epsilon c sin(nx).

The signed flux in US2.1 is exactly

\[
 -\int {c_3\theta_x\over\theta^2}\,dx
 =m\varepsilon^2 ac\,n
   \int_0^{2\pi}{\sin^2(nx)\over
                    (\theta_0+\varepsilon a\cos(nx))^2}\,dx
 =c_* n,
 \tag{US3.2}
\]

where `c_*>0` is independent of the integer n. Replacing `rho_1` by
`-rho_1` changes the sign. The integral is independent of n by the
periodic change of variables, and is strictly positive.

For the genuine target jump operator take `K(w)=lambda |w|^(-1-sigma)`
at every increment, with arbitrary fixed `0<sigma<2`. Choose smooth
bounded moment tests `phi_i`, `i=0,1,2`, equal to `1,v,v^2` respectively
on `[-3,3]`, and compactly supported in velocity. Define the tested
moments at later times by `M_i=int phi_i f_n dv`; at time zero these
equal the ordinary moments above. Their transport fluxes at time zero
equal the ordinary next moments because the initial velocity support
lies in `[-2,2]`. Their collision sources at time zero are

    g_i(x)=int f_n(0,x,v) L phi_i(v) dv.

Each `L phi_i` is uniformly bounded by the centered-difference formula
and the fixed test's Hessian and supremum norms. Thus `|g_i(x)|<=C m`,
uniformly in n. The moments and theta are uniformly bounded away from
zero at the initial time where their logarithms occur. Differentiating
the smooth function

    M_0 log(((M_2/M_0)-(M_1/M_0)^2)/M_0^2)

shows that its additional source contribution is bounded uniformly by
`C sum_i int |g_i|`. All transport contributions at time zero are
exactly those used for US3.2. Therefore the bounded-moment entropy of
the actual full stable law satisfies

    S_n'(0)=+c_* n+O(1),

or `-c_* n+O(1)` with the reversed odd bump. Existence and the initial
derivative here follow directly from the explicit additive stable
kinetic process and its generator on the smooth bounded tests; no
rough-kernel martingale problem is invoked. The compact support and
smoothness of the initial velocity data also justify the transport
derivative. All constants in the O(1) term are independent of n.

This is an instantaneous diagnostic. It does NOT refute an integrated
signed-flux estimate: the large flux can act only on a rapidly changing
initial spatial pattern. It does not refute UTA, which asks for a
uniform occupation modulus rather than pointwise entropy production,
and it does not refute the backward Holder estimate.

## Current next obligation

An integrated, amplitude-sensitive control of the signed heat flux in
US2.1 could still yield a common storage argument. Merely discarding the
flux or bounding it by the instantaneous collision production fails by
US3. The identity removes the switch count and the explicit compression
term, but leaves a genuine transport-information problem. No full-class
conclusion has been obtained from it.

## US4 — Executed finite-grid Bellman probe

The reproducible script `uniform_switching_bellman_probe.py` tests a
finite-state analogue of the projected occupation problem. It is NOT a
certification of the continuum operator. Its spatial variable is
periodic on `[-1,1)`, velocity is killed outside `[-2,2]`, and retained
velocity increments are integer multiples of the velocity mesh. A
fixed nearest-neighbor channel represents the unresolved small jumps.
Each retained pair of opposite jumps has one control coefficient in
`[lambda,Lambda]`. A positive interpolation step implements free
transport. These truncations and numerical transport diffusion are
material limitations.

For a prescribed receiving set the backward recursion exactly optimizes
these finite jump controls: the coefficient is Lambda when the paired
second difference of the continuation value is positive, and lambda
otherwise. A forward recursion with that policy produces its actual
finite-chain occupation density. The script checks the backward value
against the forward source integral, positivity of all probabilities,
and nonincrease of total surviving mass. It then replaces each active
receiving slice by the specified number of spatial grid columns with
largest occupation density. Alternating these steps is a local set
optimization, not an exhaustive search over all receiving sets.

Executed parameters: `sigma=1`, `lambda=.2`, `Lambda=1`, initial state
`(0,0)`, physical horizon one, receiving times at grid points `t>=.25`.
Three initial set patterns (central interval, equally spaced columns,
and seeded random columns) were tested on the 64- and 128-point spatial
grids, with respectively 33 and 65 velocity points. Central and striped
patterns were also tested with 256 spatial and 129 velocity points.
The iteration caps were 6, 8 and 10 respectively; exact fixed points of
the discrete set update stopped earlier. All recorded probability and
duality checks passed to the displayed script tolerances.

The central-pattern final occupation values were:

| Spatial receiving fraction | 64 x 33 | 128 x 65 | 256 x 129 |
| --- | ---: | ---: | ---: |
| 1/4 | 0.519707 | 0.539307 | not run |
| 1/8 | 0.414709 | 0.439668 | not run |
| 1/16 | 0.304719 | 0.331687 | 0.342454 |
| 1/32 | 0.207582 | 0.230375 | 0.243455 |
| 1/64 | not run | not run | 0.160052 |

Complete settings, all tested initial patterns, objective sequences,
checks and measured runtimes are in
`uniform_switching_bellman_64.json`,
`uniform_switching_bellman_128.json`, and
`uniform_switching_bellman_256.json`. The source code is unchanged
between the runs. Example reproduction commands are

```bash
python uniform_switching_bellman_probe.py --out uniform_switching_bellman_64.json --iterations 6
python uniform_switching_bellman_probe.py --nx 128 --nv 65 --out uniform_switching_bellman_128.json --iterations 8
python uniform_switching_bellman_probe.py --nx 256 --nv 129 --out uniform_switching_bellman_256.json --iterations 10 --fractions 0.0625 0.03125 0.015625 --modes central stripes
```

The tested striped/random patterns often moved toward contiguous
intervals, and the objective decreased as the prescribed spatial
fraction decreased. This gives no evidence for persistent repeated
focusing in this coarse model. It neither proves a rearrangement
principle nor rules out fine radial or spacetime microstructure. In
particular these grids are not known to resolve the already established
terminal focusing construction. No uniform-in-mesh bound, numerical
error certificate, continuum limit or UTA estimate is inferred.
