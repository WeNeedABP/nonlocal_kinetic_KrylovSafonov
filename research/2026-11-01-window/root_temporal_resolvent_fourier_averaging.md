# Time-integrated spatial Fourier decay from the actual velocity concentration

Date: 2026-11-01. Author: `/root`.
Status: complete auxiliary candidate; independent audit requested.
The trace and resolvent calculations were separately reconstructed by
`/root/lower_activity` and `/root/stable_diagnostic` before this writeup.
This is an unrestricted actual-row averaging result, not a spatial
density theorem or a resolution of the original Holder estimate.

## RTA1. Actual-law hypotheses and conclusion

Let `(X_t,V_t)` be an actual conservative kinetic semimartingale with
`X'=V`, no continuous velocity martingale, zero symmetric-truncation
drift, and an increment-even predictable row bounded above and below
by fixed multiples of `|w|^(-d-sigma)`, `0<sigma<2`. The row may depend
on the entire actual past. No initial moments or densities are assumed.
The inherited PTC theorem supplies, on every compact positive-time
strip I, structural beta>0 and C_I such that for every unit n,

    sup_z P(|n.V_t-z|<=r)<=C_I r^beta,   t in I, 0<r<=1. (RTA1)

Reduce beta if necessary so `0<beta<min(1,sigma)`. Fix

    (1-beta)/2<q<1/2,   gamma=1/2-q>0,
    delta=gamma/(1+sigma)>0.                         (RTA2)

Let F(t,x,v) be a smooth bounded deterministic amplitude, compactly
supported in time inside I, with bounded first two velocity derivatives
and bounded `T F=(partial_t+v.grad_x)F`. A smooth compact spacetime-
velocity test is an example; so are `F=eta(t)` and `F=eta(t)exp(-iv)`
in dimension one. Then, uniformly over unit n and `k>=1`,

    || E[F(t,X_t,V_t) exp(i k n.X_t)] ||_(L2(dt))
                                           <=C_F k^(-delta). (RTA3)

In particular the unweighted spatial characteristic has this decay in
L2 on any smaller positive-time strip, by using a temporal cutoff F.
Constants depend on the structural bounds, strip, q, and the stated
amplitude bounds, not on regularity of the actual kernel.

The L2-time conclusion permits arbitrary temporal dual phases. For
every sequence of measurable complex functions `b_j(t)` with modulus
at most one, every `k_j->infinity`, and every sequence of unit n_j,

    exp(i k_j n_j.x)b_j(t) ->0 weak-* in L-infinity(rho), (RTA4)

on compact positive-time strips, where `rho=dt Law(X_t,V_t)`.
The extension from smooth F to arbitrary L1(rho) tests is given below.
No bound, convergence, or compactness of a temporal phase derivative
is required.

## RTA2. A uniform one-dimensional Sobolev trace

For any probability measure m on R satisfying the beta-Frostman bound
in (RTA1),

    ||a||_(L2(m))<=C_q ||a||_(H^q(R)).               (RTA5)

The constant is uniform for all translates of m. Here is a proof of
the exact trace input. Let J_q be the Bessel potential operator with
Fourier multiplier `(1+xi^2)^(-q/2)`. The formal kernel of its product
with its adjoint on L2(m) is the Bessel kernel G_(2q). It is bounded
by `C|z|^(2q-1)` for `0<|z|<=1` and by an integrable exponential tail
away from zero. Dyadic annuli and (RTA1) imply

    sup_x integral G_(2q)(x-y)m(dy)<infinity,

because `beta+2q-1>0`. Schur's test, initially for regularized kernels
and then by passage to the limit, proves that J_q maps L2(dx) into
L2(m). Apply it to `(1-Delta)^(q/2)a` to obtain (RTA5).
Translation preserves the same concentration bound and proof.

We apply this only to the scalar projection law of n.V_t, uniformly
in t on I. There is no conditional-on-X velocity concentration premise.

## RTA3. The temporal resolvent and its exact Fourier norm

First take a smooth compactly supported temporal dual function b,
extended by zero to the real line. For `1<=mu<=k` define

    A(t,z)=integral_0^infinity exp(-mu u)exp(-i k z u)b(t-u)du.
                                                               (RTA6)

It satisfies exactly

    (partial_t+i k z+mu)A=b(t).                    (RTA7)

No estimate below uses a derivative of b. Fourier transformation in z
identifies, up to the fixed Fourier normalization,

    Ahat(t,xi)=k^(-1)exp(mu xi/k)b(t+xi/k)1_(xi<0).

By Plancherel and Fubini, for each integer j>=0,

    integral_R ||partial_z^j A(t,.)||_(H^q)^2 dt
      =C k^(-1)||b||_2^2
          integral_0^infinity (1+k^2u^2)^q (k u)^(2j)
                                               exp(-2mu u)du
      <=C_(q,j) k^(2q-1)mu^(-2q-1)(k/mu)^(2j)||b||_2^2.
                                                               (RTA8)

The last inequality uses `k/mu>=1`. Write

    D=k^(-gamma)mu^(gamma-1)||b||_2,   L=k/mu>=1.

Thus the time-L2 norms of the H^q norms of A,A',A'' are respectively
bounded by `C D`, `C D L`, and `C D L^2`. The bounds are uniform for
all temporal b, regardless of its oscillation or support shape.

## RTA4. Collision estimate with the actual correlated position and velocity

Use the deterministic test

    Phi(t,x,v)=F(t,x,v) exp(i k n.x) A(t,n.v).        (RTA9)

