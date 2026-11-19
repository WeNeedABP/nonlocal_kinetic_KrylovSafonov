# Actual occupation has diffuse physical-time fibers at almost every spatial level

Date: 18 November 2026 UTC. Author: `/root/alternative`.
Identifier: **OTF31**, version 1.
Status: proposed complete auxiliary theorem; independent audit requested.
This retains physical time in the ordinary occupation measure. It does
not assert a joint time--position density or resolve NPR31's signed
spatial covariance.

The main addition is a uniform time-interval concentration bound for the
unnormalized physical-time kernel at almost every exact spatial level.
The proof uses the already established actual refresh clock and warmed
position concentration, with the refresh count conditioned only at the
left endpoint of each deterministic interval. Combining this bound
with SCV31 gives a genuinely joint time--velocity fiber energy. All the
bounds survive bounded weights on the original physical law.

## 1. Exact antecedents and scope

The following sources were read at this use point.

- OST, `research/2026-11-08-endpoint-communication/notes/oscillation_partition_time_erased_spatial_density.md`,
  blob `c5797a8b33d7d6c8c57eddc1f406e256dc3e7277`, Sections 2--3:
  the actual oscillation partition, its expected count, and band coarea.
- BCP30, `research/2026-11-18-afternoon-continuation/notes/scalar_all_order_broad_cohort_potential.md`,
  blob `bbb9892c9fa91b8730486da840ca9c2b5a4d92d5`, Section 2:
  a conditional actual position concentration bound, uniform in the
  entrance phase and all predictable increment-even rows.
- FCT31, `communication_transverse_crossing_focus.md`,
  blob `8c0a78c7f2c8aadba16beb878be3a01b1be78347`, Section 3:
  the earlier interval Frostman estimate for one true crossing of a
  Lipschitz curve under a bounded-speed prehistory restriction.
- CRS29, `research/2026-11-18-morning-continuation/notes/reviewer_characteristic_record_sobolev_and_conditional_time_energy.md`,
  inspected blob `a56c88127a535d4d32b707e2debaf25eb0fe9466`:
  actual bounded landing records have a phase density and finite
  conditional physical-time energy. Its conditioning variables include
  the independent receiving velocity and characteristic intercept.
- SCV31 v3, `alternative_spatial_clock_conditional_velocity_energy.md`,
  blob `0ba8c16d1bab6d95ce97c156c8d8a0efb0d0d6bb`, especially SCE1,
  SCE5, and its measurable-selection argument.

The present conditioning variable is instead the one exact ordinary
spatial position. There is no additional landing mark, arbitrary choice
of a crossing, or future-conditioned generator. FCT's geometric idea
is inherited; the local reset accounting below pays all crossings and
allows unrestricted prehistory outside the observed speed band.

Let `(X,V)` be an existing conservative scalar kinetic law on `[0,H]`,
with `X'=V`, finite cadlag velocity, no continuous velocity martingale,
zero drift under symmetric truncation, and predictable compensator

    q_t(w) |w|^(-1-sigma) dw dt,
    q_t(w)=q_t(-w),   lambda<=q_t<=Lambda,   0<sigma<2.       (OTF1)

No Markov property, entrance moment, density, or coefficient continuity
is assumed. Fix `0<t_*<H` and a speed band `0<m<M<infinity`.
Set

    mu(dt,dx,dv)
      =1_[t_*,H](t) E[1_{m<=V_t<=M} delta_(X_t,V_t)(dx,dv)]dt.
                                                               (OTF2)

Every bound below is uniform over the admitted actual laws and entrance
phases, with constants allowed to depend on this fixed strip and band.

By OST, the spatial marginal of (OTF2) has a bounded density. Disintegrate

    mu(dt,dx,dv)=dx eta_x(dt,dv),
    nu_x(dt)=eta_x(dt,R).                                      (OTF3)

These are unnormalized kernels against Lebesgue `dx`. They are chosen
zero off the spatial marginal. In particular their masses, rather than
their normalized probabilities, are the quantities bounded below.

## 2. The uniform physical-time fiber bound

There is a structural `0<kappa_t<1` such that, for Lebesgue-almost every
`x`, simultaneously for every interval `I subset [t_*,H]`,

                    nu_x(I)<=C |I|^kappa_t.                    (OTF4)

An interval longer than one is paid by the inherited uniform bound on
`nu_x([t_*,H])`. BCP30 (5), with a fixed positive warm gap before each
`a>=t_*`, gives the only endpoint input needed here:

    sup_x P(|X_a-x|<=r)<=C r^kappa_t,  0<r<=1.                 (OTF5)

The proof never conditions (OTF5) on a future quiet event or a crossing.

