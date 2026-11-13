# Independent audit: bounded Bellman potentials and finite-channel transfer

Date: 2026-11-13 UTC. Reviewer: /root.
Exact source: BPF v1,
`research/2026-11-13-continuation/notes/bounded_bellman_potentials_and_finite_channel_law_transfer.md`,
immutable blob `8e762cf83639c06a399b61a1e9e24fbe2ea8870d`.

**NO_GAP_FOUND in the stated auxiliary moment and actual-law transfer
theorems.** This is a version-bound written review, not formal
verification. It uses the exact audited IRB and GSM inputs listed in
BPF1. It does not establish uniform spatial communication.

## 1. Ordered moments from a global conditional potential

For a nonnegative additive density k, write K_s=integral_s^H k.
The ordered-integral identity is

    E K_0^n=n E integral_0^H k(t,Z_t)
                      E[K_t^(n-1)|Z_t]dt.

Under the Markov law, the induction hypothesis at every starting
time/state bounds the conditional (n-1)-st moment by
(n-1)! C0^(n-2) E_(t,Z_t)K_t, hence by
(n-1)! C0^(n-1). This proves n! C0^(n-1) E K_0.
Truncating k from above preserves the conditional potential bound;
monotone convergence justifies the passage to an unbounded
nonnegative density.

For 1<p<n=ceil(p), interpolation gives

    E K^p <= (E K)^((n-p)/(n-1))
                    (E K^n)^((p-1)/(n-1))
           <=C_(p,C0) E K.

Thus the small first moment is retained linearly in every fixed
higher moment. This is stronger than merely bounding all moments
by constants. It requires the potential bound from EVERY start;
the tagged-start bound alone would not suffice.

## 2. The three conditional potentials

For each finite cutoff/smoothing pair the classical bounded
Bellman equation is

    (T+L_q)V=-(J+g),  V(H)=0,  J,g>=0, 0<=V<=1.

Localized Dynkin followed by bounded convergence gives

    E_(s,z) integral_s^H (J+g)=V(s,z)<=1.

The fixed-cutoff J is bounded, and the reward has bounded total
mass. This supplies the conditional potential for J with no
derivative norm in its bound.

The elementary square-root inequality gives

    C_delta <= (2/eta)J+epsilon integral r nu.

The last integral is finite because 0<sigma<2. Hence truncated
absolute curvature has a structurally bounded conditional future
potential. Its tagged-start first moment is C(D+epsilon).

For the full jump energy, the exact nonlocal square identity is

    (T+L_q)V^2= -2V(J+g)+G_q.

As V(H)=0, Dynkin yields

    E_(s,z) integral_s^H G_q
        =-V(s,z)^2+2 E_(s,z) integral_s^H V(J+g)
        <=2V(s,z)<=2.

All receiving marks are retained. This argument correctly avoids
the false pointwise claim that absolute centered curvature controls
one-sided squared increments.

## 3. Full-horizon small energy and pathwise fidelity

A(t)=integral_t^H a and Y=V-AI give

    dY=-Jdt+a(I-theta)dt+dM.

The derivative of -AI is +aI, so the sign of the reward term is
correct. The initial bit remains in the initial sigma field and
does not enter the common generator.

Since Y_H=0 and |Y|<=1, the square identity gives

    E integral G_q
       =-E Y_0^2+2 E integral YJ
                         -2 E integral Ya(I-theta)
       <=2 E integral J+2 E integral a|I-theta|.

Thus the energy is small on the ENTIRE horizon, including the
reward interval. No pre-reward-only estimate is being extended
without payment.

For the supremum estimate, square the four terms in the
decomposition of Y: its initial value, integral J, integral
a(I-theta), and M. The initial square is at most its absolute
near-bit error. The ordered-moment lemma bounds (integral J)^2
by C E integral J. The absolute reward error is at most one,
so its square is at most its first moment. Finally Doob's L2
inequality bounds the martingale supremum by its full bracket,
just estimated. This proves BPF13 uniformly in the Bellman
cutoff and without a phase derivative.

## 4. Finite marked channels and the exact changed law

