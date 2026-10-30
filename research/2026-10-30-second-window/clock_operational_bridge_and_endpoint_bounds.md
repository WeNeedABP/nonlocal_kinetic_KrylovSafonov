# Operational bridge representation and physical endpoint nonconcentration

Date: 2026-10-30. Author: `/root/same_law_clock`.
Status: complete construction and quantitative bounds, subject to independent
audit. The estimates are positive-power small-ball estimates, not density
or spatial uniform-integrability estimates.

Inputs are GTC (`root_all_dimensional_gaussian_tilt_clock.md`, blob
`86fa7af3b306a4043b5df81885b1d35ffba045de`) and SLC
(`clock_same_law_infinite_activity_lift.md`, blob
`0ac7846692123919dd33a0fde7ac3a9e86608b18`). Use their canonical existing-law
scope, constants `l^2,L^2`, and `alpha=sigma/2`.

## OBC1. Fill the actual jumps without changing their endpoints

Condition on the complete Poisson clock `n={(t_j,q_j)}` on `[0,T]`.
Its total size

    S_t=sum_(t_j<=t) q_j

is finite almost surely, strictly increasing, and has zero drift. The
union of the open jump intervals `(S_(t_j-),S_(t_j))` has full Lebesgue
measure in `[0,S_T]`. The continuous generalized inverse

    tau(u)=inf{t:S_t>u},       0<=u<=S_T,

with endpoint value `tau(S_T)=T`, is constant and equal to t_j on every
such interval. Its Stieltjes measure `d tau` is supported on the closed
range of S, which has Lebesgue measure zero. Strict increase of S follows
because every nonempty physical interval has infinitely many clock
atoms; zero Lebesgue measure of its range follows because the sum of
the jump-interval lengths is S_T.

At an actual atom `(t,q)` let k be the pre-jump row, `Q=Q_k(q)`, and
`w=Delta V_t`. Conditionally on the own past and the full clock, SLC7
gives the endpoint law

    P_(k,Q)(dw)=k(w)g_Q(w)dw/a_k(Q).

Set `f(b)=k(sqrt(Q)b)`. Sample, independently of the remaining history
given w, an ordinary Brownian bridge B from zero to `w/sqrt(Q)` on
`[0,1]`. With F_f from GTC1, put

    J_r=sqrt(Q) F_f(r,B_r),       0<=r<=1.

It begins at zero and ends at w. Averaging over w recovers exactly the
f-tilted Brownian path law: conditional on its endpoint, the endpoint
tilt cancels and the path law is the ordinary Brownian bridge just
used. Consequently J is a continuous mean-zero martingale relative to
the revealed bridge history and the strict own past. Its covariance
per unit r is `Q J_f(r,B_r)^2`, where J_f is the GTC Jacobian.

On the operational interval `(S_(t-),S_t)`, define

    M_u=V_(t-)+J_((u-S_(t-))/q).

At range endpoints use the original V values: `M_(S_t)=V_t` and
`M_(S_(t-))=V_(t-)`. Reveal original own history only through the current
physical time, reveal the current auxiliary bridge progressively, and
reveal the original post-jump auxiliary coordinates at the interval's
right endpoint. The complete clock is fixed from the outset. Future
original marks retain their centered conditional kernels by SLC7.

## OBC2. Continuity, martingale property, and covariance bounds

The resulting M is a continuous martingale conditionally on the clock,
with initial value V_0 and covariance

    d<M>_u=A_u du,
    l^2 I<=A_u<=L^2 I.                                      (OBC1)

Here and below the martingale assertion concerns `M-V_0` if the initial
law has no finite moment. A direct justification of the infinite
concatenation is as follows.

First, the SLC Palm identity implies that at each of the countably many
clock atoms the endpoint is centered given the full clock and the own
strict past, and has second moment at most `d L^2 q`. For fixed clock,
the sums of jumps with `q>=delta` are therefore martingales with
orthogonal increments. Their small-q tails have conditional L2 norm at
most `d L^2 sum_(q<delta)q`, which tends to zero. Doob's inequality gives
uniform-in-physical-time convergence. This limit is the original
velocity increment: the symmetric jump reconstruction with the q
truncation has zero drift, as in GTC4/SLC5. It also follows by the
original marked semimartingale reconstruction, localized to bounded
total clock size.

Second, the filled interval has operational covariance
`(Q/q)J_f^2`, which lies between `l^2 I` and `L^2 I`. Conditional on its
past, its maximum excursion has the bound

    P[sup_r |J_r|>a | past,clock] <=C exp(-c a^2/q).          (OBC2)

Indeed the tilted Brownian path density is bounded by Lambda/lambda,
and `F_f(r,0)=0`, `|D F_f|<=Lambda/lambda`; GTC8 compares Q with q.
For every fixed a>0, the right sides are summable over the fixed clock
because `sum q<infinity` and `exp(-c a^2/q)<=C_a q` for small q.
Borel--Cantelli and the original cadlag path give continuity of M at
every accumulation point of filled intervals. At a left or right
endpoint the appropriate original left or right limit is used.

