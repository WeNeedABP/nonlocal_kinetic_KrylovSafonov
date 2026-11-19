# Exact sharp-birth curvature, original time constraint, and the shear debit

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **SBB32**, version 1.
Status: proved elementary classical sharp-contact refinement. It gives a
necessary original-equation constraint on static native diagnostics. It
does not supply a history estimate or pass a classical maximum through an
unspecified approximation.

## 1. Scope and provenance

Use the repository's research-time equation

    (partial_t+v.grad_x)W + L_k W = e,
    L_k W(z) = (1/2) int k(z,w) delta_w^2 W(z) nu(dw),
    lambda <= k <= Lambda,    nu(dw)=|w|^(-d-sigma)dw.

All integrals below include the full mark range. At the time being tested,
W is classical and has the exact global same-time sharp modulus. Its
two anchors have gap one and unit separation in the stated gauge. A
smooth majorant Phi of the modulus touches at that relative anchor.
For a time maximum we require an actual classical maximum, rather than
merely locally uniform convergence to a sharp limiting profile.

Inputs, inspected in their precise scope:

* MAP29, `research/2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md`,
  blob `e9f02d2a93d73c5b5c2eb4af031deccbac603d63`: its unit-anchor
  majorant B_alpha, full absolute stable action O(alpha), and exact
  opposite-anchor zero-birth marginal slacks.
* ITS32, `alternative_interior_sharp_pair_time_sign.md`, blob
  `7267e72b1ebdb36101e4bb68ffa85173ea8f2297`: the original time sign
  S=L_low-L_high, and the absence of a general upper bound on positive
  anisotropic shear.
