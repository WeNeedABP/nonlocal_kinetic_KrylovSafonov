# Independent audit of nonterminal intrinsic-energy feature transfer

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Candidate: `notes/duality_nonterminal_intrinsic_energy_source_transfer.md`,
exact **28aea332673a59eed08dc214822927325e796e43** (BVE34).
Result: **NO_GAP_FOUND in its stated same-phase, same-row, same-clock,
nonterminal-region scope.** No operational-to-endpoint comparison or
unweighted coercivity is certified.

The complete BVE34 and its complete BVT34 prerequisite
**6f0cae330332ad429858616e5c58915dd793af89** were read. The intrinsic
potential identities IGS34, EBI34 and ICT34 were derived by this
auditor, including the fractional-weight EBI revision
**e2b2fc1165d7b2b8e2425f3ecb103ae3d395a9f1**. The complete FFD34
**73931ea9295ced3453f43d54e14657756b0ed325** was also read.

## 1. Actual intrinsic energy hypotheses

For a bounded positive PMG heat tilt, heat-kernel differentiation
gives |b_s|<=C/sqrt(1-s), |J_s-I|<=C and
|grad J_s|<=C/sqrt(1-s). These are pointwise bounds uniform in the
incoming row, not consequences of a mean-energy bound.

The EBI corrector is unusually explicit. Since its terminal
Z_1=-|J_0-I|^2+4c log(f(B_1)/h_0), its positive martingale L_s is a
constant multiple of

    P_(1-s)(f^(1+4c rho))(B_s)/P_(1-s)f(B_s).

The actual Doob-tilted Brownian conditional law gives this formula.
Both positive heat tilts have structural upper and lower bounds, so
their log gradients and hence the martingale coefficient of log L
are O((1-s)^(-1/2)). Therefore the entire Kbar is bounded by
C/(1-s). Its mean time integral is bounded by the actual bounded
potential endpoint identity. The ICT correction retains the same
pointwise and conditional mean bounds; its negative drift has
already been absorbed in the nonnegative K^kappa.

## 2. Moving-test estimate and fraction integration

On one raw observed carrier, the test map
T_i=sqrt(x_(1-i)/x_i)/2 is C k^(-3/2)-Lipschitz on [k,1]^2.
Split the energy functional into a feature difference at fixed test
and a test difference at fixed feature. Conditional Cauchy--Schwarz
under the common raw observation proves BVE4 with the literal
energy second moment. No source/energy independence is used.

BVT4 controls the entire raw feature path by the original Bregman
jump D_Q. It includes the initial germ and arithmetic entrance.
Consequently it can be used before the s integration. From
K_s^2<=C(1-s)^(-1)K_s, Cauchy--Schwarz in s gives exactly

    int_0^(1-vartheta c0/Q) sqrt(E K_s^2)ds
      <=C sqrt(log(Q/(vartheta c0)))

when Q>vartheta c0, with an empty interval otherwise. This step
retains the original conditional mean energy and has no hidden
terminal extrapolation.

## 3. Original-clock integrals and diagonal

The substitution Q=c0 x gives the square-weight integral in BVE8.
Its large-x tail is integrable against x^(-1-a) times log x; its
small-x portion is bounded by x^(2gamma-a-1) times
1+|log vartheta|. Thus 2gamma>a is sufficient there. The original
Q Cauchy--Schwarz pairs D_Q with this square weight, giving
c0^(-a/2)sqrt(B(t)), not an infinite first moment of the stable clock.

The strict-future observer copy is independent of the incoming
physical law in this precise experiment. Hence its negative moment
averages to C r^(-1/2), and the time Cauchy--Schwarz and age integral
in BVE10 are valid. For frozen-pre versus passive features the raw
error is independent of Q, so the unsquared weight is integrated;
gamma>a gives the stated c0^(-a) and r^(-1) factors in BVE11.

A common bounded latent potential factor may be moved into the raw
carrier; only its upper bound is needed for both moments. Its actual
differential source and faces must still be kept, as the candidate
says. On the FFD diagonal the age and terminal-cut logarithms are
subpolynomial in L, whereas the original feature errors have powers
of L. The condition 3 zeta<min(1,c_p) therefore makes both displayed
transfer errors vanish. The intrinsic reserve retains its actual
epsilon_pot coefficient throughout.

The comparison keeps the current observation, row, Q and phase fixed.
It does not freeze an NWR output profile, remove an EBI reset,
transfer a tag between different phases, or sign the passive matrix
work. These exclusions are mathematically necessary and are explicit
in the candidate.