Fix a deterministic interval `I=[a,a+h]` of length `0<h<=1`. Begin the
OST partition at `a`, and use a fixed `eta<=min(1,m/8)`. Split velocity
into the compensated marks at most `eta/8` and all larger marks. End a
block at a larger mark or a displacement `eta/2` of that compensated
martingale from its block-start value. Retain the actual receiver when
restarting. Let `N_I=1+R_I` be the number of blocks, counting only resets
strictly before the right endpoint. The same conditional bracket
packing and large-mark compensator used in OST give

    E[R_I | F_a]<=C h eta^(-sigma).                            (OTF6)

This is an inequality on the original law, valid for every realized
history at `a`. First truncate the number of blocks, use conditional
orthogonality of their martingale increments, and then increase the
cutoff. Thus finiteness of the count is proved, not assumed.

Within each block the velocity remains within `eta` of its starting
value. If the block contains a time in the band `[m,M]`, its entire
interior has positive velocity at least `m-2eta`. Position is strictly
increasing there. Its occupation restricted to the band consequently
has a spatial density bounded by `1/m` on its exact image; each spatial
level is visited at most once within that block. This is the ordinary
one-dimensional change of variables, with block endpoints ignored as
zero-time sets. For almost every `x`, the resulting random density is
bounded by

    (N_I/m) 1_{there is a band crossing of x in I}.             (OTF7)

For fixed `x`, put

    A_x={|X_a-x|<=(M+2)h},
    B_I={sup_{a<=s<=a+h}|V_s-V_a|>1}.                          (OTF8)

A band crossing implies `A_x union B_I`. Indeed, on the complement of
`B_I`, a crossing with velocity at most `M` implies `|V_a|<=M+1` and
`|V_s|<=M+2` throughout `I`; its actual integral flight from `a` to the
crossing therefore has length at most `(M+2)h`.

The actual stable maximal estimate gives `P(B_I)<=C h`. The event `A_x`
is `F_a`-measurable, so (OTF6) and (OTF5) give

    E[N_I 1_A_x]
      <=(1+C h eta^(-sigma))P(A_x)<=C h^kappa_t.              (OTF9)

The other term costs only its first block and the expected resets:

    E[N_I 1_B_I]
      <=P(B_I)+E R_I<=C h.                                  (OTF10)

Average the pathwise coarea formula behind (OTF7), using Fubini to choose
its Lebesgue-a.e. spatial version. The density so obtained for the
spatial marginal of `mu|I` is exactly `nu_x(I)`. Equations (OTF9)--(OTF10)
prove (OTF4) for this interval. Apply the proof to a countable collection
of rational-endpoint intervals, also allowing endpoints `t_*` and `H`,
and discard their common null set in `x`. Every other interval is
contained in such intervals with arbitrarily close lengths. Outer
continuity of the finite kernel then gives (OTF4) simultaneously for
all intervals. In particular no atom at any physical time remains in
these a.e. spatial kernels.

This proof uses only a conditional expected reset count. An exponential
tail or a Cauchy--Schwarz loss in the time exponent is unnecessary.

## 3. A spatial-frequency-summed occupation norm

For each `0<delta<kappa_t`, (OTF4), layer cake, and
`integral nu_x([t_*,H])dx<=H` imply

    integral_R dx integral integral |t-s|^(-delta)
                        nu_x(dt)nu_x(ds)<=C_delta.            (OTF11)

Large time differences use the uniformly bounded kernel mass. For
small differences, the inner ball mass is at most `C r^kappa_t`,
uniformly in its center and in a.e. `x`, so its potential is uniformly
bounded for `delta<kappa_t`.

Equivalently, with `rho(dt,dx)=mu(dt,dx,R)` and the usual Fourier
convention, the positive Riesz Fourier identity and Plancherel in `x`
give

    integral integral |rho_hat(omega,xi)|^2
                           |omega|^(delta-1) dxi domega<=C_delta.
                                                               (OTF12)

To justify the identity without presuming a density, first convolve
in `x` and time with positive smooth approximate identities. Apply
the one-dimensional time-energy identity and Plancherel to the smooth
measures, then use the energy bound, Fatou, and distributional Fourier
convergence. Conversely the fiber formula follows directly by applying
the time-energy identity to `nu_x` and integrating. In particular (OTF12)
is genuinely summed over all spatial frequencies; it is not a separate
pointwise bound for each `xi`.

If `chi_epsilon` is a fixed smooth compactly supported time mollifier,
the sharper endpoint form of (OTF4) also gives

    ||chi_epsilon *_t rho||_L2(dt dx)^2
                     <=C epsilon^(kappa_t-1),  0<epsilon<=1.  (OTF13)

Indeed the autocorrelation of the mollifier is bounded by `C/epsilon`
and supported where `|t-s|<=C epsilon`; apply (OTF4) and the total mass.
No spatial smoothing appears in (OTF13).

