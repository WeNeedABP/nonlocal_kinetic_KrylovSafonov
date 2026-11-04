# A macroscopic endpoint set can carry the full Gibbs height debt

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Abbreviation: GEC. Status: exact auxiliary calibration, audit requested.
It does not construct an original nonlocal classical source field.

Inputs: the generic CFL two-branch envelope and the exact SSI
soft-extremum transport/Jacobian identity. This note tests the specific
idea of paying the extra height by averaging its logarithmic Jacobian
over a small initial spatial ball.

## GEC1. Explicit smooth two-branch flow

Fix M>0, epsilon>0 and horizon T>0. Soften CFL's two affine branches
with the equal two-point Gibbs prior on velocities +1 and -1:

    G_epsilon(t,x)=-Mt+epsilon log cosh(Mx/epsilon),
    beta_epsilon(x)=tanh(Mx/epsilon).

Each original affine branch has zero matching transport derivative.
Direct differentiation of the softened maximum, however, gives

    (partial_t+beta_epsilon partial_x)G_epsilon
       =-M sech^2(Mx/epsilon)
       =-epsilon partial_x beta_epsilon.                (GEC1)

Let X_t solve `X'=beta_epsilon(X)`, `X_0=x_0`. This smooth scalar
flow is strictly increasing in its initial point. Its exact solution
and initial-position Jacobian are

    sinh(M X_t/epsilon)
          =exp(Mt/epsilon)sinh(Mx_0/epsilon),

    J_t=partial_(x_0)X_t
       =exp(Mt/epsilon) cosh(Mx_0/epsilon)
                              /cosh(MX_t/epsilon).      (GEC2)

For the deficit `D_epsilon=-G_epsilon`, integration of GEC1 yields

    D_epsilon(T,X_T)-D_epsilon(0,x_0)
                           =epsilon log J_T.            (GEC3)

Thus the Jacobian term is an actual height difference in this example,
not merely an upper estimate with an unknown sign.

## GEC2. A fixed receiving interval retains a large height loss

Fix `0<a<b<T`. The initial point whose endpoint is `y in [a,b]` is

    x_0(y)=(epsilon/M) asinh[
                exp(-MT/epsilon)sinh(My/epsilon)].       (GEC4)

As epsilon tends to zero at fixed M,T,a,b,

    x_0(y)~(epsilon/(2M))exp[-M(T-y)/epsilon]

uniformly on that interval. Therefore the entire preimage of [a,b]
lies in a positive interval of length at most

    C(epsilon/M)exp[-M(T-b)/epsilon].                    (GEC5)

It is contained in any prescribed initial neighborhood of zero for
all sufficiently small epsilon.

Nevertheless, GEC2 gives uniformly for `y in [a,b]`,

    epsilon log J_T(x_0(y)) -> M(T-y).                   (GEC6)

Indeed the first logarithm in
`MT+epsilon log cosh(Mx_0/epsilon)-epsilon log cosh(My/epsilon)`
tends to zero and the last term tends to My. In particular,
the height debit on the whole fixed receiving interval is at least
`M(T-b)/2` for small epsilon. Taking, for instance,
`epsilon=1/M` as M tends to infinity preserves the same conclusion
with a diverging lower bound.

The receiving interval has Lebesgue length b-a independent of both
parameters, while its initial preimage is exponentially small.
An estimate of the initial-source mass on which `epsilon log J_T`
is large therefore does not control the Lebesgue measure of its
receiving image. Weighting by the expanding Jacobian reverses that
small-source conclusion.

## GEC3. Exact limitation

The smooth endpoint map here has every intermediate endpoint and
the ordinary scalar monotonicity needed for an unconstrained degree
argument. The required finite-height budget fails on a macroscopic
set of those endpoints. Thus neither continuous softening nor small
initial-source measure supplies the missing viable endpoint coverage.

This remains a generic envelope calculation. Its two affine branches
have not been realized as a globally bounded original nonlocal
classical solution with the native source and future-buffer bounds.
The original receiving/source conditions could exclude it. It is
not a counterexample to FLR/CFE or to the target estimate; it identifies
the precise extra source-controlled payment needed by this proposed
Gibbs/Jacobian route.
