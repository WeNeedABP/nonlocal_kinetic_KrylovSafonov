# Velocity-fiber flattening at an actual kinetic power contact

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: written auxiliary derivation, author-checked; separate review requested.
The complete target remains unresolved. This result extracts a quantitative
pointwise-in-(t,x) consequence of an actual doubled contact. It does not assert
velocity flatness on a neighborhood, nor a new Holder estimate.

The relevant predecessors are `actual_holder_contact_20261026.md` (AHC),
`doubled_contact_global_cost_holder_bridge_20261026b.md` (DCB), and the scalar
flatness theorem CR/DFM. AHC keeps a spatially maximized pair envelope. Here
the hypothesis is an ACTUAL full phase contact for an explicit kinetic power;
no auxiliary envelope maximizer is substituted for it.

## VFC1. Contact and local equation hypotheses

Write sigma=2s in (0,2), p=1+sigma, and fix

    0 < beta <= beta0 < min(1,sigma).

Set

    rho(Y,W) = (|Y|^2+|W|^(2p))^(1/(2p)),
    Psi_beta(Y,W) = rho(Y,W)^beta.

Let f satisfy the target equation, with the stated classical regularity and
essential bounds M0=||f||_infinity, H=||h||_infinity, on a neighborhood of
two admitted phase points (t0,x0,v0), (t0,y0,u0). Put

    Y=x0-y0, W=v0-u0, r=rho(Y,W)>0.

Suppose, for some A>0, the function

    f(t,x,v)-f(t,y,u)-A Psi_beta(x-y,v-u)                (VFC1.1)

has a local maximum at the displayed point in all spatial and velocity
variables and in past time up to t0. An interior-time maximum is also allowed.
For some R>0 assume the two receiving velocity balls B_R(v0), B_R(u0)
lie in the classical region with a small open margin, and that the same
contact comparison holds after separately changing v0 to v0+w and
u0 to u0+w for every |w|<R.

Only this finite receiving-ball comparison is needed. Values outside those
balls are retained through the genuine tail bound. In particular no
source--receiver symmetry of the kernel is assumed.

Define the nonnegative contact deficits

    D_x(w)= A[Psi_beta(Y,W+w)-Psi_beta(Y,W)]
                   -[f(t0,x0,v0+w)-f(t0,x0,v0)],

    D_y(w)= A[Psi_beta(Y,W-w)-Psi_beta(Y,W)]
                   +[f(t0,y0,u0+w)-f(t0,y0,u0)].

They are nonnegative for |w|<R, and are O(|w|^2) at zero by the velocity
stationarity of the actual contact.

Then

    integral_{|w|<R} [D_x(w)+D_y(w)] |w|^(-d-sigma) dw
       <= C [beta A r^(beta-sigma)+H+M0 R^(-sigma)].      (VFC1.2)

The constant depends only on d,sigma,lambda,Lambda,beta0, and not on beta,
A, r, R, the source representatives, or any derivative norm of f.

## VFC2. Uniform small-exponent profile estimate

The elementary estimates needed for VFC1 are

    |W dot grad_Y Psi_beta(Y,W)|
                              <= C beta r^(beta-sigma),  (VFC2.1)

    integral |delta_w^2 Psi_beta(Y,W)| |w|^(-d-sigma) dw
                              <= C beta r^(beta-sigma),  (VFC2.2)

and, for every fixed b>0,

    r^(-d) integral_{|w|<b r}
       |Psi_beta(Y,W+w)-Psi_beta(Y,W)| dw
                              <= C_b beta r^beta.       (VFC2.3)

The same holds with W-w. Constants are uniform for beta in (0,beta0].
The absolute first-increment integral in VFC2.3 is UNWEIGHTED; replacing
it by the singular Levy weight would be invalid at sigma>=1.

Here are details including the possibly singular zero of the profile.
Kinetic homogeneity reduces to r=1. Then |Y|,|W|<=1 and

    |Y|^2+|W|^(2p)=1.

Differentiation gives

    grad_Y Psi_beta=(beta/p) rho^(beta-2p) Y,