Let `a(t,omega)` be any jointly measurable actual path weight with
`|a|<=L`, including a true stopping indicator, a native feature, an
original coefficient row at a fixed mark, or their product. The signed
or complex weighted occupation is dominated in total variation by
`L mu`. It has kernels `eta_x^a` with `|eta_x^a|<=L eta_x` for a.e. `x`.
Thus (OTF4), (OTF11)--(OTF13) hold with the corresponding powers of `L`.
This is a domination argument on the unchanged original law. It assigns
no original generator to a selected or conditioned path law.

## 4. Combining SCV31 with the time fibers

Let `0<kappa_v<min(sigma,1)` be a fixed exponent supplied by SCV31 for
this speed band. Its interval tube estimate and Borel center selection
give, for `I` of length `h<=1` and `0<r<=1`,

    integral dx sup_c eta_x(I,[c-r,c+r])
          <=C min{h, r^kappa_v h^(1-kappa_v/sigma)}.            (OTF14)

For precision, this applies the SCV31 selection proof to the restricted
time occupation `mu|I`; rational centers with a harmless enlargement
of radius supply a Borel selector. The bound `h` is its total mass.

Define the true joint time--velocity pair rectangle at the same exact
spatial level by

    P(h,r)=integral dx integral integral
        1_{|t-s|<=h, |v-u|<=r}
                         eta_x(dt,dv)eta_x(ds,du).             (OTF15)

Cover the time strip by at most `C_H/h` overlapping intervals `I_k` of
length at most `3h`, chosen so every time pair at distance at most `h`
belongs to one such interval; intervals at the strip endpoints are
truncated. Within one interval the pair mass at `x` is bounded by

    nu_x(I_k) sup_c eta_x(I_k,[c-r,c+r]).

Use (OTF4), integrate (OTF14), and sum the deterministic cover. After
absorbing the fixed enlargement constants, this yields

    P(h,r)<=C h^kappa_t min{1,(r/h^(1/sigma))^kappa_v}.
                                                               (OTF16)

Consequently, for every pair of exponents satisfying

    0<b<kappa_v,       0<a,       a+b/sigma<kappa_t,

one has the genuinely mixed fiber estimate

    integral dx integral integral
        |t-s|^(-a)|v-u|^(-b)
                         eta_x(dt,dv)eta_x(ds,du)<infinity.    (OTF17)

For the small-distance part, layer cake integrates (OTF16) against
`h^(-a-1)r^(-b-1)dh dr`. Split the inner `r` integral at `h^(1/sigma)`.
Both ranges are bounded by a constant times `h^(kappa_t-b/sigma)`.
The remaining `h` integral converges exactly under the displayed strict
inequality. Large distances require only the separate time energy,
SCV's velocity energy with the bounded spatial mass, and total mass.
This retains the mixed rectangle information, rather than merely
adding two marginal energies.

The Fourier form, again interpreted through positive regularization,
is

    integral |mu_hat(omega,xi,eta)|^2
          |omega|^(a-1)|eta|^(b-1) domega dxi deta <infinity.  (OTF18)

Bounded signed or complex original source weights inherit (OTF16)--(OTF18)
by the same domination used above. The row may depend arbitrarily on
the actual past and mark; the constants are uniform for any one bounded
such weight. This does not automatically sum infinitely many differently
weighted mark channels.

## 5. Projections, interpretation, and the remaining operator step

The proof of (OTF4)--(OTF13) applies to `Y=e dot X-c t` and
`W=e dot V-c` in arbitrary dimension, for any fixed unit `e`, scalar
`c`, and band `m<=W<=M`. Projection preserves predictable increment
evenness with structural scalar bounds. The warmed endpoint estimate
is uniform in its center, so a deterministic Galilean shift costs no
new assumption. A negative speed band is reflected. In (OTF14)--(OTF18)
one may retain full vector velocity: SCV31's vector-ball extension
gives (OTF16) with `|v-u|`, and the Fourier velocity factor becomes
`|eta|^(b-d)`. Only one spatial coordinate is retained.

These are upper-energy statements for actual ordinary-time measures.
They permit singular continuous conditional physical-time laws and
do not imply that `mu(dt,dx)` has a joint Lebesgue density. The singular
actual crossing-time constructions of TCS31 therefore do not contradict
the result. Nor does the new mixed estimate alone bound NPR31's signed
coefficient covariance after NVD31's velocity receiving replacement.

In particular a generic vector endpoint estimate cannot be inferred
solely from (OTF12): FVK31's freely transported countercalibration has
a uniformly bounded spatial density at each time on a compact band,
so every bounded projected source weight satisfies an even stronger
unweighted L2(dt dx) bound. The phase source equation and exact source
velocity correlations still matter. The mixed norm in (OTF18) is a
concrete additional actual-law input, whose usefulness for AFH's
shifted kinetic frequencies must be established by a separate operator
estimate with its shell summation and temporal localization costs paid.

The next action is precisely that estimate, or a countercalibration to
that specified norm. No such estimate, same-time color overlap, or
unrestricted Hölder conclusion is asserted here.