The x factor has modulus one and does not change under velocity jumps.
To bound the collision term, fix t and write the symmetric difference
of `F(t,x,v)A(t,n.v)` with increment w. Its L2 norm under the ACTUAL
joint law of `(X_t,V_t)` is bounded in two ways:

    C_F ||A(t)||_(H^q),
    C_F |w|^2 sum_(j=0)^2 ||partial_z^j A(t)||_(H^q). (RTA10)

For the first bound, use the uniform bound on F and (RTA5) for the
translated scalar velocities `n.V_t`, `n.V_t+n.w`, and `n.V_t-n.w`.
For the second, express the symmetric difference as the integral of
the second directional derivative along the segment from v-w to v+w.
The product rule bounds that derivative by `C_F|w|^2` times
`|A|+|A'|+|A''|` at translated scalar velocities. Minkowski and (RTA5)
give the asserted bound uniformly in the segment parameter.

This argument is pointwise in the amplitude coefficients and uses
their uniform velocity derivative bounds. It does NOT apply a trace
inequality to the conditional velocity law at a fixed x, which need
not satisfy (RTA1).

Take L2 in time in (RTA10), use (RTA8), and then L1 in time on the
fixed support of F. The result is bounded by

    C_F D min(1,L^2|w|^2).                          (RTA11)

Increment evenness gives the symmetric-difference representation of
the actual nonlocal generator. Its upper bound and Minkowski therefore
yield

    integral E|L_K Phi(t,X_t,V_t)|dt
      <=C_F D integral_R^d min(1,L^2|w|^2)|w|^(-d-sigma)dw
      =C_F D L^sigma.                              (RTA12)

Both the small- and large-increment integrals are finite precisely
because `0<sigma<2`. The coefficient remains the actual predictable
row throughout; no derivative or translation invariance of it enters.

## RTA5. Weak kinetic identity and the balanced scale

The transport operator applied to (RTA9), using (RTA7), is

    T Phi=exp(i k n.x)[F b(t)-mu F A+(T F)A].       (RTA13)

The actual weak equation for the compactly time-supported test gives
`integral E[T Phi+L_K Phi]dt=0`. Its noncollision remainder is bounded
by `C_F(mu+1)D` using (RTA5), (RTA8), and Cauchy--Schwarz in time.
Together with (RTA12),

    |integral b(t) E[F(t,X_t,V_t)exp(i k n.X_t)]dt|
                         <=C_F [mu+1+(k/mu)^sigma]D. (RTA14)

For compact spatial/velocity F the test is directly admissible. For
the bounded amplitudes in RTA1 the same statement follows by localized
Ito: A and all needed velocity derivatives are bounded for fixed smooth
b, and integration by parts in (RTA6) bounds `z A(t,z)` for that b.
The combined transport in (RTA13) is integrable and the collision bound
is (RTA12). Thus localization can be removed without an initial moment.
In particular F depending only on time and velocity, with the stated
bounds, presents no spatial-cutoff or velocity-moment loss.

Choose

    mu=k^(sigma/(1+sigma)),
    (k/mu)^sigma=mu.

Then the right side of (RTA14) is

    C_F k^(-gamma)mu^gamma ||b||_2
        =C_F k^(-gamma/(1+sigma))||b||_2.           (RTA15)

Smooth compact b are dense in L2. Duality proves (RTA3). This route
also avoids any regularity demand on a temporal phase chosen after
the spatial characteristic has been computed.

## RTA6. Arbitrary temporal phases and the exact decoder consequence

On a finite strip, every |b_j|<=1 has uniformly bounded L2 norm.
Equation (RTA15) gives convergence to zero against every fixed smooth
amplitude F. Smooth compact tests are dense in L1(rho) for the finite
Radon occupation measure, and the oscillatory factors have modulus
at most one. Approximation therefore proves (RTA4) for all L1(rho)
tests. Directions n_j may vary, since (RTA1) and all estimates are
uniform in unit n.

If Cesaro averages of these factors converge pointwise on a measurable
occupation set, their limit is zero there rho-almost everywhere.
Indeed the averages have the same weak-* limit zero; bounded
convergence after multiplication by any L1 test supported on that
set identifies its pointwise limit. Thus a persistent Riesz decoder

    N^(-1)sum_(j<=N)exp(i k_j n_j.x+i theta_j(t)) -> nonzero

is impossible on positive occupation, for ARBITRARY measurable
deterministic temporal phases theta_j. In contrast, JFG obtains such
a decoder at the one time T, which has zero occupation measure.

There is also a quantitative digit budget. If in one dimension a
proposed persistent family has joint moments

    E[exp(i k_j X_t-i V_t)]=epsilon_j c(t)exp(i theta_j(t))

on a fixed time strip, with `||c||_2>0`, then a cutoff version of
(RTA3), with F=eta(t)exp(-iv), forces

    |epsilon_j|<=C k_j^(-delta).

For geometrically increasing k_j this makes `sum|epsilon_j|^2` finite.
This excludes that literal persistent Riesz-product mechanism; it
does not classify arbitrary measurable graph decoders.

## RTA7. Limits and relation to the remaining target

The decay exponent is positive but small. It does not imply spatial
L2 density: integration over d-dimensional spatial frequencies would
still require substantially more decay. Singular measures can have
positive Fourier decay, so the arbitrary Borel partial carrier is not
excluded. Neither conditional density nor source-time averaged raw
information stability is claimed.

This proof strengthens FPT2 by replacing its temporal phase-speed
compactness assumption with a resolvent and the actual velocity
concentration estimate. Its only lower-activity input is the inherited
PTC bound, with every subsequent step using the actual upper row.
The authoritative Holder target remains unresolved.

Sources: `../2026-10-28-continuation/source_power_terminal_projection_concentration.md`
and its independent audit; `lower_activity_focal_positive_time_obstruction.md`;
`root_common_field_terminal_velocity_graph.md`.