which proves VFC2.1. On |w|<c, with a small structural c, rho(Y,W+w)
stays uniformly away from zero; its velocity Hessian is bounded by C beta.
The centered difference is therefore bounded by C beta |w|^2.

On a bounded annulus in w, use

    |q^beta-1| <= beta |log q|                 (0<q<=1),
    |q^beta-1| <= beta q^beta0 log q           (q>=1).

If |Y| has a fixed lower bound, q=rho(Y,W+w) also has one. Otherwise |W|
has a fixed lower bound, and the only possible profile zero occurs near
w=-W, away from w=0. Since rho(Y,W+w)>=|W+w|, its negative logarithm is
bounded by log_+(1/|W+w|), whose integral over bounded sets is uniformly
finite in every dimension d>=1. The Levy weight is bounded in that
neighborhood because |W| is bounded below.

For |w|>3, rho(Y,W+w) is comparable to |w|. The preceding positive-log bound
is integrable against |w|^(-d-sigma), since beta0<sigma. Adding the two
increments proves VFC2.2. The identical logarithmic argument without a Levy
weight proves VFC2.3, including the possible single zero. These are absolute
integral estimates, not a claimed sign for the full pair generator.

## VFC3. Proof of the deficit bound, with the essential-norm interface

For a center z with B_R(v) inside the classical region, define the truncated
increment-even extremals

    P_R^+ f = (1/2) integral_{|w|<R}
       [Lambda (delta_w^2 f)_+ - lambda (delta_w^2 f)_-]
                           |w|^(-d-sigma) dw,

    P_R^- f = (1/2) integral_{|w|<R}
       [lambda (delta_w^2 f)_+ - Lambda (delta_w^2 f)_-]
                           |w|^(-d-sigma) dw.

They are continuous in the center on a smaller compact neighborhood: local
second velocity derivatives dominate the small increments, and the receiving
balls lie in the classical region. At almost every source fiber, the genuine
outer integral has absolute value at most C Lambda M0 R^(-sigma).
The original equation and the essential source bound therefore imply

    T f <= P_R^+ f + H + C Lambda M0 R^(-sigma),
    T f >= P_R^- f - H - C Lambda M0 R^(-sigma)

almost everywhere, hence everywhere by continuity of the remaining terms.
Thus no prescribed exceptional h value is evaluated at the contact.

Choose the minimizing or maximizing even coefficients realizing the two
truncated extremals, and call them k_x,k_y. They lie between lambda and
Lambda. Velocity stationarity gives the cancellation of the first-order
increments. Consequently

    P_R^+ f(x0,v0)-P_R^- f(y0,u0)
       = A L_(k_x) Psi_beta(Y,W)
          + A L_(k_y) Psi_beta(Y,W)
          - integral_{|w|<R} [k_x(w)D_x(w)+k_y(w)D_y(w)]
                                      |w|^(-d-sigma) dw.

Both profile operators use the symmetric second difference in W; the sign
change W-w in the second one is immaterial because k_y is even.
At the spatial contact both gradients of f equal A grad_Y Psi_beta.
At a past-time maximum, the one-sided derivative of the f difference is
nonnegative. Hence

    T f(x0,v0)-T f(y0,u0)
                              >= A W dot grad_Y Psi_beta.

Combining the three displays, using k_x,k_y>=lambda, and applying VFC2.1--2.2
proves VFC1.2. This proof uses frozen extremizing kernels only to evaluate
a pointwise inequality; it constructs no coupled process and imposes no
continuity on the actual kernels.

## VFC4. Quantitative flattening of the two actual receiving fibers

Fix b>0 and assume b r<R. Then VFC1.2--VFC2.3 imply

    average_{|w|<b r}
       |f(t0,x0,v0+w)-f(t0,x0,v0)|
       + |f(t0,y0,u0+w)-f(t0,y0,u0)|
       <= C_b [beta A r^beta
                 + H r^sigma + M0 (r/R)^sigma].          (VFC4.1)

