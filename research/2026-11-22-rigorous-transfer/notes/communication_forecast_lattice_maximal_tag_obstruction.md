# A common field cannot retain both forecast-lattice tags maximally

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **FMT35**.
Status: written exact auxiliary coupling theorem; independent audit requested.

This is a POSITIVE limitation on the FLR/FLV countertest. Its ordinary-time
spatial purity cannot be upgraded to high-probability maximal retention
of both tags by ONE common state field. The proof uses an exact coupling
on the full path, not a time-averaged risk or a weak limiting argument.
It does not prove communication for arbitrary native contact-reset laws.

## 1. Statement on the literal FLR laws

Use the two one-dimensional offset-lattice hybrids from
`root_forecast_lattice_velocity_reset_spatial_separation.md`, frozen blob
`e326bd2fcc586280832b0e76adc77fe2ed87ba92`, with the unchanged literal
barycentric reset rule. The sharper variance extension is
`communication_forecast_lattice_reset_variance_extension.md`, blob
`cfd7a2bbbb082537121dc549696cce87de1baf5b`.

Write Delta=1/N, L=Delta r, and take any r=r_N tending to zero. The
argument below does not use the restrictions on p,b or vanishing reset
variance. It works for every fixed `0<sigma<2` for which these finite
hybrids are defined. Both start from the same pre-reset state (0,0), use
the same constant symmetric stable row lambda between resets, and have
lattice offsets a=0 and a=1/2. Denote their actual laws by P_0,P_1.

Fix the interior observation interval I=[1/4,3/4]. For all sufficiently
large N there is a coupling of the two FULL hybrid path laws such that,
with probability at least c_*>0 independent of N and r, their phase
states are IDENTICAL throughout some nonempty open subinterval of I.
The interval may have length only O(Delta); no uniform ordinary-time
overlap is asserted.

Consequently, for any ONE common continuous field g_N(t,x,v), any two
distinct target values gamma_0,gamma_1, and any
`0<delta<|gamma_0-gamma_1|/2`,

    P_0(sup_(t in I)|g_N(t,Z_t)-gamma_0|>=delta)
      +P_1(sup_(t in I)|g_N(t,Z_t)-gamma_1|>=delta)
          >=c_*.                                          (M1)

There is also the expectation bound

    E_0 sup_(t in I)|g_N(t,Z_t)-gamma_0|^2
      +E_1 sup_(t in I)|g_N(t,Z_t)-gamma_1|^2
          >=(c_*/2)|gamma_0-gamma_1|^2.                    (M2)

Thus the proposed package of vanishing original collision energy,
absolute material variation, reset-feature squares, AND vanishing
maximal tag error cannot hold for these two laws: the last property
already fails, regardless of the other three quantities. The field must
be the same function of actual calendar time and phase for both tags.

## 2. A translation coupling after the second reset

Realize barycentric rounding with a uniform randomizer U_j in (0,1):

    Y_j^a=L[floor(B_j^a/L-a)+a
                      +1_{U_j <= fractional_part(B_j^a/L-a)}].  (M3)

Use the SAME independent uniforms U_j for the two colors and initially
the same driving noise. At reset zero, color zero chooses Y_0^0=0,
whereas color one chooses

    Y_0^1=d,       d in {-L/2,L/2},

with equal probabilities. Throughout the first interval the phase
differences are therefore

    V^1-V^0=d/Delta,       X^1-X^0=(t/Delta)d.

Immediately before reset one (time Delta), the position difference is
d and the forecast difference is 2d=+L or -L. Conditional on all this
past and U_0, the common quantile rule M3 gives

    Y_1^1-Y_1^0=d        with probability exactly 1/2,
    Y_1^1-Y_1^0=3d       otherwise.                       (M4)

For example, for d=L/2 and fractional part f=B_1^0/L modulo one, the
two rounding thresholds differ by one half. The set of U_1 values on
which the rounded points differ by L/2 has length exactly one half,
whether f<1/2 or f>=1/2. The negative case is its reflection.

Let E be the first event in M4. On E, immediately AFTER reset one,

    X^1-X^0=d,       V^1-V^0=0.                          (M5)

If the noises and uniforms remain synchronous, M5 is preserved forever:
at any subsequent reset the two forecasts differ by d, and
`d/L-1/2` is an integer. Hence the fractional parts in M3 agree exactly,
the rounded points differ by d, and the post-reset velocities agree.
Between resets the shared noise and equal velocities preserve the
constant spatial translation. This uses the actual periodic lattice
rule, not merely a small path-error estimate.

## 3. A measure-preserving shift of one genuine stable jump time

Fix W>0, say W=1. Separate the positive finite jump channel [W,2W]
from the stable process. Its rate is

    kappa=lambda int_W^(2W) w^(-1-sigma) dw>0.

Write J=J_rest+P, where P is the UNCOMPENSATED compound Poisson process
of this channel and J_rest is the independent remaining Levy process.
Any deterministic compensation belonging to this decomposition is in
J_rest and is shared. The complete marginal J remains the original
centered symmetric stable process; no extra force is introduced.

