# Every Gamma stage after the first has a uniform absolute collision budget

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: new auxiliary proof and exact hierarchy contact inequality;
self-checked, independent audit requested. The first-stage interface and
contact localization remain open. No target resolution is claimed.

This develops the parent's Gamma-resolvent hierarchy proposal. It shows
that the relevant collision threshold is j>1, independently of sigma.
Classical second velocity derivatives estimated separately would impose
the unnecessarily stronger threshold j>2/sigma. The proof integrates
second differences first and retains the actual receiving row.

## GRC1. A total-variation estimate for the constant kinetic channel

Fix 0<sigma<2 and a constant reference velocity generator a L_nu,
where a>0 and nu(dw)=|w|^(-d-sigma)dw. Let S_s be its backward kinetic
semigroup, with generator -v.grad_x+a L_nu. There is a finite constant
C=C(d,sigma,a) such that, for every bounded measurable phase function phi,

    |S_s phi(x,v+h)+S_s phi(x,v-h)-2S_s phi(x,v)|
       <=C ||phi||_infinity min(1,|h|^2 s^(-2/sigma)).       (GRC1.1)

Consequently

    integral |delta_h^2 S_s phi(x,v)| nu(dh)
                               <=C ||phi||_infinity/s.    (GRC1.2)

The function phi may depend on a separate parameter, in particular on
the physical receiving time t-s. Neither estimate differentiates phi.

Here is a direct proof of (GRC1.1). Set alpha=sigma/2. Construct a positive
alpha-stable subordinator H by its Poisson Levy measure c r^(-1-alpha)dr,
with the constant c chosen so that a standard Brownian motion evaluated
at H has characteristic exponent a integral(1-cos(xi.w))nu(dw).
The Laplace exponent is a constant times theta^alpha: this follows by
substitution in integral(1-exp(-theta r))r^(-1-alpha)dr. Thus the resulting
velocity process is exactly the constant isotropic stable channel, as
is checked from its independent increments and characteristic function.

Conditional on H, the pair consisting of terminal velocity noise and
its integrated position noise is centered Gaussian. In position units
scaled by s, its 2-by-2 covariance matrix, up to the fixed Brownian
normalization, is

    M_s=integral_0^s a_s(u) a_s(u)^T dH_u,
    a_s(u)=(-(1-u/s),1).

The full matrix is M_s tensor I_d. Write

    A_1=H_(s/4)-H_0,       A_2=H_s-H_(3s/4).

There is an absolute c_0>0 such that

    M_s >= c_0 min(A_1,A_2) I_2.                         (GRC1.3)

To check this without assuming that the clock mass is uniformly spread,
for any two times u in [0,s/4] and w in [3s/4,s], the two vectors a_s(u)
and a_s(w) have determinant of magnitude at least 1/2 and bounded norm.
Hence the sum of their two squared scalar projections bounds the full
squared norm from below. Average this inequality against the normalized
clock restrictions on the two intervals, and multiply by min(A_1,A_2).
Both increments are strictly positive almost surely.

For any p>0 the subordinator has finite negative moments, by Tonelli:

    E[A_i^(-p)]
      =1/Gamma(p) integral_0^infinity theta^(p-1)
                           exp(-c_1 s theta^alpha)dtheta
      =C_p s^(-p/alpha).                               (GRC1.4)

The integral formula also proves that the increments are nonzero almost
surely. At p=1, (GRC1.3)--(GRC1.4) control the expected inverse smallest
Gaussian covariance by C s^(-2/sigma).

Changing the initial velocity by h translates the terminal phase by
(-s h,h), or by (-h,h) in the scaled position units. For a centered
Gaussian of covariance M, the L1 norm of its second derivative in a
direction e is at most C |M^(-1/2)e|^2, as follows by differentiating its
explicit density and integrating the centered squared Gaussian score.
Taylor's integral formula, (GRC1.3), and (GRC1.4) therefore bound the
conditional-law second translation difference, after averaging the
clock, by C |h|^2 s^(-2/sigma). The trivial total-variation bound is 4.
This proves (GRC1.1). Radial integration, split at |h|=s^(1/sigma),
proves (GRC1.2). The argument gives an absolute, not a kernel-relative,
second-difference estimate.

## GRC2. Finite-past Gamma resolvents and their exact endpoint sign

Let delta<=U<=M on a fixed actual past strip, with delta>0. For integer
j>=1, rate r>0, and finite past T>0 set

    h_j(s)=r^j s^(j-1) exp(-rs)/(j-1)!,
    p_j(T)=exp(-rT) sum_(k=0)^(j-1) (rT)^k/k!,
    Q_j(t,z)=integral_0^T h_j(s)S_s U(t-s,.)(z)ds
                                                    +delta p_j(T),
    Q_0=U.

The function p_j is the omitted Gamma tail mass. In particular

    delta<=Q_j<=M.

With D_ref=T-a L_nu, direct integration by parts gives, for EVERY j>=1,

    D_ref Q_j
      =r(Q_(j-1)-Q_j)
          +h_j(T)[delta-S_T U(t-T)]
      <=r(Q_(j-1)-Q_j).                               (GRC2.1)