* AHB, `research/2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
  blob `1f03dfed40ed048469ae409ca9921d6bc36be82c`: already proves
  actual all-horizon original-martingale square work and sign-controlled
  absolute-curvature budgets from the ancient sharp geometry. This note
  does not claim either of those history results as new.

The additional calculation here is the exact pointwise connection among
the two original actions, the full absolute curvatures, and the shear at
a classical sharp birth. Its use is to exclude a static calibration
which violates the original time constraint. It is not a replacement for
the actual-history signed endpoint estimate.

## 2. Two all-mark inequalities at the exact sharp pair

Write z_i=(x_i,v_i), W(z_0)=0, W(z_1)=1,
xi=x_1-x_0, zeta=v_1-v_0, and

    a_i(w)=delta_w^2 W(z_i),
    b(w)=delta_w^2 Phi(xi,zeta),
    Y(w)=(a_0(w))_-+(a_1(w))_+.

Here the mark in Phi changes only zeta. Opposite-anchor comparisons give

    a_0(w) >= -b(w),       a_1(w) <= b(w),
    Y(w) <= 2 |b(w)|.                                      (SBB1)

For example W(z_0+(0,w)) >= 1-Phi(xi,zeta-w), and the
corresponding inequality with -w gives the first statement. The high
anchor is bounded above by the majorant from the low anchor.

The exact global same-time modulus also applies after translating BOTH
velocities by the same w. Their relative point does not change. Hence

    W(z_1+(0,w))-W(z_0+(0,w)) <= 1,
    a_0(w)-a_1(w) >= 0.                                   (SBB2)

This holds for any relative pair, including different original
velocities. It is stronger than two unrelated one-anchor comparisons.

Suppose the touching majorant has full absolute action

    int |b(w)| nu(dw) <= C_Phi alpha.                       (SBB3)

MAP29 proves this for its ordinary unit gauge, uniformly in the anchor.
It also holds for an anisotropic spatial rescaling at zero focus age,
since velocity marks do not change that fixed spatial argument. A
different focused geometry must retain its actual mark map and constant;
(SBB3) is not asserted for arbitrary unbounded focus directions.

## 3. Full curvature is controlled by the original action difference

Let

    D_L = L_(k_0)W(z_0)-L_(k_1)W(z_1),
    A_i = int |a_i(w)| nu(dw).

Set X=(a_0)_+ + (a_1)_-. Ellipticity gives the exact estimate

    2 D_L >= lambda int X nu - Lambda int Y nu.

Since A_0+A_1=int(X+Y)nu, it follows that

    lambda (A_0+A_1)
        <= 2 D_L + (Lambda+lambda) int Y nu
        <= 2 D_L + 2(Lambda+lambda) C_Phi alpha.            (SBB4)

No equality or relation between the two original rows is needed. In
particular the right side is automatically nonnegative. Combining
(SBB2) with the same calculation also yields

    lambda int (a_0-a_1) nu
        <= 2 D_L + (Lambda-lambda) int Y nu.                (SBB5)

The left side of (SBB5) is the full weighted loss of common-shift
sharpness. These statements use the original PDE actions, not an
arbitrary posterior-optimal row.

## 4. The time maximum supplies the signed shear constraint

Assume the same-time pair expression

    W(t,z_1)-W(t,z_0)-Phi(x_1-x_0,v_1-v_0)

has a local maximum zero over time and the two spatial anchor variables.
At the tested pair, both spatial gradients of W equal grad_xi Phi. Put

    S = zeta . grad_xi Phi(xi,zeta).

The equation gives

    partial_t(W(z_1)-W(z_0)) = -S + D_L + e_1-e_0.         (SBB6)

At an interior time maximum this derivative is zero. At the initial
endpoint of an available future research-time interval, it is at most
zero. Consequently, respectively,

    D_L = S-(e_1-e_0),   or   D_L <= S-(e_1-e_0).          (SBB7)

In particular, with |e_i|<=epsilon,

    A_0+A_1 <= C alpha + (2/lambda) S_+
                              + (4/lambda) epsilon.       (SBB8)

For the ordinary MAP unit gauge, |S|<=C alpha already follows from its
global bound |v.grad_x B_alpha|<=C alpha. Thus the classical exact
ordinary unit sharp birth has A_0+A_1<=C alpha+C epsilon, for every
relative pair. The explicit S term is needed for the anisotropic/focused
selection of QAF32, where positive shear can be large. It does not
contradict ITS32: (SBB4) explains precisely how large positive shear is
accompanied by large original curvatures, rather than bounding it away.

If Phi itself varies in time, the same formulas hold with S replaced by
partial_t Phi+zeta.grad_xi Phi. A terminal endpoint with only past
research times has the opposite one-sided time inequality and is not
covered by the upper bound in (SBB7).

For a pure spatial pair with common original velocity, S=0, regardless
of a spatial anisotropy. At an interior maximum the original actions
are equal up to e_1-e_0; at a future boundary maximum the necessary
constraint is L_low-L_high<=2 epsilon. A static diagnostic with
L_low-L_high bounded positively away from zero cannot be such a birth.

## 5. Pure spatial native lower room at every mark

For the ordinary pure spatial unit pair the exact unsmoothed opposite
barrier is especially simple:

    b_alpha(w)=(1+|w|^8)^(alpha/8)-1 >= 0,
    W(x_0,v_0+w) >= -b_alpha(w),
    W(x_1,v_0+w) <= 1+b_alpha(w).                          (SBB9)

Thus a_0>=-2b_alpha, a_1<=2b_alpha, and int Y nu<=4 int b_alpha nu.
For alpha below a fixed ceiling smaller than sigma,

    b_alpha(w)<=C alpha |w|^8                    (|w|<=1),
    int b_alpha(w) nu(dw)<=C alpha.                        (SBB10)

The inner estimate follows by differentiating the power in alpha; the
outer integral follows from alpha log(2+|w|)(1+|w|)^alpha and a fixed
exponent strictly below sigma. These lower-room bounds must be retained
when imposing the original-action constraint in a discrete diagnostic.
Without them arbitrarily small negative receivers at ultrafine marks
can change the action with negligible bounded-exponential loss. Such a
construction need not respect the exact sharp native geometry.

## 6. Why the birth estimate does not automatically integrate in time

At a pair which is not exactly sharp, put

    D=Phi(xi,zeta)-(W(z_1)-W(z_0)) >= 0.

The same opposite-anchor comparisons only yield

    a_0 >= -delta_w^2 Phi-2D,
    a_1 <=  delta_w^2 Phi+2D,
    Y <= 2|delta_w^2 Phi|+4D.                              (SBB11)

The last constant in w has an infinite stable integral near zero.
Even an actual bound E D=O(alpha t), such as the related MAP marginal
slack bound, cannot be inserted into the full mark integral without
paying a small-mark scale.

At a fixed smooth classical stage with |a_i(w)|<=C_j|w|^2 for |w|<=1,
splitting at 0<rho<=1 gives only

    int Y nu <= C alpha+C D rho^(-sigma)
                                +C C_j rho^(2-sigma).     (SBB12)

Optimizing rho when D/C_j<=1 gives

    int Y nu <= C alpha+C C_j^(sigma/2) D^(1-sigma/2).     (SBB13)

The stage-dependent factor must not be suppressed in a native limit.
On the exterior marks alone the exact debit is C D rho^(-sigma).

For illustration, along two deterministic free flights with fixed
velocities the deficit satisfies the exact identity

    D'(t)=S(t)-D_L(t)-(e_1-e_0),
    int_0^T D_L(t)dt
      =Phi(xi+T zeta,zeta)-Phi(xi,zeta)
            -D(T)+D(0)-int_0^T(e_1-e_0)dt.               (SBB14)

This does exhibit a favorable terminal deficit and a true shear
boundary term. Using it in (SBB4), however, still requires control of
int int Y, whose nonsharp defect is precisely (SBB11)--(SBB13).
Free flights are not the actual source laws. Under a genuine coupled
jump law, the corresponding compensators and its actual boundary and
exit terms must additionally be retained.

Accordingly, (SBB4)--(SBB10) are a rigorous birth-only diagnostic and
identify which original curvature resource is absent from the previous
static negative snapshots. They do not prove ECF22, the ODP32 constrained
history gate, or unrestricted kinetic Holder regularity.
