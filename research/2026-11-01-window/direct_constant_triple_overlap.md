# Constant kinetic marginal overlap replaces a polar triple diagonal

Date: 2026-11-02. Author: `/root/direct_route/audit_ock`.
Status: proved reference-channel fact and logarithmic comparison input.
The transfer from the rough-row contact inequalities is not completed.

## CTO1. The two constant channels have overlapping physical marginals

Use ETC's synchronous and opposite channels, each of intensity
lambda/2. In center/separation phase coordinates `(Z,D)`, their
constant kinetic evolutions are independent and each has stable
velocity amplitude lambda/2. Choose the backward transport sign
`X'=-V`; changing this common sign does not affect any conclusion.

At a fixed lag h>0, the center Z has amplitude lambda/2, while each
endpoint Z+D or Z-D has amplitude lambda. The latter statement uses
only that the sum or difference of independent equal isotropic
stable noises has the sum of their amplitudes. Their initial phases
are respectively z and z+d,z-d.

Let p_0,p_+,p_- denote these three physical phase densities at the
lag, and put `p_bar=(p_++p_-)/2`. If the initial separation obeys

    |Y|<=C_0 h^(1+1/sigma),    |H|<=C_0 h^(1/sigma),

then

    theta:=integral min(p_0,p_bar) >= theta_0>0,      (CTO1)

where theta_0 depends only on the structural parameters and C_0.
It is independent of the initial center by Galilean translation.

Here is an elementary positivity justification. The constant kinetic
Fourier exponent is `a integral_0^h |eta-r xi|^sigma dr`; affine
coercivity makes its exponential integrable, giving a continuous
bounded density. Represent each isotropic stable velocity jump as
a Gaussian with covariance 2qI under the positive mixing intensity
`c q^(-1-sigma/2)dq dt`. Conditional on the clock, the terminal phase
is Gaussian with covariance the sum of `2q(-rI,I)(-rI,I)^T`.
There is a positive-probability event with one fixed-size clock
jump in each of two separated time bands, no larger unwanted jumps,
and bounded total remaining q. On that event its phase covariance
lies between two positive scalar matrices: the separated time bands
make the lower bound nondegenerate. The conditional Gaussian
density is then bounded below on every fixed compact phase ball.
This proves a uniform compact lower bound for each of the three
densities. Their centers remain in a common rescaled compact set,
so integration on one common ball proves CTO1. Kinetic scaling
removes h from the constants.

## CTO2. Positive probability of a strict shared-function deficit

For ANY single measurable f with -1<=f<=1, evaluated at this one
terminal physical time, define

    A=f(Z+D)+f(Z-D)-2f(Z).

Then

    E A =2 integral f(p_bar-p_0)
             <=2 integral |p_bar-p_0|=4(1-theta).   (CTO2)

Since `0<=4-A<=8`, this implies

    P(A<=4-2theta)>=theta/4.                        (CTO3)

Indeed `E(4-A)>=4theta`, whereas if that probability is p the same
expectation is at most `2theta+8p`. This yields the displayed bound.

This is a full positive-probability receiving event for every same
f. It does NOT require the reference process to hit Y=H=0 or an
endpoint-center collision submanifold; those codimension targets
cannot be treated as ordinary positive-measure targets.

A local version follows by retaining a nonexit event. Its lost
probability is subtracted from theta/4. For buffered starting
phases, a sufficiently short structural h makes the velocity-exit
probability small by the stable maximal estimate; while velocities
stay bounded, spatial displacement is bounded by h times that bound.
The initial separation can be chosen smaller afterward. No change
of the original physical row or f is implied by using this constant
reference channel in a comparison calculation.

## CTO3. A strict logarithmic HEIGHT contraction

Let 0<delta<=1 and B=log(1/delta). For two physical endpoint laws
with overlap theta, define

    F_0=-log(1-f+delta),    F_1=-log(1+f+delta).

Each F_i<=B. On the common part of the two phase laws, use

    (1-f+delta)(1+f+delta)
                =(1+delta)^2-f^2>=delta(2+delta),
    F_0+F_1<=B-log(2+delta)<=B.

Splitting both laws into their common and residual parts gives

    E F_0(Z_0)+E F_1(Z_1)<=(2-theta)B.              (CTO4)

For the triple channels above, the sum of endpoint high-deficit
logs plus twice the center low-deficit log consequently has
expectation at most `(4-2theta)B`. Alternatively CTO3 gives

    E[-log(4-A+delta)]<=(1-theta/4)B+C_theta.        (CTO5)

These are strict fractions of the possible logarithmic height,
uniformly over arbitrary bounded measurable f. They use the same
f in all marginals and do not assert a density for the rough actual
law.

## CTO4. The concrete reference-comparison obligation

At a smooth log contact, the exact nonlinear log collision obeys
`1-exp(F-F')<=F'-F`. Thus one may retain a constant lower channel
as its LINEAR reference generator, while LVR bounds the positive
parts of unmatched actual rows by a constant times the separate
velocity contact curvatures to power sigma/2. Source terms remain
their exact `H/U` quantities.

This suggests comparing an order-B strict height gap from CTO4 with
a sublinear order-B^(sigma/2) residual cost. It is not yet a proof.
For the direct heat-semigroup barrier started from arbitrary bounded
log data, a typical velocity Hessian bound at elapsed time t is
`C B t^(-2/sigma)`. LVR then permits a residual debt of size

    C B^(sigma/2) integral_0^h dt/t,

which is not a finite uniform estimate. A positive initial smoothing
cutoff gives a logarithm of that cutoff, and no cutoff-independent
payment has been established. Likewise an ETC inequality available
only in a near-ceiling band cannot simply be promoted to a global
linear subsolution.

The remaining problem is an actual comparison/barrier construction
that retains the strict shared-marginal height gain while paying this
initial layer, all contact defects and boundaries, and the displayed
source terms. CTO supplies the positive receiving-mass algebra; it
does not silently assume that transfer.