For j=1 this uses the boundary value h_1(0)=r; for j>=2 it uses
h_j(0)=0 and h_j'=r(h_(j-1)-h_j). The identity
r[p_j(T)-p_(j-1)(T)]=h_j(T) supplies the cap term. The finite-past face
is retained with its actual favorable sign.

## GRC3. A uniform actual-row collision bound for all j>=2

By Tonelli and (GRC1.2),

    integral |delta_h^2 Q_j(t,x,v)| nu(dh)
       <=C M integral_0^T h_j(s)/s ds
       <=C M r/(j-1),              j>=2.               (GRC3.1)

Indeed h_j(s)/s=r h_(j-1)(s)/(j-1). Thus every actual increment-even
row K<=Lambda nu obeys

    |L_K Q_j|<=C Lambda M r/(j-1).                      (GRC3.2)

The same assertion holds for the reference row. This is uniform in
delta, the derivatives of U, the physical time, and the phase point.
It does not give a uniform relative bound when Q_j is arbitrarily small.
The j=1 bound furnished by this argument is logarithmically divergent.
That divergence alone is not a proof that every possible sharper
first-stage estimate fails.

For a fixed globally smooth bounded-derivative U, all contact operations
below are classical, including when j<=2/sigma; differentiation of U
justifies that regularity for the fixed approximation. The UNIFORM
collision estimate is (GRC3.1), not a uniform classical C2 estimate.
An extension to a limiting nonsmooth contact must separately preserve
its test and receiving comparisons.

## GRC4. The finite hierarchy forces a genuine source gain at its winner

Assume U obeys TU=L_K U+h in the actual equation patch. Let c>0 and let
an attained, correctly localized upper maximum of

    log(Q_j/U)-j c,       j in {0,1,...,N},             (GRC4.1)

occur at a stage j>=1 and a phase-time point z_hat. The comparison over
phase-time includes all actual receivers and the appropriate past-time
maximum sign. It implies that m=U/Q_j has a receiving minimum there.
The comparison with j-1 AT THIS SAME POINT gives

    Q_(j-1)/Q_j<=exp(-c).                              (GRC4.2)

Define the actual nonnegative residual

    E_j=integral [U(v+w)/U(v)-Q_j(v+w)/Q_j(v)]K_v(w)dw.

As in PUG5, the minimum contact gives

    (T-L_K)Q_j/Q_j >= E_j+h/U.                         (GRC4.3)

Combining (GRC2.1), (GRC3.2), and (GRC4.2), for j>=2,

    r(1-exp(-c))+E_j
        <=C Lambda M r/[(j-1)Q_j(z_hat)]+|h|/U.        (GRC4.4)

Constants absorb the fixed reference coefficient a, which may be chosen
as lambda/2. No arbitrary replacement of Q_(j-1)-Q_j was made: its sign
and size follow from the actual discrete-stage maximum.

In particular, if this winner also satisfies Q_j(z_hat)>=b>0 and

    j-1>=4 C Lambda M/[b(1-exp(-c))],
    |h|/U<=r(1-exp(-c))/4,

then (GRC4.4) is impossible. Thus all sufficiently old Gamma stages are
paid at an actual winner with a structural denominator. The estimate
does not exclude any of the finitely many younger stages, especially
j=1.

## GRC5. A relevant minimum has a structural denominator

The following elementary observation applies both to Q_j and to the
positive velocity-smoothed G of PUG. Suppose a shared high/low input
pair has U_i(z_i)<=delta+epsilon, while the two corresponding positive
reference averages satisfy

    G_0(z_0)+G_1(z_1)>=b_*>0.

At least one starting ratio is at most 2(delta+epsilon)/b_*. If a global
minimum m=U_i/G_i is attained with no loss relative to that input, then
U_i>=delta implies

    G_i(at the minimum)>=delta/m
                    >=b_* delta/[2(delta+epsilon)].    (GRC5.1)

When epsilon<=delta the right side is b_*/4. Thus at that relevant
minimum an absolute derivative or collision estimate for G becomes a
relative estimate with a structural constant. This uses the positivity
floor and the actual minimum; it is false to assert such a lower bound
for G at every point merely from a shared-pair overlap.

For the stage-penalized hierarchy, if an input at stage k gives
log(Q_k/U)-k c>=log[b_*/(2(delta+epsilon))]-k c, its winning stage j obeys

    Q_j(at the winner)
       >= b_* delta exp((j-k)c)/[2(delta+epsilon)].     (GRC5.2)

A uniform useful denominator therefore also requires control of the
relative stage penalty. It cannot be copied from (GRC5.1) without this
factor.

## GRC6. Exact remaining interface

The hierarchy pays every sufficiently old stage once the winning
reference value is structural. It preserves the finite-past endpoint,
the same original solution, and the actual receiving residual. It does
not exclude the first few stages: a large ratio can be created very
close to age zero, and the maximizing stage can then be j=1. Penalizing
those stages arbitrarily would destroy the monotone neighboring-stage
comparison that yields (GRC4.2). An additional actual-equation argument
must pay the low-stage contact or force the winner into the paid range.

This is a more precise startup obligation, not an implicit completion
of a Krylov--Safonov argument. The original Holder target and the final
contact/localization problem remain open.