The centered conditional transition property and the within-interval
martingale property show that M is a martingale, first on finite sets
of interval endpoints and then by the preceding L2 convergence. Its
conditional increment energy on a deterministic operational interval
is at most `d L^2` times that interval's length: sum the lengths of
complete filled intervals and the lengths of the two possible partial
end intervals. Approximate if an endpoint lies in the closed range.
This also proves that its quadratic variation has no additional
singular part on that deterministic zero-Lebesgue-measure range.
On the complement its covariance is the displayed bridge covariance;
hence OBC1 holds everywhere up to a du-null set. The lower bound follows
because the filled intervals have full Lebesgue measure.

Equivalently, after a further harmless enlargement if needed,

    M_u=V_0+integral_0^u A_r^(1/2)dW_r

for a standard Brownian motion under the conditional law. It can also
be obtained directly as `W=integral A^(-1/2)dM` by the continuous
martingale characterization. This operational Brownian motion does
not add a physical Brownian component.

## OBC3. Exact position and Galilean identities

Define `Xhat_u=X_(tau(u))`. Position is constant throughout every filled
jump interval. The change-of-variables formula for the continuous
inverse clock gives

    Xhat_u=X_0+integral_0^u M_r d tau(r).                    (OBC3)

The possible choices of a left or right endpoint velocity do not affect
this integral, since `d tau` has no atoms. Integration by parts yields

    d(Xhat_u-tau(u)M_u)=-tau(u)dM_u.                         (OBC4)

Thus the Galilean pair is a continuous martingale with deterministic
clock-conditioned directions `(-tau(u)I,I)`. Its directions vary only
on the clock range, whereas its quadratic variation is carried by the
complement. This is the exact geometry to be retained in any trace
or HZS argument.

For a FIXED physical terminal time t, another integration by parts gives

    X_t=X_0+tV_0+integral_0^(S_t) (t-tau(u))dM_u,
    V_t=V_0+integral_0^(S_t) dM_u.                           (OBC5)

This identity is useful despite the singular clock range: the physical
endpoint is a terminal value of an operational martingale with entirely
deterministic linear directions, after conditioning on the clock.

## OBC4. A deterministic-direction martingale barrier

Let a continuous R^D-valued martingale satisfy

    dY_u=L_u A_u^(1/2)dW_u,
    l^2 I<=A_u<=L^2 I,

on a deterministic interval `[0,U]`, where the rectangular matrix L_u
is deterministic and square-integrable. Let

    C_u=integral_u^U L_r L_r^T dr,
    B_u=E+C_u,

where E is any positive definite D-by-D matrix. Choose

    kappa=1/(2L^2),       p=l^2/(2L^2).

For any fixed center a, the function

    F(u,y)=(det B_u)^(-p)
                  exp[-kappa (y-a)^T B_u^(-1)(y-a)]         (OBC6)

is a supermartingale when evaluated at Y. To check this, put
`D_u=L_u L_u^T`, `H_u=L_u A_u L_u^T`. Its Ito drift divided by F is

    p tr(B^(-1)D)-kappa tr(B^(-1)H)
      -kappa z^T B^(-1)D B^(-1)z
      +2kappa^2 z^T B^(-1)H B^(-1)z,

where `z=y-a`. Since `l^2 D<=H<=L^2 D`, both the trace part and the
quadratic part are nonpositive for the displayed choices. The formula
holds for merely measurable L by absolute continuity of C and the
time-dependent Ito formula, or by deterministic approximation.

For fixed E all derivatives needed for localization are bounded on the
finite interval; F is bounded. Therefore its supermartingale inequality
gives the genuine terminal estimate

    P[(Y_U-a)^T E^(-1)(Y_U-a)<=1]
       <=exp(kappa) [det E/det(E+C_0)]^p
          E exp[-kappa (Y_0-a)^T(E+C_0)^(-1)(Y_0-a)].        (OBC7)

In particular the last expectation can be discarded. No terminal
density theorem, conditional Gaussian assertion, or coefficient
regularity is used. The exponent p is generally below 1/2, and this
loss is why OBC7 does not imply an L1 density estimate.

## OBC5. Exact clock-conditioned physical small-ball estimates

For the position endpoint in OBC5, take `D=d` and
`L_u=(t-tau(u))I`. Its deterministic covariance proxy is

    Q_t I,
    Q_t=integral_0^(S_t)(t-tau(u))^2du
       =sum_(r<=t) q_r(t-r)^2.                              (OBC8)

OBC7 with `E=rho^2 I` gives, for every center a,

    P[|X_t-a|<=rho | complete clock]
       <=exp(kappa)[rho^2/(rho^2+Q_t)]^(d p).               (OBC9)

The initial point may be random; discarding the last expectation in
OBC7 makes the bound independent of it. The same argument with a fixed
unit scalar projection replaces `d p` by p. Thus the clock-conditioned
spatial law has a uniform positive-power slab bound in every direction.