Let I_N be the union of full mesh intervals contained in I. For large
N, `|I_N|>=1/4`. Let A be the event that P has exactly one jump over
[0,1], and that its time S belongs to I_N. Then

    P(A)=kappa exp(-kappa)|I_N|.                          (M6)

Conditional on A and its mark w, S is uniform on I_N and w lies in
[W,2W]. In particular there are no selected-channel jumps before the
first two resets. Thus the initial translation event E can be computed
from J_rest and U_0,U_1, with conditional probability exactly one half,
independently of this selected jump time and mark.

Give color zero the noise J^0=J_rest+P. Off A, or off E, give color one
the same noise. On A intersect E, replace ONLY the selected jump time
by

    S^1 = the time S+d/w, reduced modulo Delta
                         WITHIN THE SAME MESH INTERVAL as S,   (M7)

and keep its mark w. All other noise and all reset uniforms remain the
same. The map in M7 is a rotation of the uniform time coordinate inside
each selected mesh interval. It therefore preserves its conditional law
for every fixed mark, J_rest path, and sequence of uniforms.

More formally, condition on the entire J_rest and uniform sequences.
The event A depends only on the selected channel; on A the number and
mark are unchanged, each mesh cell is invariant, and its conditional
uniform time is rotated. The value of E and the sign of d are fixed
under this conditioning. The map is the identity on the complement of
A. Thus the transformed channel P^1 has the SAME Poisson law as P,
independently of J_rest and the complete uniform sequence. Consequently
J^1 is again an original stable driver independent of its reset uniforms.
Both marginals are exactly the stated FLR laws.

This is a non-coadapted COUPLING. No assertion is made that the pair is
driven by one common predictable enlarged-filtration generator, and no
change of measure or weak-limit law identification is used.

## 4. Exact phase coalescence on the no-wrap event

Before the earlier of S and S^1, M5 holds. Suppose M7 does not wrap
around the mesh boundary, so that literally `S^1-S=d/w`. There is no
reset between these two times. Until the end of their common mesh cell,
the only nonsynchronous velocity contribution is this one jump, so

    X_t^1-X_t^0
       =d+w[(t-S^1)_+-(t-S)_+],
    V_t^1-V_t^0
       =w[1_(t>=S^1)-1_(t>=S)].                         (M8)

For every t after max(S,S^1) and before the next reset, both differences
are exactly zero. The interval has strictly positive length almost
surely and lies in I_N subset I. Other jumps of J_rest are synchronous
and cause no error in M8.

Conditional on w,d and the mesh cell, the no-wrap probability is

    1-|d|/(w Delta) >= 1-r/(2W).                         (M9)

For r<=W it is at least one half. Combining M4, M6 and M9 yields a
coalescence probability at least

    (1/2) kappa exp(-kappa)|I_N| [1-r/(2W)]
           >= kappa exp(-kappa)/16 =: c_*>0.             (M10)

The estimate is independent of the ordinary-time tube count, small-jump
cutoff, and reset-variance exponent. It uses one actual macroscopic
stable jump at its correct marginal time law.

## 5. The common-field obstruction

On the coalescence event, choose any time in the nonempty common-phase
interval. At that same actual time and phase the two evaluations of a
common g_N are identical. They cannot both be within delta of distinct
gamma_i when `2delta<|gamma_0-gamma_1|`. Hence at least one of the two
maximal-retention events fails. Taking probabilities under the coupling
and using its verified marginals proves M1.

For M2, at such a common state with field value b,

    |b-gamma_0|^2+|b-gamma_1|^2
       >=|gamma_0-gamma_1|^2/2.

Each path supremum dominates its value at that time, so expectation and
M10 give M2. With continuous g_N, the suprema are measurable along the
cadlag phase paths. Alternatively rational observation times suffice,
since the common-phase interval contains a rational time.

The ordinary-time separation in FLR/FLV is consistent with this theorem:
the common-phase interval has length at most Delta. A fixed positive
probability of a brief shared episode can vanish in an occupation average
while decisively preventing high-probability retention over the WHOLE
path. No time-erased marginal has been substituted for the common clock.

## 6. Exact scope and next use

FMT rules out the proposed native-specific common-field package for the
literal forecast-lattice countertest, and identifies maximal path retention
as a material distinction from its ordinary-time spatial purity. It does
not use or prove that the lattice resets are genuine contacts. Nor does
it provide a common-field theorem for arbitrary velocity martingale
perturbations or all barycentric contact resets.

These are the unstopped FLR laws. For a source-stopped version, the same
coupling argument must subtract the actual probability that either path
has exited before the common-phase interval. A survival premise or an
explicit exit estimate is necessary; no stopped positive mass is inferred
without paying that loss.

The next mathematical question is whether the same jump-time-shift idea
can be made stable under the actual contact reset kernels. Its exact
translation synchronization in M5 currently relies on the half-lattice
equivariance. Removing that premise requires a new argument, not a generic
appeal to small quadratic variation.
