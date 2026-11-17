# The exact information threshold for finite reset acceleration

Date: 2026-11-17 UTC. Author: /root/alternative_route.
Identifier: **RLT27**, version 1.
Status: complete auxiliary candidate; separate reconstruction requested.
No strong spatial trace or target Holder estimate is asserted.

The genuine reset likelihood and its Poisson moments are inherited ARH.
CAC already identifies the n-squared-log-n scale for capped broad-source
acceleration and transfers unbounded work with a bounded likelihood.
The new calculation here optimizes the UNCAPPED bounded-observable
comparison at a moving Holder exponent, identifies its exact relative-entropy
threshold and fluctuation window, and gives a matching generic obstruction.
It does not claim a new diffusion limit or that a native error realizes
the worst-case count event.

## 1. Actual marked channel and exact likelihood

Work on one actual finite horizon [0,H]. Its genuine reset count N has
deterministic compensator a dt in the full filtration, including the original
birth record and immutable tag. Retain every other physical channel.
For a finite n>1, accelerate just this marked channel from a to an.
Put

    A=aH, M=An,
    L=n^(N_H) exp[-A(n-1)],
    dQ_n=L dP.                                                (RLT1)

The exponential counting martingale is a true mean-one density.
Under P, N_H has the Poisson law of mean A; under Q_n it has the Poisson
law of mean M. These statements do not assert that the count is independent
of the spatial trajectory, native decoder or observable.

For q>1 the exact inherited moment identity is

    E_P L^q=exp{A[n^q-qn+q-1]}.                               (RLT2)

The relative entropy and log-likelihood variance under Q_n are

    D_n=E_(Q_n) log L=A[n log n-n+1],
    V_n=Var_(Q_n)(log L)=An (log n)^2.                         (RLT3)

These identities follow directly from the Poisson first two moments.

## 2. A sharp explicit bounded-error bound

Let 0<=W<=1 be ANY specified measurable path/observation functional,
with E_P W<=delta in (0,1). Set D=log(1/delta). Define

    beta=(D+A(n-1))/(An log n).

If beta>1, equivalently D>D_n, then

    BOX:
    E_(Q_n) W
      <= exp{-An I(beta)/(1+log(beta)/log(n))},
    I(beta)=beta log(beta)-beta+1.                            (RLT4)

There is no independence assumption between W and the count.
Independent observation randomness may be adjoined to the probability
space; the same L is the density on that enlargement.

Proof. Holder and W^r<=W for r>=1 give

    log E_(Q_n) W
      <= [A(n^q-qn+q-1)-(q-1)D]/q.

Choose q=1+log(beta)/log(n)>1. Then n^q=n beta and
(q-1)[A(n-1)+D]=An beta log(beta).
The numerator is therefore exactly

    An[beta-1-beta log(beta)]=-An I(beta).

This proves RLT4. The displayed q minimizes the numerator of this
Holder bound; no claim that it globally optimizes the quotient is needed.

For beta>=1+eta with fixed eta>0 and beta bounded above,
RLT4 yields exp(-c_eta An). For beta tending to one, write
g=D-D_n>0. Since I(1+z)=z^2/2+O(z^3),

    log E_(Q_n)W
       <=-(1+o(1)) g^2/[2An(log n)^2]                        (RLT5)

when g/(An log n)->0 and log(n) stays bounded away from zero.
In particular g/sqrt(V_n)->infinity is sufficient in this small-relative-gap
regime. The exact formula RLT4 should be used outside that regime.

## 3. A matching generic lower obstruction

The threshold D_n is not an artifact of a fixed Holder exponent.
Suppose along a sequence

    D_n-D>0, (D_n-D)/sqrt(V_n)->infinity.                      (RLT6)

Take the count event

    E={log L>=D}, W=1_E.

By the inverse density relation,

    P(E)=E_(Q_n)[L^(-1)1_E]<=exp(-D)=delta.                   (RLT7)

But Chebyshev under Q_n gives

    Q_n(E)>=1-V_n/(D_n-D)^2 ->1.                              (RLT8)

Thus no theorem based ONLY on the bound 0<=W<=1 and E_P W<=delta
can retain a vanishing error across RLT6. These events depend only
on the genuine reset count; the actual spatial dynamics are untouched.
They are not shown to be native classifier errors, curvature defects,
or target counterexamples.

At D=D_n+O(sqrt(V_n)) this argument supplies no universal vanishing claim.
When M=An tends to infinity, the ordinary Poisson central limit calculation
also shows why the scale sqrt(V_n)=sqrt(An) log n is the natural
log-likelihood fluctuation window. No central limit theorem is needed
for either rigorous separation statement RLT4 or RLT8.

## 4. Count-weighted bounded errors

For any fixed k>=0, Cauchy--Schwarz and W^2<=W give

    E_(Q_n)[(1+N_H)^k W]
       <=(E_(Q_n)(1+N_H)^(2k))^(1/2)
                                      (E_(Q_n)W)^(1/2)
       <=C_k(1+An)^k (E_(Q_n)W)^(1/2).                       (RLT9)

