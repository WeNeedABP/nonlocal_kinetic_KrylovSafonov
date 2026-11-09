# Independent audit of scalar flux resistance and two-measure estimates

Date: 2026-11-09. Auditor: `/root/paired_trace`.
Candidate: `../notes/scalar_full_flux_resistance_and_two_measure_gate.md`,
blob `bfccf6754787eac97c00afba4fc4a42362dd94cc` (SRA).

Verdict: **NO_GAP_FOUND in the stated auxiliary estimates and conditional
consequences.** All restrictions concerning `1<sigma<2`, singular
representatives, faithful local realization, and the colored defect
are essential and remain in force. No native spatial communication
theorem follows from this audit.

## 1. Provenance and the exact full-flux normalization

The complete SRA candidate and both of these archived sources were read:

- NAE, `../../2026-10-30-window/cutoff_nonlocal_angular_adjoint_exclusion.md`,
  `de94b4b5e03aa17171988dd6d7b3f8d36cb6eb44`.
- Its independent audit,
  `../../2026-10-30-window/current_audit_nonlocal_angular_adjoint_exclusion.md`,
  `147443c166a884d6e429410c26e027d021f6215c`.

NAE2 already contains the full scalar positive flux and its precise
factor `1/[sigma(sigma-1)]`. SRA correctly credits it. SRA's new
claims are the A1/reverse-Hölder, resistance and two-measure Poincaré
estimates, not the original flux identity or the archived homogeneous
angular exclusion.

For a displacement r>0 the paired Taylor identity is

    phi(u+r)+phi(u-r)-2phi(u)
          =int_(u-r)^(u+r) (r-|v-u|)phi''(v)dv.

The factor one half in the full even-mark generator disappears upon
integrating over positive r. Therefore the kernel in SRA1 has exactly
the displayed normalization, with no remaining factor two. Direct
integration gives

    int_d^infinity (r-d)r^(-1-sigma)dr
                  =d^(1-sigma)/[sigma(sigma-1)].

For finite mu, its local integrability follows from the power exponent
`1-sigma in (-1,0)`; the tail causes no problem in this order range.
This justifies `L_k^*mu=partial_v^2(J dv)` against compact smooth tests.

The canonical extended-valued potential at every v, including infinity
at a velocity atom, is stronger information than its Lebesgue-a.e.
density class. SRA explicitly uses that canonical version for SRA5.

## 2. Local mass, resistance and the valid infimum direction

The interval integral of `|v-u|^(-beta)` is at most
`2 ell^(1-beta)/(1-beta)` uniformly in u. Tonelli and the upper
comparison prove SRA3. For u,v in the same interval, their distance
is at most ell, so SRA4 follows pointwise for the canonical potential.
If `mu(I)>0`, dividing by that lower bound and integrating against mu
gives exactly `c_-^(-1)ell^beta`. This also handles canonical infinite
values by the stated convention. If `mu(I)=0`, the claim is immediate.

For each fixed u, the power-kernel estimate SRA6 is correct. When
u is outside I its normalized ratio is

    [1-a^(1-beta q)]/[(1-beta q)(1-a)]
                       <=1/(1-beta q),

because `a^(1-beta q)>=a` for `0<=a<=1`. When u lies inside I,
splitting at u gives the claimed factor two.

Minkowski is valid for `q>=1`. In its final step the correct direction
is

    int inf_(v in I)|v-u|^(-beta) mu(du)
                     <=inf_(v in I) int |v-u|^(-beta)mu(du).

The lower comparison `J>=c_- I mu` then bounds the left-hand side
by `ess inf_I J/c_-`. This proves SRA7 exactly with its displayed
constant. In particular the q=1 case is a structural A1 bound, and
every `1<q<1/beta` gives the stronger stated reverse-Hölder estimate.
A constant-row velocity atom has power singularity `|v-u|^(-beta)`,
so its q-th power ceases to be locally integrable at `q=1/beta`.
The asserted range cannot be enlarged uniformly.

These are estimates for J dv. They neither turn mu into an A2 weight
nor supply a fixed weight in the kinetic spacetime variables.

## 3. Two-measure Poincaré and the singular-measure warning

The exact variance identity has the factor `1/[2mu(I)]`. Absolute
continuity of f gives

    |f(u)-f(v)|^2<=ell int_I|f'|^2dv.

After double integration the right side is
`mu(I)ell/2 int_I|f'|^2`. The pointwise lower bound in SRA4 converts
this to

    ell^(1+beta)/(2c_-) int_I J|f'|^2,

which is exactly SRA8 because `1+beta=sigma`. Point evaluation is
legitimate for the specified absolutely continuous representative,
even when mu is singular. Infinite energy is harmless.