Indeed each absolute f increment is at most its nonnegative deficit plus
A times the absolute profile increment. On the ball |w|<b r,

    integral D_i(w) dw
       <= (b r)^(d+sigma)
            integral D_i(w)|w|^(-d-sigma) dw.

Divide by |B_(br)| and use the proved estimates. This gives an averaged
velocity-flatness bound at the TWO ACTUAL physical source positions, not at
other maximizers of a spatial envelope.

For every threshold eta>0, Markov's inequality therefore bounds the fraction
of receivers whose increment exceeds eta A r^beta by

    C_b eta^(-1)
      [beta + H r^(sigma-beta)/A
                  + (M0/(A r^beta))(r/R)^sigma].          (VFC4.2)

In a normalized small-exponent contact with A r^beta=1, vanishing normalized
source and vanishing divided outer tail, almost all velocities in each fixed
receiving ball retain the corresponding endpoint color as beta tends to zero.

## VFC5. What is still missing

This supplies neither CR/DFM's premise nor the original target.

* VFC4 is an average bound on two specified fibers. CR/DFM require a supremum
  oscillation bound on every fiber throughout an open time-space region.
* The two fibers are at different spatial positions. Their good receiving
  velocities cannot be identified with a common same-time spatial overlap.
* An approximate maximizing pair cannot replace VFC1's actual differentiable
  contact without recording the localization and source errors.
* Turning a single contact into a parabolic family of interior spatial winners
  is precisely the AHC artificial-boundary/diagonal problem.
* The profile generator was bounded in absolute value by C beta. Its optimized
  signed generator is not asserted to be negative; the saved high-contrast
  global-cost obstructions remain untouched.

An executable next test is to derive a neighborhood version of VFC4 with an
error smaller than the spatial transport signal, using actual localized
contacts rather than changing the winning spatial pair silently. A uniform
velocity regularity or a valid original-law hitting estimate would also
provide a bridge, but neither is supplied here.

## VFC6. The average-to-supremum shortcut is false uniformly as beta -> 0

The loss just described has a sharp elementary model. On R^d put

    q_beta(z) = (1-|z|^beta)_+.

Then 0<=q_beta<=1, [q_beta]_(C^beta)<=1, and exact radial integration gives

    integral q_beta = |B_1| beta/(d+beta),
    integral q_beta^2 = |B_1| 2 beta^2/[(d+beta)(d+2beta)].

Let eta be a nonnegative smooth unit-mass mollifier supported in B_1, set
a_beta=exp(-1/beta^2), and Q_beta=q_beta*eta_(a_beta). Convolution preserves
the C^beta seminorm and the first integral, and Jensen bounds the second
integral by the displayed value. Yet

    Q_beta(0) >= 1-a_beta^beta = 1-exp(-1/beta) -> 1.

Thus even smooth uniformly C^beta functions can have L1 size O(beta),
L2 squared size O(beta^2), and a supremum tending to one. A uniform C^beta
bound cannot upgrade VFC4 to uniform fiber flatness as beta tends to zero.

For a receiving-hole version, fix e in S^(d-1), use

    F_beta(v)=1-Q_beta(v-3e),

and observe F_beta(0)=1 for all sufficiently small beta. Every changed value
lies a fixed positive distance from v=0. Therefore

    integral |F_beta(w)-F_beta(0)| |w|^(-d-sigma) dw = O(beta),
    integral |F_beta(w)-F_beta(0)|^2 |w|^(-d-sigma) dw = O(beta^2),

while the fiber oscillation tends to one. With a second fiber identically zero
and |Y|=1, these fibers even satisfy the full receiving comparison

    F_beta(v)-0 <= Psi_beta(Y,v-u)

for all v,u, with equality at v=u=0. This is because F_beta<=1 and
Psi_beta(Y,W)>=1. Hence the pair-contact inequality alone does not eliminate
the narrow receiving hole.

This is an obstruction to a proposed inference from contact data and average
budgets. No time-space solution or uniformly bounded-source target
counterexample is asserted. The PDE near the narrow hole would still have
to be checked, and no such check is supplied.