For the full phase endpoint, use

    L_u=((t-tau(u))I, I)^T,
    G_t=sum_(r<=t) q_r [[(t-r)^2,(t-r)],[(t-r),1]] tensor I.

It gives, for every positive definite phase ellipsoid E and center z,

    P[((X_t,V_t)-z)^T E^(-1)((X_t,V_t)-z)<=1 | clock]
       <=exp(kappa)[det E/det(E+G_t)]^p.                    (OBC10)

At every fixed t>0 the 2-by-2 clock Gram matrix is strictly positive
definite almost surely: there are clock atoms in two separated physical
time intervals. Hence, for any unit phase direction e, the scalar
variance proxy is at least `lambda_min(G_t)>0`. The scalar OBC7 bound
is consequently uniform over all such directions and their centers.
Countable dense directions/centers, followed by restriction to a bounded
phase ball and approximation, show that the conditional phase law
charges no affine hyperplane. This includes hyperplanes selected as a
function of the complete clock. It does not address hyperplanes selected
after additionally conditioning on physical position.

## OBC6. Averaging the stable clock pays all negative covariance moments

The Laplace exponent of S is

    E exp(-theta S_t)=exp[-b_sigma t theta^alpha],
    b_sigma=c_(d,sigma) Gamma(1-alpha)/alpha.

Consequently

    E exp(-theta Q_t)
       =exp[-b_sigma theta^alpha t^(1+2alpha)/(1+2alpha)].   (OBC11)

For a positive random variable with Laplace transform
`exp(-a theta^alpha)`, direct integration of
`x^(-z)=Gamma(z)^(-1) integral_0^infinity theta^(z-1)
exp(-theta x)dtheta` gives

    E Z^(-z)=Gamma(z/alpha)/(alpha Gamma(z)) a^(-z/alpha),
    z>0.                                                   (OBC12)

Thus OBC9 yields the physical spatial bound

    P[|X_t-a|<=rho]
       <=C rho^gamma t^(-(1+1/sigma)gamma),
    gamma=2d p=d l^2/L^2>0.                                (OBC13)

The trivial upper bound one can be added by taking the minimum. The
constant depends only on the structural parameters and the dimension.
No initial moment enters.

For a full phase estimate, let

    A_t=sum_(r in [0,t/4]) q_r,
    B_t=sum_(r in [3t/4,t]) q_r.

They are independent positive stable variables. If G_t^(2) denotes the
2-by-2 scalar Gram matrix, then

    det G_t^(2)
      =(1/2)sum_(r,s<=t)q_r q_s(r-s)^2
      >=(t^2/4) A_t B_t.                                   (OBC14)

All its negative determinant moments are finite by OBC12. In particular
`E(det G_t)^(-p)<=C t^(-(2+4/sigma)d p)`.
Choose the natural kinetic ellipsoid

    E=rho^2 diag(t^(2+2/sigma) I_d, t^(2/sigma) I_d).

Averaging OBC10 and using `det(E+G_t)>=det G_t` proves

    P[ |X_t-a|^2/t^(2+2/sigma)
          +|V_t-b|^2/t^(2/sigma) <=rho^2]
       <=C rho^(4d p)=C rho^(2d l^2/L^2).                  (OBC15)

This is a full-phase small-ball estimate for the ACTUAL existing law.
It is compatible with phase-singular laws: its power can be strictly
smaller than the full phase dimension 2d. It is not a density bound.

## OBC7. An exact Palm conversion for base occupation, and its limit

There is also an exact clock-averaging identity that avoids an endpoint
sampling ambiguity for base observables. For `0<a<b<infinity`, put

    m_(a,b)=integral_a^b q nu(dq)>0.

Let `q(u)` be the length of the filled jump interval containing u, on
the full-Lebesgue-measure union of those intervals. For every nonnegative
Borel f of physical time and position,

    E integral_0^(S_T) 1_(a<=q(u)<=b)
                     f(tau(u),Xhat_u)du
       =m_(a,b) E integral_0^T f(t,X_t)dt.                  (OBC16)

Indeed the left side is exactly
`E sum_(t,q) q 1_[a,b](q) f(t,X_t)`, because X is frozen throughout a
filled interval. Since physical X is continuous, `f(t,X_t)` is
predictable, and the clock compensator gives the right side. The same
identity holds for an initial immutable bit included as an argument
of f. No replacement of the pre-jump velocity by an interior velocity
is involved.

OBC16 is a usable Palm identity for the desired base occupation. It does
not itself supply the needed estimate: on the operational intervals
selected on its left, both tau and Xhat are constant. The standard
Brownian kinetic current acts through the singular Stieltjes measure
`d tau`, as OBC3 shows. Applying a physical-time kinetic Brownian theorem
to the du measure would therefore remain invalid.

The new endpoint bounds OBC13/OBC15 avoid that mismatch by evaluating a
fixed physical terminal through OBC5 and using a deterministic-direction
martingale barrier. Their remaining quantitative loss is explicit: they
give a structural positive exponent, generally below the spatial or
phase dimension. They do not provide the relative uniform integrability
or the common-position conditional velocity statement needed to finish
the exact target.
