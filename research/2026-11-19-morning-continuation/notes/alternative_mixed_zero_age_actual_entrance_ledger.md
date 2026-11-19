# Mixed zero-age shear on an actual entrance/source ledger

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **MSE32**, version 1.
Status: actual positive-focus construction with its nonzero entrance,
and an exact paired-defect identity. No zero-age normalization closure
or impossibility theorem is asserted.

This continues QAF32 `dd612080a9f6c85355ad096caeb410f610eb2e4b`, ITS32
`7267e72b1ebdb36101e4bb68ffa85173ea8f2297`, PAF32
`4eedf810cbf74603c5b38d880a1a2b2c89bec46a`, and VSG32
`d886512797f8cd866949ad27751d2138b5a099c5`. Their full statements were
read. The question is whether the large deterministic outgoing shear
can be paid by original curvature on a genuine time history, rather
than bounded pointwise.

## 1. A shifted focus gives a genuine law, with a priced entrance

Retain PAF's exact common FAN family and original anchor martingale
inputs, but let the selected age be ZERO. Thus

    W(0,z_i)=i,       D_(A,0)(z_1-z_0)=1,
    |W(t,z)-W(t,z')|<=F(D_(A,tau)(z-z'),tau)
                                      for every tau>=0.

Use the same k=1+sigma, N=8, beta=theta alpha and quadratic F as
PAF. Fix a positive h<=epsilon with A^k h<=1. Build exactly the
PAF barriers with physical focus h, but without dividing by F(1,h):

    B_i^h(t,z)=F(psi(D_(A,h-t)(z-zbar_i(t))),h-t),
    G_i^h=B_(1-i)^h-1+C_* alpha t,
    h_i^h=[i+(1-2i)W+G_i^h]/alpha.                 (MSE1)

The PAF predicted-anchor expectation, with observation age h-t
frozen while the original path runs, proves h_i^h>=0 on [0,h].
Its full original source is bounded above by the same structural
constant C0: the material barrier derivative is nonpositive and
all velocity directions have A^k(h-s)<=1. This is an actual
source construction, not a propagation claim for a backward PDE.

Writing xi=x_1-x_0 and zeta=c_1-c_0, both own births are

    beta_ent(h)=[F(D_(A,h)(xi,zeta),h)-1]/alpha>=0.  (MSE2)

The inequality follows from the exact common sharp family at the
selected birth. For small h the inner flattening is inactive at
this pair. QAF gives the exact rate

    beta_ent(h)/h -> S/alpha,
    S=(alpha A^k/k)q^(N-k)p cos(angle(xi,zeta)),
    p=|zeta|, q=A|xi|^(1/k), p^N+q^N=1.            (MSE3)

The quadratic age penalty contributes only o(h) to the normalized
entrance at fixed parameters. The mixed shear term remains.

## 2. The same law's curvature budget already contains that entrance

Apply the actual synchronous constant-row winner construction VSG
to the two fields MSE1, with b=1, on a horizon T<=h/2. Its complete
budgets, including both original curvatures, satisfy

    B_0(T)+B_1(T)
          <=4 beta_ent(h)+C T+C T^(2/sigma).         (MSE4)

For classical native approximants, beta_ent is replaced by
beta_ent+2delta_j/alpha, the source by the displayed original
residual/cutoff correction, and the true exit is retained. All
parameters alpha,A,epsilon,h,T are fixed before j tends to infinity.
The source and full-tail passage are exactly PAF/VSG's; no new
center-to-original substitution occurs.

At the retained original contacts the full barrier action is
O(alpha), so the same actual law also satisfies

    E int_0^T A_W(original contact)dt
          <=C alpha[beta_ent(h)+T]+o_j(1),
    E int_0^T |T W_j|(original contact)dt
          <=C alpha[beta_ent(h)+T]+o_j(1).           (MSE5)

These are genuine ordinary-time costs. They already include the
entrance in MSE2. Using MSE5 to declare that same entrance paid a
second time would be circular unless a new signed absorption or
strict surplus estimate is proved.

For example, take T=h/2 and q^k+A^k h sufficiently small for the
same-velocity receiving radius d_* in PAF. At each fixed parameter
set choose h small enough that beta_ent(h)+T is below the fixed
VSG good-time threshold. Then the true receiving mass is at least
cT, and its actual height payment yields

    cT{[1-2^(theta alpha/2)d_*^((1-sigma theta)alpha)]/alpha
                                                    -2c_b}
                     <=C[beta_ent(h)+T].            (MSE6)