The construction marks actual baseline jumps with a predictable
subkernel K<=q nu. This leaves the baseline path law unchanged
and avoids any need to invent a separate law for an unspecified
residual. The marked count has bounded predictable intensity
Gamma; it need not be an independent Poisson process.

For a bounded predictable multiplier rho, first bounded away
from zero, the displayed exponential is the usual multiplicative
jump likelihood. Its p-th power factors as the likelihood for
rho^p times

    exp(integral [rho^p-p rho+p-1]Kdt).

The bracketed function is nonnegative and bounded on [0,R].
The bounded marked intensity makes each such likelihood a true
martingale: one can localize and use the Poisson exponential
bound for the dominating finite rate. This proves the stated
uniform Lp bound, also conditionally from every initial state.
The initial joint distribution of (I,Z0) is therefore preserved.

If rho can vanish, approximation from positive multipliers and
the same uniform moment bounds give the one-sided density.
Equivalently its value is zero on a prohibited marked event,
with the stated finite compensator factor on the other paths.
No inverse density or positive lower multiplier is required.

Under the changed law precisely K becomes rho K, with every
other physical mark retained. A directed K is generally not
even. The changed principal-value generator must therefore
retain its finite-channel jump term and canonical small-mark
drift. BPF explicitly does so; it does not apply the even-row
RRP comparison to this enlarged class. Finiteness of the channel
rate does not require a first moment of its large-mark tail.

## 5. Holder transfer and its exponent

Let beta in (0,1), p=1/beta and p'=1/(1-beta). For each of the
three nonnegative additive functionals W,

    E_(P^rho) W
       =E_P[Z_H^rho W]
       <=(E_P (Z_H^rho)^p')^(1/p')
                         (E_P W^p)^(1/p)
       <=C(D+epsilon)^beta.

This is the exponent claimed in BPF17. Its constant may depend
on the fixed channel rate and multiplier, but not on any
classical phase derivative.

The square of the path supremum lies in [0,1]. Its p-th moment
is therefore at most its first moment, already bounded by
C(D+epsilon), and the same transfer gives BPF18.

As measures, the new jump kernel satisfies

    q nu-K+rho K <=max(1,R) q nu.

Consequently its actual jump-energy density is at most
max(1,R)G_q at the SAME state. The subsequent expectation is
under the actual changed law. This correctly distinguishes
changing a compensator from keeping an old compensator under
a different probability.

The Student product example is a genuine subkernel after
reducing its amplitude structurally. A target receiver pi<=M r
is implemented by the multiplier R pi/r. Its actual rate bound
and likelihood constants depend on RM. This construction can
be biased and non-even; the proof does not conceal that fact.

## 6. Same-law full-mark passage

At fixed baseline, channel and multiplier, all approximants
are evaluated on one unchanged P^rho. Local uniform convergence
of V_n gives pointwise convergence of centered increments for
every nonzero mark. Fatou on P^rho dt nu gives the full
absolute-curvature bound. The same argument applies to the
baseline and changed jump-energy kernels.

A cadlag finite-dimensional path on a compact time interval
has bounded range. Local uniform convergence in time and phase
therefore gives uniform convergence of V_n along each such
path. The deterministic envelope near H also makes terminal
control explicit. Bounded/Fatou convergence yields the
supremum-fidelity conclusion.

This passage neither uses weak convergence against varying
Borel decoders nor asserts a classical equation for V_infinity.
The changed law must stay fixed during the cutoff limit.
An unbounded multiplier chosen after individual derivatives
would violate the stated uniformity and is expressly excluded.

## 7. Exact gain and the remaining gate

BPF supplies derivative-free higher moments of Bellman work
and transfers the same envelope to any FIXED bounded finite
channel modification, with an arbitrary fixed power loss
D^beta. Unlike the strict-interior FRT theorem, the multiplier
need not remain in the original small even-control ball.

The transfer can be used with very large fixed accelerations
before the native limit, but its likelihood constant grows
with that acceleration. It does not prove that the accelerated
process has a spatial minorant. Approximate controllability,
weak convergence, or path closeness alone cannot identify an
arbitrarily varying spatial decoder. A true overlap, a valid
trace theorem, or another same-observable communication
argument remains necessary.

No correction to BPF v1 was needed for the claims audited here.