The Gaussian concentration in SRA9 has the exact scaling
`J_epsilon(epsilon y)=c epsilon^(-beta)(I phi)(y)`. Its reciprocal
mass is therefore the stated fixed finite integral times
`epsilon^beta`. This tends to zero although the original probabilities
converge to a unit atom. The potential at that atom is infinite, so
the warning is not an ambiguity about a finite point value.

An additional elementary consequence of the same warning is useful:
SRA8 by itself does not imply closability of the form
`int J|f'|^2dv` on `L2(mu)`. For `mu=delta_0`, choose a nonzero smooth
compact f vanishing at zero and varying on an interval away from zero.
The constant sequence f_n=f is zero in L2(mu), is Cauchy in the form
seminorm, but has strictly positive form energy. The form is therefore
not closable on that quotient. SRA does not claim closability; this
check reinforces its explicit realization gate.

The absorbing-path warning for `a(v)=|v|^(2-sigma)` is also correct:
its reciprocal satisfies the interval resistance bound, while V=0
solves the displayed SDE started at zero. As SRA states, that example
does not satisfy the exact flux relation and is not a native example.

## 4. The local-realization consequences are genuinely conditional

Assume the additional continuous kinetic martingale and equality
`J_t=a_t mu_t` in SRA6. Then integrating the local mass bound fiber
by fiber in x gives

    E int a_t |F'(V_t)|^2dt=int J_t|F'|^2

bounded by a structural constant times the physical horizon. The
compact support and bounded derivative of F are enough. This is a
quadratic control-cost bound, not an assertion of an exponential
Girsanov moment or of a cost under a changed law.

For the exit estimate, stop at the first continuous velocity exit
from `[-R,R]`. Before exit, the quadratic variation expectation is
at most `2 int_0^T int_(|v|<=R)J_t`, which is `O(T R^(2-sigma))` by
SRA3. On an exit, the stopped martingale displacement from its
initial value has magnitude at least `R-M_0>=R/2`. The stopped
isometry therefore gives `P(exit)<=C T R^(-sigma)`. The same bound
also pays the bounded localization used to justify the isometry.

This argument uses the hypothesized SAME marginals and `J<<mu`.
It does not construct them from the distributional flux equation.
It gives unconditional bounds only. A new process's arbitrary
conditional histories need not retain the original jump-row potential
representation, and SRA does not claim otherwise.

## 5. Energy direction and the exact colored identity

For one positive ray put `g(r)=f(u+r)-f(u)`. Both boundary terms in
the integration of `g(r)^2r^(-sigma)` vanish for compact smooth f:
the near-zero power is `r^(2-sigma)` and the far term is bounded
times `r^(-sigma)`. Cauchy--Schwarz gives

    int_0^infinity g^2 r^(-1-sigma)dr
           <=(4/sigma^2) int_0^infinity |g'|^2r^(1-sigma)dr.

The other ray is identical. Integrating in the departure measure,
using `k<=Lambda` and the lower potential comparison, proves SRA12
in its stated direction. For `f_n=n^(-sigma/2)eta sin(nv)`, the
small/large mark split at `1/n` gives bounded jump energy, whereas
the local derivative term grows like `n^(2-sigma)`. The positive
flux on the cutoff interval and the elementary oscillatory average
justify that lower growth. A native jump-energy bound cannot be
moved to the hypothetical local process in the reverse direction.

For the smooth colored balance, differentiating the perspective
`p_1^2/p` gives `2b partial_t p_1-b^2 partial_t p`. The transport
part is the actual spatial boundary flux. Two velocity integrations
by parts give

    2b_vv J_1-(b^2)_vv J
           =-2J|b_v|^2+2b_vv(J_1-bJ),

which proves SRA13 with the correct coefficient and sign. A common
local diffusion coefficient makes the second term vanish; a generic
original jump-segment representation does not.

If the exact immutable tag is `chi(t,x)`, the unsmoothed segment
operation keeps x unchanged and indeed factors chi out of the
colored flux measure, proving SRA14 even for a retained-history row.
This measure identity supplies no chain rule for rough chi. Velocity
smoothing preserves the tag but alters the transported first moment;
spatial smoothing preserves the literal kinetic velocity transport
but alters the exact tag factorization. The candidate retains both
obstructions instead of using SRA13 outside its smooth scope.

## 6. Audit outcome

The resistance, A1/reverse-Hölder and two-measure Poincaré estimates
are supported and have the stated structural constants. The recovery
from NAE is correctly credited. The conditional process costs,
nonclosability diagnostic, one-sided energy comparison and colored
identity all reinforce the same unresolved requirement: a kinetic
argument for the original tagged measures, or a faithful realization
that preserves their needed identities and pays the colored defect.
No arbitrary-set spatial density or common occupation has been proved.
