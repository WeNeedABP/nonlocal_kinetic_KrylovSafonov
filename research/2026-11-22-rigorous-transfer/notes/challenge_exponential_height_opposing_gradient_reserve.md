# Exponential source completion and the opposing-color derivative mode

Date: 22 November 2026 UTC. Author: `/root/proof_challenge`.
Identifier: **EXR35**.
Status: **exact local-current diagnostic; independent audit requested**.

This records an algebraic limitation of the current fixed-beta
exponential-height proposal. It is consistent with the archived
exponential-power height calculation, exact
**05849fb276f73f7753f3a000b67ddba486132df4**, at
`research/2026-11-20-duality-regularisation/notes/challenge_logconvex_exponential_power_height.md`.
That source already shows the loss of a uniform strict curvature margin
for exponential height decay. The calculation here makes the missing
COLOR derivative direction explicit and tests whether Gaussian
backprojection alone restores it. It does not rule out using the full
native nonlocal source or complementary-height structure.

## 1. Exact exponential completion at one source

Let g=exp(-beta F), with beta>0. For a positive weak test phi, the
source-completed jump contribution, after cancelling the sender tangent
against beta*A F, is

    g(z)[exp(-y)phi(z+w)-phi(z)+y phi(z)],
    y=beta(F(z+w)-F(z)).                               (X1)

Its minimum over y is

    g(z)phi(z) log(phi(z+w)/phi(z)).                    (X2)

The true receiver height cannot be selected separately for each
observation output. Here phi is already the backprojected weak test,
so X2 describes a legitimate scalar comparison without revealing the
output. It does not say the actual field attains that comparison.

For the local generator Delta_v, the corresponding exact expression
before minimizing the height gradient is

    g[Delta phi-2 beta grad F dot grad phi
                       +beta^2 phi |grad F|^2].       (X3)

Completing the square gives

    X3 = g[Delta phi-|grad phi|^2/phi]
                +g phi |beta grad F-grad log phi|^2. (X4)

Thus the minimum is `g phi Delta log phi`. The same formula holds
for any fixed positive diffusion matrix, with its quadratic norm.
The convention Delta rather than Delta/2 merely fixes a common factor.

## 2. Which geometric-entropy Fisher directions survive?

Let a_j be positive smooth observed slot densities, with constant
weights omega_j>0 summing to one. Put

    E=product_j a_j^(omega_j),
    T_j=partial E/partial a_j=omega_j E/a_j,
    s_j=grad log a_j,       sbar=sum_j omega_j s_j.

For compact integrations, or after the usual integrable cutoffs, the
ordinary common local diffusion entropy current is

    sum_j int T_j Delta a_j
      =int E sum_j omega_j |s_j-sbar|^2.              (X5)

Suppose the slots in a subset H carry exponential height weights and
their full source completion is minimized as in X4. The penalty
introduced by that minimization is exactly

    sum_(j in H) int a_j |grad T_j|^2/T_j
      =int E sum_(j in H) omega_j |s_j-sbar|^2.       (X6)

Consequently the algebraic reserve remaining from X5 is

    int E sum_(j not in H) omega_j |s_j-sbar|^2.      (X7)

For the two-slot geometric mean sqrt(a0*a1), BOTH slots have heights,
so X7 is identically zero. For the DFG three-slot perspective

    E=P^(1-2p)*a0^p*a1^p,       0<p<1/2,

where only a0,a1 have height weights, the reserve is

    E(1-2p)|sbar-grad log P|^2.                      (X8)

It vanishes on the opposing-color mode

    grad log a0 = -grad log a1,    grad log P=0.

The ordinary color Fisher in X5 is positive on that mode. Hence X8
does not dominate it by a uniform positive constant. This is a
quadratic-form statement, not an assertion that every actual native
population realizes that mode at all outputs.

## 3. Gaussian backprojection supplies a Jensen gap, which can vanish

Let a_j=K_r*nu_j for one symmetric velocity Gaussian, and let
phi_j=K_r*T_j be the actual weak test on the source. The local current
at the sources before height completion is exactly X5. Cauchy gives

    |grad phi_j|^2/phi_j
                <=K_r*(|grad T_j|^2/T_j).           (X9)

Thus applying X4 at sources leaves X7 PLUS a nonnegative Jensen gap.
It would be incorrect to discard that gap when seeking a stronger
native estimate. However Gaussian source/output independence alone
does not make it control the missing color Fisher.

For an exact example in one velocity dimension, take weighted source
atoms of equal mass at -a and +a, with a>0. Their Gaussian observed
densities have affine log ratio:

    log(a1(y)/a0(y))=2a*y/r^2.

For E=sqrt(a0*a1), the two variations are positive exponentials

    T0(y)=(1/2)exp(a*y/r^2),
    T1(y)=(1/2)exp(-a*y/r^2).                         (X10)

Their logarithmic gradients are constant. Hence equality holds in
X9 at EVERY source, and their Gaussian backprojections are again
positive exponentials. In particular `Delta log phi_i=0` exactly.
The minimized completed current is zero, whereas the ordinary
observed color Fisher is strictly positive.

This saturation uses a source-dependent, output-independent local
height gradient `beta grad F_i=grad log phi_i`. It is therefore not
an artifact of choosing a different height for each observed output.
Smooth nonnegative heights can realize these prescribed affine jets
in disjoint small neighborhoods of the two sources, by giving them
a positive own height H and making the neighborhoods sufficiently
small. Their opposite heights can be raised elsewhere to enforce an
arbitrarily large global sum. This realizes the LOCAL jet test, not
the full nonlocal equation: the transition regions and all nonlocal
receivers contribute additional original-source costs.

## 4. Precise limitation and next obligation

The diagnostic rules out obtaining a uniform positive color-Fisher
reserve solely from the exponential scalar completion, positive
homogeneous geometric entropy, and generic Gaussian backprojection.
It does not make an assertion about the complete stable current after
all true receivers and the global native PDE are included. In
particular it is not a target counterexample and does not prove that
the fixed-beta exponential weighting strategy is impossible.

A successful continuation must pay or exploit an extra term that is
absent in X7: the actual height-gradient mismatch square in X4,
the Gaussian Jensen gap under additional native structure, or the
full complementary-height/global-source restriction. It cannot
silently assign the original even stable floor to the Doob row or
claim that source/output independence makes X9 uniformly strict.
