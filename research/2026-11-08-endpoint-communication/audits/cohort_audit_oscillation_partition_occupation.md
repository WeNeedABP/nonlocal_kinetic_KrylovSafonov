# Independent audit of the unstopped oscillation-partition occupation bound

Date: 2026-11-09 UTC. Reviewer: `/root/cohort_decoder`.
Candidate: `notes/oscillation_partition_time_erased_spatial_density.md`.
Frozen blob: `c5797a8b33d7d6c8c57eddc1f406e256dc3e7277`.

**NO_GAP_FOUND in the stated time-erased occupation and temporal-BV
test scope.** The law must be available on the full stated interval;
the stopping time only restricts its observable. No continuation
past a killed law is inferred.

The complete candidate and all four provenance notes were read:
PTC `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`, TPD
`2f18035b5d5d50bea2a50e4a7326f9326bd9c693`, MFC
`676e0d3f6f971f02a76327051459da65298e5784`, and UTM
`0e5f43bceb9c9a246216dde257a026596339b993`.

## 1. The projection and the stopping partition

Projecting the d-dimensional even jump row onto a fixed unit vector
gives a scalar even row between structural multiples of
|w|^(-1-sigma). The truncation correction is zero by symmetry.
The constants do not depend on the direction, initial phase or
constant front slope.

For a=delta/4, the compensated scalar jumps of size at most a form
an L2 martingale M with E[M]_T<=C T a^(2-sigma). The actual jumps
larger than a have expected count at most C T a^(-sigma). Their
first absolute moment need not exist and is never used. The
decomposition W=W_0+M+J is exact with this symmetric truncation.

I checked the optional-orthogonality argument in OST5. Truncate
the adaptive reset partition after n resets and at T. Its intervals
are disjoint bounded stopping intervals. For each interval
[tau_j,tau_(j+1)], the martingale square identity gives

    E(M_(tau_(j+1))-M_(tau_j))^2
           =E([M]_(tau_(j+1))-[M]_(tau_j)).

Summing these nonnegative quantities gives at most E[M]_T.
Every reset caused by a small-martingale exit contributes at least
a^2; a possible overshoot only increases the squared increment.
Resets caused by large jumps are charged to their actual count,
not assumed to contribute a^2. Increasing n proves both the bound
and finiteness of the small-reset count. Thus no finite-partition
assumption is hidden in its own proof.

At the start of each block use the actual post-reset value of W.
In the open block there are no large jumps and M stays within a
of its starting value. If high speed at least delta occurs there,
the initial speed has magnitude at least 3delta/4, and all speeds
in that block have a common sign and magnitude at least delta/2.
Consequently the spatial projection is monotone on the block.
The change-of-variables bound |E|/delta holds after restricting to
the high-speed part. Blocks with no high-speed times contribute
zero. Endpoints have zero time measure, and truncating at zeta
preserves monotonicity. Summation proves OST3 for every Borel E,
without invoking a trace at a prescribed exceptional spatial level.

This also verifies the lack of any initial moment assumption:
the only square-integrable process in the argument is the
small-jump martingale M, whose bracket is bounded directly by the
uniform upper jump row. The initial projected velocity merely
sets the sign of a block.

## 2. Concentration and integrability exponents

PTC applies to the actual projected velocity at each deterministic
t>0, uniformly in every target center and without an initial
moment. Its exponent satisfies 0<beta<sigma. Integrating
C delta^beta t^(-beta/sigma) therefore gives exactly
C delta^beta T^(1-beta/sigma). Restricting to t<zeta can only
decrease this occupation. The same reasoning works conditionally
after a stopping base time when the future law is available.

For 0<|E|<=1, delta=|E|^(1/(beta+1+sigma)) balances the slow
term with the T delta^(-1-sigma) part of the high-speed bound.
The remaining |E|/delta term has the larger exponent
(beta+sigma)/(beta+1+sigma) and is bounded by the same displayed
power on this range. Constants can absorb the fixed T factors.
This gives theta=beta/(beta+1+sigma).

For a null set, first use the unoptimized estimate and then let
delta decrease to zero. This proves absolute continuity before
introducing a density. Applying the set estimate to {f>u} yields
the weak exponent

    q=1/(1-theta)=1+beta/(1+sigma).

Its combination with the total mass bound at most T gives every
strong Lp estimate with 1<p<q. The assertion concerns a scalar
projection in general dimension, as the candidate states.

The improvement over TPD is correctly scoped. TPD already has
the time-erased conclusion for bounded pre-stop velocities.
OST removes that bound and every initial moment premise. Its
high-speed exponent 1+sigma improves the old exponent 2 only
when sigma<1; no improvement for sigma>=1 is claimed.

## 3. Deterministic BV fronts

Resetting additionally when accumulated front-speed variation
reaches delta/4 adds at most 1+4B/delta blocks. Jumps of the
front speed are included in that variation, and their overshoot
does not increase the count bound. Between resets the front and
small-martingale deviations sum to less than delta/2. A block
containing speed at least delta therefore has one fixed sign.
For OST13 a uniform lower speed on the whole block is unnecessary:
the change of variables is restricted to its speed-at-least-delta
part. This proves the added B delta^(-2)|E| cost.

PTC is uniform in the deterministic center b(t), so it pays the
slow part without using any derivative of that center. Balancing
delta^beta with the worse of delta^(-1-sigma) and delta^(-2)
gives exactly OST14. A frame fully known at the base time may be
conditioned on, with the same deterministic variation bound. An
adapted frame chosen from the same future path is properly excluded.

## 4. The time-dependent test and the remaining trace

For the stated BV representatives, nonnegativity gives pointwise

    sup_t phi(t,y) <= phi(0,y)+Var_[0,T]phi(.,y).

Exceptional spatial y form a Lebesgue-null set, and the already
proved occupation absolute continuity makes them irrelevant.
Thus s(y)=sup_t phi(t,y) has integral at most A and is bounded
by M. Layer cake, the occupation set estimate and
|{s>a}|<=A/a give

    int s dmu <= C_T int_0^M (A/a)^theta da
              =C_T A^theta M^(1-theta)/(1-theta).

This proves OST15 with the exact temporal-variation cost. It does
not replace A by a spacetime L1 norm or by a physical-path variation
of the field. Those are different quantities.

Finally, MFC's shear identity makes the remaining limitation
precise: densities after erasing time do not make the conditional
hitting-time kernel absolutely continuous. UTM's lower occupation
bound is also time-erased. Neither statement identifies the two
colors' physical observation times at a common spatial point.
The candidate preserves this distinction throughout and makes no
ordinary joint-spacetime or full-phase density claim.