Dividing by T retains beta_ent(h)/T, whose limiting value is
2S/alpha. Reducing h alone does not decrease it. A moving choice
of d_* or anisotropy must still satisfy the real initial geometry;
it cannot simply be chosen after discarding this term.

## 3. Exact paired-defect identity on one actual constant-row history

The following elementary identity locates what an actual-time
replacement of the deterministic shear must additionally control.
First take a fixed smooth exact profile with its global sharp
zero-age modulus and original equation

    T W+L_(k_i)W=0

at both source states. Run a genuine synchronous constant-row pair

    C_i(t)=c_i+L_t,
    X_i(t)=x_i+t c_i+int_0^t L_s ds,

with one full q0-stable noise. This pair is specified independently
of W; unlike VSG, its spatial velocities are exactly C_i. Define

    B_A(xi,zeta)=D_(A,0)(xi,zeta)^alpha,
    R_t=W(t,Z_1(t))-W(t,Z_0(t)),
    D_t=B_A(xi+t zeta,zeta)-R_t>=0.                 (MSE7)

The nonnegative D_t is the actual sharpness defect. Initially D_0=0.
Write delta_w^2 W_i for the original paired receiving increment at
Z_i(t). Since the relative center noise cancels identically,
Dynkin's formula gives

    [B_A(xi+T zeta,zeta)-1]/alpha
       =E D_T/alpha
        +(1/(2alpha))E int_0^T int
            [(q0-k_1)delta_w^2 W_1
                  -(q0-k_0)delta_w^2 W_0]nu(dw)dt. (MSE8)

This is an exact SAME-law identity. The extra defect has a positive
sign. Merely taking absolute values in its curvature integral does
not upper-bound the left side unless E D_T is paid as well.

At native classical stages use the true common exit and its literal
postvalue in MSE8. The left side then has the actual stopped time,
the equation residuals remain explicitly bounded by their two time
integrals, and the exit defect is not silently declared nonnegative
outside the approximation box. At fixed alpha,A,T the subcritical
tail/maximal-moment bounds remove those true-exit terms as j tends
to infinity. An interior approximation error of 2delta_j is retained
until that limit. No derivative or generator is assigned directly
to the continuous native field.

## 4. Even a common original row leaves an actual defect fraction

At an interior research-time sharp-pair maximum, ITS gives

    S=-(L_(k_1)W_1-L_(k_0)W_0).                    (MSE9)

Suppose for this calculation the two original rows equal the same
constant k0. Let L_1 denote the unweighted stable generator. Then
S=-k0(L_1 W_1-L_1 W_0). At the sharp pair, synchronous jumps keep
B_A fixed, and their deficit is nonnegative by the common modulus.
The initial expected rates in MSE8 are therefore exactly

    d(E D_t)/dt at 0 = (q0/k0)S,
    d(E R_t)/dt at 0 = (1-q0/k0)S.                  (MSE10)

Their sum is the deterministic barrier growth S. This is a consistency
calculation, not a construction of an arbitrarily bad native profile.
It shows why a signed curvature interpretation need not remove the
whole entrance: a genuine nonnegative sharpness defect can carry a
fixed fraction. The coupled history must account for that fraction.

## 5. Exact remaining paid-entrance obligation

The deterministic action difference in MSE9 is evaluated at one exact
sharp pair. It is not automatically an occupation cost of the actual
law in MSE5 or MSE8. In addition, CPB's inherited O(alpha) curvature
budget used its original unit-sharp AHB range. A newly amplitude- or
anisotropy-normalized FAN profile must verify that range/source input
again; a crude isotropic bound with factor A^alpha or 1/M_A does not
retain its original constants. MSE1--5 avoid that import by building
their own actual fields and paying their own entrance.

A useful next theorem would estimate the actual sharpness-defect term
and signed receiving integral together, or provide a source-preserving
entrance whose positive shear charge is strictly absorbed by a reserve
not already used in MSE4. The displayed identities neither provide
that theorem nor exclude it. They supply the precise actual-time
objects and parameter order that such a theorem must control.
