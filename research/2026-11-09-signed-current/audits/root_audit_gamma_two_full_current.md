# Root audit of the gamma-two full-current replacement

Date: 2026-11-09 UTC. Auditor: `/root`.
Frozen source: GTR,
`notes/gamma_two_resolvent_full_current_and_transport_remainder.md`,
blob `ebacd3ea016f40c164bdae0aeab26e90531c616d`.

Verdict: **CHECKED for the exact weak identity on its stated common
core, and for the finite-positive-floor entropy passage with the
explicit first-moment assumptions.** This is not a signed upper
bound for the two remaining terms.

## Operator and cap algebra

For `C f(z)=int f(z+y)k(y)dy`, direct subtraction gives
`[T,C]f=-int y_v grad_x f(z+y)k(y)dy`. Integration by parts in
TFV's reflected kernel equation gives precisely this sign in its
copy derivative. Time preservation by C implies the capped identity
with the extra `1_(t=T)K_tau`; freezing the physical cap does not
freeze the independent copy.

The complete resolvent identities are
`mu G=(mu-B)/h`, `nu G=(nu-mu)/h`, and `partial_h mu=nu G`.
Combining them with the copy commutator leaves

    -P T^T+A_0 P L_nu-nu L_q^T C
       -(nu-mu)T^T C+mu_cap K_tau.

This independently reproduces GTR6, including the gamma-two prior
and the sign of its transport difference. It corresponds to the
combined derivative `partial_tau-partial_h` only.

## Posterior chain rule and exact terminal trace

For the compact source, fixed positive phase copy and `sigma>1`,
the convolved colored collision terms are L1 by paired second
differences of the kernel and its full tail. Actual velocity and
copy first moments give the corresponding L1 transport bound.
The occupation equation then supplies an L1 physical-time derivative
on interior fibers. The usual quotient identity gives
`int P|partial_t u|<=int|partial_t P_1|+int|partial_t P|`.
The complete domination `nu<=[1+(T-a)/h]mu` suffices at every fixed
h for the Q-weighted test; no uniform small-h bound is thereby
obtained.

The exponential interior density at T minus is exactly the true
cap measure divided by h. Stochastic continuity at the deterministic
cap and convolution identify the same left and cap posterior.
Thus the loss has the compatible trace needed in the generator
identity. A test with an unrelated cap value would indeed require
an extra terminal pairing, as the source states. The conditional
identity `sum P_i(i-u)=0` then kills the common output transport
term, including its time part, under this justified chain rule.

## Collision decomposition and controlled replacement terms

The loss increment is
`-2(i-u)Delta u+(Delta u)^2`. Its gamma-two coefficient mean is
positive in `[lambda,Lambda]`, but the colored coefficient mean
has the additional covariance `c_Q`. Splitting
`sum Q_i^q(i-u)=Q[c_Q+bar q_Q(v_Q-u)]` gives all four terms
of GTR10 with their displayed signs. There is no evaluation of
the physical row at a receiver and no lost large-mark tail.

Pairing the linear increment by evenness places two velocity
derivatives on the fixed positive-copy posterior. Cauchy--Schwarz
and QSR therefore give the first GTR14 bound. The uniform
`int|Delta u|^2 nu<=C/tau` score estimate and observed total
variation give the second. These estimates have copy-floor-dependent
constants; they do not justify a simultaneous age/copy schedule.

The two exact cap terms in GTR12 are bounded by the exponential cap
mass, fixed positive-floor scores and the finite first moment of
the independent noise. The cap h derivative, if separated, has
its stated extra inverse powers of h. None was discarded before
the weak identity.

Finally, splitting `T C=C T+[T,C]` gives
`K_h=2 int Q(v_Q-u)T_0u-L_u((nu-mu)[T^T,C])`.
The sign follows by differentiating the squared loss. The current
physical-time derivative is legal for fixed h but has no proved
uniform bound that would turn the small refit into a closing
estimate. The coefficient covariance has no general favorable
sign either. These are the actual outstanding terms, alongside
their retained negative gamma-two square.

The periodic PSCOMP limit eliminates both leading remainders and
recovers its coefficient `mean(R^2q)>=lambda`. That calibration
does not prove their elimination for an arbitrary time-, position-,
velocity- or mark-dependent row.