The last inequality is the elementary Poisson moment bound, obtained
for integer powers by factorial moments and for other fixed powers by
rounding up or Holder. Thus the regime beta>=1+eta transfers all fixed
polynomial count weights with an exponentially vanishing remainder.

This is useful for specified bounded exit/fidelity events whose actual
reset-source count is retained. It does not transfer an arbitrary
unbounded curvature functional from its first moment. CAC's stopped
bounded likelihood remains the separate appropriate input for that task.

## 5. The diffusive long-horizon specialization

ARH observes physical horizon H=nT with fixed T>0. Then

    A=a nT, M=aT n^2,
    D_n=aT n[n log n-n+1],
    V_n=aT n^2(log n)^2.                                     (RLT10)

If a native bounded error obeys E_P W<=C exp(CH) alpha, define its
actual D as log(1/[C exp(CH) alpha]); do not silently discard the
horizon factor. If n->infinity and, for fixed 0<eta<1,

    aT n^2 log n <=(1-eta) log(1/alpha),                      (RLT11)

then CH=O(n) is lower order and beta is eventually separated above one.
Choose a fixed beta_0>1 below that lower bound and use
q=1+log(beta_0)/log(n) in the same Holder calculation. Since the
actual D is at least the D corresponding to beta_0, this gives
the bound with beta_0, whether or not the actual beta stays bounded.
Consequently

    E_(Q_n)W<=exp(-c_eta n^2).                                (RLT12)

In particular n can have the scale

    n = c sqrt[log(1/alpha)/log log(1/alpha)],
    aT c^2/2<1,

up to harmless rounding. This is stronger than applying ARH with one
fixed Holder exponent, whose displayed sufficient condition is
n^(q+1)=o(log(1/alpha)) for fixed q>1.

Conversely, if aT n^2 log n >=(1+eta)log(1/alpha) and n->infinity,
the count construction RLT7--8 gives bounded observables with
E_P W<=alpha but E_(Q_n)W->1. This establishes the leading threshold
for generic bounded-error transfer. It is not a sharp threshold
assertion for the special native decoder.

The required original native budget through H=nT remains an explicit
input. The calculation does not extend a fixed physical research strip
or the original true-exit buffer.

## 6. Why the final-flight trace is still not paid

FRTC/FSD has a quantitative noisy comparison for its own accelerated
Gaussian-reset law, at widths no smaller than a fixed multiple of
q^(-1-1/sigma). ARH has a different fixed-profile, long-horizon law
and a weak bounded-drift diffusion limit. Their laws and quantitative
comparators must not be interchanged.

Even in a setting where a polynomial-in-rate observation comparison
is available, RLT alone cannot align it with a polynomial-in-alpha
native fine window. RLT11 allows only a logarithmic scale of n,
whereas alpha^b is smaller than every fixed negative power of n.
This is an incompatibility of these stated certificates.

The causal Gaussian-mark correction considered during this derivation
also does not remove the issue. Past residual displacement can be
corrected at a later fresh reset by a predictable mean shift, but the
last residual flight after the final reset remains. Matching that
terminal displacement by choosing the previous fresh mark from future
noise would be anticipative; the residual coefficient may depend on
that mark, so no invertible change of variables is justified.
This is an identified failure of that proposed argument, not a general
impossibility theorem.

The next substantive gate is a trace estimate exploiting the SAME native
field, its original colors and actual lower row on the final flight.
A weak Brownian limit, rate-optimized likelihood and small bounded exit
probability do not supply it.

## Source and review packet

- ARH, `research/2026-11-10-transport/notes/
  accelerated_reset_renewal_and_bounded_drift_diffusion_limit.md`,
  blob `a9062efc0d77201e1f26605018251cc48eaa855b`.
  Read completely; RLT1--3 restate and refine its actual reset likelihood.
- CAC, `research/2026-11-10-transport/notes/
  capped_broad_source_acceleration_preserves_full_native_curvature.md`,
  blob `f851e6d090107fb650ffa65b4e550c12bd28c709`.
  Read completely. Its prior n-squared-log-n scale and unbounded-work
  advantage are explicitly retained.
- FRTC, `research/legacy-root/notes/2026-10-27a/
  fast_reset_trace_resolution_criterion_20261027a.md`,
  blob `6fa58fc0b599721af70d623cb091d6d065976a6b`.
  Read completely for the exact noisy trace and limiting-order boundary.
- HST, `research/2026-11-10-transport/notes/
  high_rate_seeded_reset_total_variation_and_uniform_source_refit.md`,
  blob `4f6bd2a92baa18b9baa033985f7d40865440438a`.
  Read completely; its all-observation same-law refit is not a
  comparison with instantaneous products or Brownian occupation.

Requested audit: reconstruct RLT4's exponent substitution, the reverse-density
event RLT7, the gap/fluctuation directions, and the exact horizon in RLT10.
The native interpretation and scope exclusions are part of the statement.
