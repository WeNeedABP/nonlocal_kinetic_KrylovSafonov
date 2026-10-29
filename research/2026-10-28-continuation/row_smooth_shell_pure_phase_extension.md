# Pure phase singularity survives smooth off-diagonal kernels

Date: 2026-10-28. Author: `/root/audit_new`, using the smooth-shell
refinement suggested by `/root/counter_new`.
Status: direct extension of HPS; independent audit requested.
Frozen HPS source: `row_shell_resonance_pure_phase_singularity.md`,
Git blob `8f244906d70a0c2a365decf155a6e44f2c2261c4`.

Choose an even, nonzero function

    psi in C_c^infinity({1<|w|<2}), 0<=psi<=1,

and replace HPS's sharp shell indicators by psi(n_j w):

    k_psi(y,w)=a+e sum_(j>=1) cos(n_j y) psi(n_j w),
    n_j=M^j, M>=3,
    a=(lambda+Lambda)/2, e=(Lambda-lambda)/2>0.       (SSP1)

The supports remain disjoint, so k_psi has exactly the required stable
bounds and evenness. The series is locally finite on `w!=0`, hence
`k_psi in C^infinity(circle times (R\{0}))`. No derivative bound
uniform as w approaches zero is claimed.

Define

    Q_psi(z)=integral (1-cos(zu)) psi(u)|u|^(-1-sigma)du.

The normalized resonant constant in HPS2 is now
`d_psi=e Q_psi(1)/2>0`. Disjointness and `psi<=1` still give

    sum_i n_i^sigma Q_psi(k/n_i)<=c_sigma |k|^sigma.

Every other frequency has the same lower bound, and the same uniform
coefficient l1 bound applies. HPS3's product commutator uses only
increment evenness and the upper stable bound, so it is unchanged.
The L1(mu) test extension and Riemann--Lebesgue argument therefore prove
the SAME conclusion: every nonnegative finite forward measure for
k_psi, with finite signed forcing, is purely singular in spacetime.

Actual real-increment laws exist by the same explicit finite-shell
construction. For the first N shells, use the additive stable baseline
with multiplier `a-e sum_(j<=N)psi(n_j w)` and the finite nonnegative
correction `e sum_(j<=N)(1+cos(n_j y))psi(n_j w)`. The baseline is
between lambda and a; the correction has finite rate and is continuous
in y. Marked Poisson interlacing gives the finite actual law. For a
smooth test phi, evenness gives the uniform generator-tail estimate

    ||(L_infinity-L_N)phi||_infinity
       <=C ||phi''||_infinity sum_(j>N)n_j^(sigma-2) ->0.

Stable characteristic bounds give tightness; finite generators of
smooth tests are continuous; the uniform convergence passes martingale
identities to a real path limit exactly as HLP/HLS. Any one fixed smooth
compact initial density may be used. No invariant-law construction or
Fourier concentration inequality is necessary for this realization.

The focal lift on `0<t<T` has the deterministic state coefficient

    k_kin(t,x,v,w)=k_psi(x+(T-t)v,(T-t)w).             (SSP2)

It is C-infinity jointly in `(t,x,v,w)` on every preterminal region
with `w!=0`, and is even in w with bounds lambda and Lambda. The
initial phase density `h(x+Tv)g(v)` is smooth and compactly supported.
HPS5 gives purely singular phase occupation throughout `0<t<T`, while
HLP4's independent V_0 smoothing gives an ordinary spatial density
bounded on every compact preterminal time strip. The same finite
source/sink and finite-receiver limitations as HPS continue to apply.

Thus neither arbitrarily small STRICT contrast nor smoothness away
from the velocity-jump diagonal guarantees a nonzero phase-AC
occupation component. The derivatives may grow rapidly as w tends to
zero; the extra radial/Hilbert hypotheses of the established positive
results are not supplied by this construction. It remains a statement
about adjoint occupations, not a counterexample to the saved classical
Holder estimate or an immutable spatial-label construction.
