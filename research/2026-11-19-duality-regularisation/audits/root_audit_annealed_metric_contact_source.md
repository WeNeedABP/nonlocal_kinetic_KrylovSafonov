# Independent audit: deterministic cooling of the original contact height

Date: 2026-11-19 UTC. Auditor: `/root`.

Candidate read completely: `../notes/mollification_annealed_metric_contact_source.md`,
blob `84065e3eeb06e7b711b1620b00f6953387ac74e4`. I reconstructed its
envelope derivatives, all-mark scalar comparison, stopped estimate and
the two scalar optimization claims. Its cited lower-row contact source,
guarded static envelope and native pair-gap arguments were also read
at this use point.

**Verdict: NO_GAP_FOUND in A1--A21 within the declared guarded-source
and constant-reference scope.** The small-source improvement is real.
The small-time limitation concerns the displayed sufficient numerical
certificate, not the actual source expectation or the target theorem.

## 1. The amplitude derivative is the original height

An infimum of affine increasing functions of Q is concave and
increasing. On the declared compact Q intervals the low contacts are
attained and their penalties are bounded, giving local Lipschitz
continuity. At a Q where the envelope is differentiable, every active
affine contact has slope `partial_Q U_Q`; thus its height is exactly
`U_Q-Q partial_Q U_Q`. The distributional identity
`d s_Q=-Q d(partial_Q U_Q)>=0` gives the asserted monotonicity.
Differentiating U_Q/Q gives A2. For A3 the integrand factors as

    Q^r s_Q^(1-r)/Q^2
       =(s_Q/Q^2)^(1-r) (1/Q)^r.

Holder therefore has precisely the two integrals and logarithmic power
recorded in the candidate. No changing probability measure is involved.

## 2. The time-dependent test has only the stated derivative

In forecast coordinates c=T-t, differentiation at a fixed contact
gives `partial_t g(t,A-cv,v)=Tg`. The penalty coefficient in A6 is
the FIXED terminal Q, while the coefficient of the original field is
kappa. Consequently the exact extra derivative is
`kappa' g=-b kappa g`; differentiating a moving law is unnecessary.

At a strict nonflat sender the cap does not alter the active original
contact. Shifting that competitor by `(cw,w)` at the same output and
using the quadratic penalty gives `d_F>=-2Q K_0|w|^2`. Global original
nonnegativity separately gives `d_F>=-2 kappa g`. These prove A8.
Shifting both output and competitor leaves the penalty unchanged;
the full receiver gap satisfies `G_F=d_F-a_F>=0`, including receivers
where the output has hit its cap.

The scalar reserve coefficient can be checked directly. Write
`a=d-G`, `G>=0`, and `ell=lambda/2`. If d>=0, then

    (ell a-k d)/2 <=-lambda(d+G)/4,
    (lambda/8)(|d|+|a|+G)<=lambda(d+G)/4.

If d=-x<0, then a=-x-G and the sum of the generator difference and
that reserve is `k x/2<=Lambda x/2`. Thus the only adverse mark cost
is bounded by a constant times `(d_F)_-`. A8 and the complete stable
radial integral yield exactly the A9 power
`(Q K_0)^r (kappa g)^(1-r)`. This verifies the full receiver and
reserve bookkeeping at every stable order 0<sigma<2.

## 3. Young optimization, cap and actual constant-law passage

For `D=C_0(QK_0)^r`, the maximum of `-b x+D x^(1-r)` occurs at
`x=[(1-r)D/b]^(1/r)`. Its value is

    r(1-r)^((1-r)/r) C_0^(1/r) QK_0 b^(-(1-r)/r),

which is the stated C_Y. At a plateau sender F=kappa M is the global
maximum at that time. The full generator is nonpositive and the cap
derivative is negative. Setting the original-contact reserve to zero
there is legitimate; no receiver has been truncated before applying
the original source comparison at a strict contact.

At fixed deterministic parameters kappa is bounded and absolutely
continuous. The bounded semiconcave source and its nonnegative reserve
pass by the stated constant-row convolution/BV argument. The reference
transition density is explicit and absolutely continuous for positive
time, and the initial value is handled by continuity from the own zero
entrance. Thus this passage changes neither the law nor the source row
used at original contacts. A12 retains the literal postjump stopped
value and all source terms.

For kappa>=1, pointwise `kappa g+QP_0>=g+QP_0`, while the scaled cap
is at least M. Taking the infimum and then the minimum proves A13.
At T kappa=1, so equality holds. The terminal test and the constant
reference are independent of b, which permits optimization over the
displayed certificates in A14.

## 4. The small-source estimate and general-clock lower order

For constant b=B/T, the source integral is
`ST(exp(B)-1)/B`. The other integral is
`C_Y Q Kbar T^(1+p) B^(-p)`, with `1+p=1/r`, exactly A15.
The candidate's choices B=1 and B=(1/2)log(e+X/A) prove A16 in the
two stated regimes. In particular the bound tends to zero at fixed
Q,T,M when a genuinely uniform guarded source S tends to zero.

For arbitrary deterministic schedules, put `J=int_0^1 a^(-p)`.
Jensen on the last half interval gives
`int_(1/2)^1 a >= c_p J^(-1/p)`. Every first-half value in the
source integral therefore contains that full last-half exponent,
which proves A17. If J is at least a sufficiently small multiple of
`log(e+X/A)^(-p)`, the second cost pays the claimed lower order.
Otherwise A17 makes the first cost larger than that order. Also
the source integral is at least A. This verifies A18, with the
fixed lower and upper bounds on K_0 explicitly required by the note.
The result is a lower bound on the certificate, not on the actual
expectation bounded by it.

## 5. Native scaling and the hard-pair comparison

Scaling both g and Q by alpha scales A and X by alpha and preserves
X/A. The genuine normalized barrier source therefore survives the
classical limit. It cannot be replaced by the approximation residual.

For fixed positive S and a Q-family with the stipulated uniform
source/guard constants, let L=log Q and
`L_0=p log(1/T)+log S`. Choosing L=L_0+O(1) gives certificate of
order ST and gap of order log(1/T). For L below twice L_0, the
irreducible A term gives the matching lower ratio; for larger L,
the exponential X/A term dominates every polynomial denominator.
This proves A20 in the stated small-T regime, with constants allowed
to depend on fixed S, sigma and the declared gap constants.

For the two hard spatial entrances, the additive kinetic position
noise has stable scale parameter proportional to T^(1+sigma).
Any phase common measure projects to a position common measure of
the same mass. Split that measure into the radius-1/3 ball about
the first start and its complement. The second law's mass in the
first set and the first law's mass in the second are bounded by
the corresponding stable displacement tails. Their sum is
`O(T^(1+sigma))`, proving A21. Since ST/log(1/T) is larger for
small T, this particular optimized sufficient comparison cannot
close in that limit. No lower bound on the actual mean height,
and no counterexample to the unrestricted theorem, follows.
