# Every common full-phase forecast decoder has a positive error floor in one dimension

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **UFD35-common**.
Status: **written exact auxiliary corollary; independent audit requested**.

This extends CFD35's particular nearest-half decoder to every Borel,
possibly randomized, decoder of the full current time and phase, within
the literal two-offset forecast-reset family. It uses FMT35's exact
macrojump time rotation. The conclusion is a fixed positive error floor,
not CFD35's stronger exponential forgetting rate. No assertion is made
about arbitrary common contact kernels or the full target.

## 1. The entire decoder class and the event being tested

Fix one-dimensional symmetric stable velocity noise with row c>0 and
order 0<sigma<2. Write Delta=1/N, r=r_N tending to zero, and L=Delta r.
Use the deterministic reset times t_j=j Delta, j=0,...,N-1. Between
resets, dX=V dt and dV=dJ.

Let p_j(x,v) be any Borel function with values in [0,1]. At reset j,
given the actual pre-reset phase and a fresh uniform D_j, choose

    A_j=0 if D_j<=p_j(X,V), and A_j=1/2 otherwise.

Then use exactly the barycentric forecast reset: B=X+Delta V, round B
to its two adjacent points of L(Z+A_j) with a fresh independent uniform
U_j, call the result Y, and set V_after=(Y-X)/Delta. The functions p_j
may vary with N and use both x and v arbitrarily. They do not have an
initial-colour or past-history argument. The two fresh uniforms may
always be realized independently by disintegrating this specified
mixture of the two literal rounding kernels.

Run this ONE common algorithm from the two initial pre-reset states

    z_0=(0,0),              z_1=(L/2,0).

For initial cohort i define failure E_i to mean that at least one
performed reset before time 1 chooses A_j different from a_i=i/2.
This includes a wrong initial choice. No physical stopping is imposed
in this first statement.

There is c_*>0 depending only on c and sigma (and a fixed chosen
macrojump band), independent of p_j, N, and r, such that for all
sufficiently large N and all sufficiently small r,

    P_(z_0)(E_0)+P_(z_1)(E_1)>=c_*.                 (U1)

Thus no member of this entire common decoder class retains both initial
offsets with probabilities tending to one.

## 2. External-offset comparison and an exact pre-reset meeting

First construct the two comparison laws with offsets fixed externally
at a_0=0 and a_1=1/2. Give them the same stable path and the same rounding
uniforms U_j. At reset zero both forecasts are already lattice points,
so both initial reset increments vanish. With d=L/2, their differences
are therefore exactly

    X^1-X^0=d,                 V^1-V^0=0.

This relation is preserved at every later reset under synchronous noise:
the forecasts differ by d and the normalized offset-corrected forecasts
have the same fractional part. Their rounded forecasts differ by d,
and their post-reset velocities agree. Unlike FMT35's same-initial-state
version, no preliminary probability-one-half translation event is needed.

Choose a fixed W>0 and isolate the genuine positive stable mark channel
[W,2W], of rate

    kappa=c integral_W^(2W) w^(-1-sigma) dw>0.

Let I_N be the union of full mesh cells in [1/4,3/4]. For large N,
|I_N|>=1/4. On the event A that the selected channel has exactly one
jump on [0,1], with its time S in I_N, its probability is
kappa exp(-kappa)|I_N|. Conditional on its mark w, the time is uniform
on I_N. All other stable marks form an independent shared remainder;
any decomposition compensation belongs to that shared remainder.

For comparison cohort 1 replace this one time by

    S^1=S+d/w modulo Delta within the SAME mesh cell.

Leave the mark, remainder, and every rounding uniform unchanged. This
is a rotation of a conditional uniform variable within each cell, so
it preserves the complete Poisson marginal, independently of all
rounding uniforms and the remainder. Off A use the identity map.
Both comparison path marginals remain exactly their own external-offset
forecast laws. This is a non-coadapted coupling; no joint predictable
generator is asserted.

If the rotation does not wrap, then S^1-S=d/w, and after both selected
jumps but before the next reset the differences are exactly zero:

    X_t^1-X_t^0=d+w[(t-S^1)_+-(t-S)_+]=0,
    V_t^1-V_t^0=0.

They remain zero up to the actual PRE-RESET phase at the next mesh
time. The shared remainder has no jump exactly at a deterministic mesh
time almost surely. Both selected jump times precede this next reset
strictly almost surely. Its index is inside the prescribed reset list
for large N.

The conditional no-wrap probability is at least

    1-d/(W Delta)=1-r/(2W).

For r<=W the resulting pre-reset meeting event H therefore has

    P(H)>=kappa exp(-kappa)/8=:c_*>0.                (U2)

All coincidences retain the same actual calendar time and full phase.

## 3. Add common decoder coins and couple until the first error

Independently of the complete coupled comparison paths, generate one
sequence of independent uniforms D_j and use it for both cohorts.
For each cohort, run the common-decoder algorithm with its own already
constructed stable driver, its rounding uniforms U_j, and these D_j.
The individual driver has the original stable law and is independent
of both sequences of uniforms, as checked above. Each marginal is
therefore the stipulated common Markov algorithm.

For cohort i, its common-decoder path is identical to its external-offset
comparison path up to its first incorrect decoder choice. On correct
choices the reset kernel and rounding randomizer are literally the
same; all between-reset noise is the same. This is a pathwise identity,
not a comparison imported through a weak limit.

On H there are now two possibilities. If either common-decoder path
already made an error, E_0 union E_1 has occurred. Otherwise both common
paths still agree with their comparison paths at the common pre-reset
phase in H. At that same state and time they use the SAME p_j and SAME
D_j, so they choose the SAME offset. Since their required offsets a_0
and a_1 differ, at least one of these two choices is an error. Thus

    H is a subset of E_0 union E_1

on the constructed full-path coupling. Taking probabilities and using
U2 proves U1. This argument covers arbitrary randomized Borel full-phase
decoders; no continuity or periodicity of p_j is used.

## 4. Small quadratic variation and exact limitations

Every decoder choice still produces a centred velocity increment with
conditional variance at most r^2/4. Hence

    E sum_j |Delta V_j|^2<=r^2/(4 Delta),
    E sup_t |sum_(t_j<=t) Delta V_j|^2<=r^2/Delta.

Taking r=Delta^a with a>1/2 makes these costs vanish. The error floor
U1 needs no further relation between r, Delta, and sigma; it applies
for every fixed stable order below two. The common forecast family
cannot avoid this d=1 obstruction merely by letting its decoder inspect
velocity or by replacing a deterministic classifier with randomization.

U1 concerns the probability of ever choosing the wrong externally
specified offset. It does not claim that the full unquotiented terminal
phase laws mix, nor that every possible alternative state field loses
all information. It does not cover different within-lattice reset laws,
arbitrary barycentric kernels, or history-dependent decoders. Genuine
contact representation and the original native PDE are not asserted.

For physical source-stopped versions, the coupling must subtract the
actual probability that either path exits before the common pre-reset
state. No positive stopped meeting mass follows without that survival
payment.

Antecedents: FMT35,
`communication_forecast_lattice_maximal_tag_obstruction.md`, exact
`0d68f23e71d09568e0a30f89983cb84fe6677f78`, supplies the genuine-jump
time rotation. CFD35,
`challenge_common_forecast_decoder_flip_rate.md`, exact
`2e0f728778119f128f95bf2aff83ea784af50699`, supplies the common-decoder
question and the distinct translated initial states. The present
corollary is the universal full-phase randomized-decoder comparison up
to first error and the pre-reset meeting argument.
