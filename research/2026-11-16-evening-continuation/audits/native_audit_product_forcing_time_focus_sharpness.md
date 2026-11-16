# Independent audit of time-focused product-forcing sharpness

Date: 2026-11-16 UTC. Auditor: /root/native_information.
Verdict: **NO_GAP_FOUND in the stated conditional linear-map scope.**

## Frozen candidate and dependencies

Candidate: PTS26 version 1,
notes/root_product_forcing_time_focus_sharpness.md,
Git blob ffaf5a2850ba3231a2c8ad30ce0dc488b2dbbbaf.
I read the complete frozen file and reconstructed the construction,
its complete physical-mark integral, all signs, the number and width
of the time foci, and the Sobolev scaling.

The dependency is the exact DPF26 v1 Fourier map, blob
1edf8332b697796585f76f4aadda2016e786e186. I am the author of DPF26;
this review is independent of the PTS26 author and checks the new
lower-bound construction, not an independent audit of my own upper
bound. Root separately owns that audit.

## 1. Fixed source constants and Fourier positivity

A nonnegative even compactly supported smooth probability phi has a
real even Fourier transform. The convolution density mu=phi*phi is
therefore a smooth compact probability with
muhat=(phihat)^2=|phihat|^2>=0. Continuity and muhat(0)=1 supply a
fixed positive lower bound on a neighborhood of zero. Its bounded
density gives the beta=1 Frostman condition with constants independent
of N, and its total mass is exactly one at every source time.

The Student receiver (1+v^2)^(-m), m>1/2, is integrable and bounded.
The identity

    (1+v^2)^(-m)
      =Gamma(m)^(-1) int_0^infinity t^(m-1)e^(-t)e^(-tv^2)dt

expresses it as a positive Gaussian mixture. Fourier transformation,
first in an integrable nonnegative regularization if desired, gives a
nonnegative transform. Equivalently the explicit transformed mixture
is proportional to
int t^(m-3/2)exp[-t-eta^2/(4t)]dt. This is finite at eta=0 because
m>1/2 and continuous there by the original L1 Fourier theorem.
The normalized transform equals one at zero.

Thus both factors in PTS4 are real and nonnegative for every source
time, output time and frequency. No claim is limited to the selected
near-focus window.

## 2. Quantifiers and exact physical marks

For each N the label is fixed at source time s by its one prescribed
interval I_j and anchor T_j. Its formula contains no output-time
variable. It is bounded by one, real, measurable and independent of
the physical mark; in particular it is increment-even. Piecewise
constant selection in source time is permitted by DPF's measurable
coefficient class.

Multiplying exp[-ikx-ihkv] by the two exponential components of the
cosine gives exactly PTS4. Because the label is independent of w, the
full normalized stable mark integral is

    int [cos(hkw)-1]nu_sigma(dw)=-|hk|^sigma.

The transform of every source contribution is consequently
nonpositive. Later blocks which have not yet begun are absent; every
other included block has the same sign. There is no cancellation
from unselected intervals and no discarded receiving tail.

## 3. A selected block has order-one Fourier height

Write b=N^(-sigma/(1+sigma)). The number
J=floor(1/(8b)) satisfies c/b<=J<=C/b for large N. The intervals
I_j=[(4j-2)b,(4j-1)b] lie in (0,1/2), have length b, and are
pairwise disjoint. For |t-T_j|<=c_t/(2N), all of I_j precedes t
once N is sufficiently large, because Nb tends to infinity.

For s in that block, h=t-s belongs to [b/2,3b]. On
|k-N|<=c_x,

    kh-N(T_j-s)=N(t-T_j)+(k-N)h.

The first term has absolute value at most c_t/2 and the second is
at most 3c_x b. The latter tends to zero. Thus the first velocity
Fourier argument remains in the fixed positive neighborhood of zero.
Likewise muhat(k-N) stays uniformly positive. The first summand of
PTS4 is bounded below by a fixed positive number.

At these ages and frequencies,

    |hk|^sigma>=c (Nb)^sigma,
    exp[-a0|k|^sigma h^(1+sigma)/(1+sigma)]>=c,

because N^sigma b^(1+sigma)=1. Integrating the selected source over
its full length b gives the exact scale

    b(Nb)^sigma=N^sigma b^(1+sigma)=1.

This proves PTS6. The other summand and all other source blocks only
increase the absolute value because of Section 2's common sign.

## 4. L2 scaling and the precise endpoint limitation

The output focus intervals are separated by 4b, whereas each has
length c_t/N. They are therefore disjoint for large N, and all lie
in (0,1). Their total length is comparable to

    J/N=(Nb)^(-1)=N^(-1/(1+sigma)).

The selected frequency interval has a fixed positive length.
The order-one pointwise lower bound hence gives

    ||1_(|k-N|<=c_x) Fhat_N||_(L2_(t,k))
       >=c N^(-1/[2(1+sigma)]).

A containing annulus can always be chosen with frequency parameter
comparable to N. This is the beta=1 power in DPF5, since

    sigma/[2(1+sigma)]-1/2=-1/[2(1+sigma)].

On this frequency interval the H^alpha multiplier is comparable to
N^alpha. The norm diverges for every fixed
alpha>1/[2(1+sigma)], with all stated source and label constants
uniform. A single block lower bound does not decide the global
critical Sobolev endpoint. PTS26 explicitly leaves that endpoint
open and makes no unsupported logarithmic or square-function claim.

## 5. Positive-row variant and limits of the conclusion

Adding the constant (lambda+Lambda)/2 and multiplying the oscillatory
part by (Lambda-lambda)/2 produces a fixed-contrast positive even
row. The additional constant part has Fourier numerator
muhat(k)etahat(hk)>=0, so its full-mark contribution has the same
nonpositive sign. It cannot cancel the lower bound.

The forcing B_s remains a fixed product measure; no forward equation
for B_s under this positive row is asserted. The construction does
not furnish a native vanishing-error field, an actual evolved-law
occupation counterexample, or a failure of the target's existential
Holder exponent. Its conclusion is exactly sharpness of a
conditional constant-reference product-forcing estimate.

No material gap was found in PTS1--8 or in the stated scope.
