# Independent reconstruction of the separable clock and smooth-source energy

Date: 2026-11-02. Auditor: `/root`.
Status: **NO_GAP_FOUND in the new interfaces**, with the inherited inputs
and proper-class restrictions stated below. This is written mathematical
scrutiny, not formal verification or an unrestricted-target resolution.

Frozen sources read in full:

- STV, `direct_separable_time_velocity_holder.md`, blob
  `98df6a095701ddf91875044ff729c9363b6ee37f`.
- SLA, `current_smooth_leaky_actual_source.md`, blob
  `1cc44981c04e0507d5d6cb2420d19bfa77ae6db7`.
- SDE, `current_smooth_source_doob_energy.md`, blob
  `4312b017dd924aaf4786477e9f5246444ea30d15`.

## 1. The separable physical clock uses the original generator

For the proper class `K=A(t)B(v)j(w)`, operational velocity has the
fixed Levy generator `L_j`. The additive clock
`q_u=int_0^u 1/B(W_r)dr` followed by the deterministic inverse of
`C(T)=int_0^T A(t0-r)dr` gives
`T'_u=1/[A(t0-T_u)B(W_u)]`. Its inverse therefore gives exactly the
backward-age generator and `X'=-V`. Positive Borel factors suffice.
There is no conditioning on a frozen physical continuation.

At a switch `s_k`, the weak derivative of `q_s` is the difference of
the two bounded plateau integrands evaluated at `s_k`, times
`1_{s>s_k}`. It is measurable at that deterministic switch and zero
before it. Composition with the Lipschitz inverse clock preserves the
weak chain rule. The arbitrary derivative value at the inverse clock's
null nondifferentiability set is harmless: the derivative of the inner
Sobolev map vanishes almost everywhere on its preimage of that set.
The resulting derivative has a bounded predictable version. These are
the exact facts needed for stochastic differentiation; no derivative
of the Borel function `B` is taken.

The integration-by-parts formula in STV4 separates the continuous
finite-variation clock from the cadlag residual martingale. Integrating
against a compactly supported parameter test first and using stochastic
Fubini proves the switch weak derivatives. Bounded predictable
integrands against the bounded-jump residual have all finite moments,
by the exponential compensator bound using its finite second jump
moment. The terminal derivative must instead be taken in the original
time integral, giving `-W_u T'_u`; this cancels the apparent terminal
martingale distribution. This proves the stated joint `W^(1,p)` bound.

## 2. The actual receiving map and its lower power bound

A cadlag residual path is regulated on the fixed compact interval.
Uniform finite-step approximation in `int Z dT`, with bounded clock
variation, proves continuity of the actual endpoint map in all switch
parameters. It therefore agrees with the continuous Sobolev
representative. The triangular inverse-duration formulas use only
uniformly bi-Lipschitz primitives, so the joint Sobolev bound passes
to the fixed physical `(T,y)` rectangle. A separate fixed-time Sobolev
statement is unnecessary.

On the small-residual event, the true position is the invertible affine
simplex map plus a continuous uniformly small error. The strict margin
gives coverage by Brouwer's theorem, without a Lipschitz estimate for
the error. Markov's inequality supplies a positive-probability event
with a bounded joint Sobolev norm, for EACH fixed nuisance mark tuple.
That quantifier is enough for subsequent Fubini integration; a single
event uniform over all nuisance tuples is not claimed.

For a continuous `W^(1,p)` map in dimension `n=d+1`, `p>n`, the image
estimate follows by covering an open neighborhood of the preimage by
Whitney cubes, applying Morrey's inequality on their enlargements, and
then Holder's inequality in the cube sum:

    |F(E)|^* <= C ||F||_(W1p)^n |E|^(1-n/p).

The same argument gives the required Lusin N property. With `p=2n`,
coverage forces a quadratic lower bound for the entire preimage of
each target set. Noninjectivity does not reverse this inequality.
The final reset mark changes only velocity and has unit receiving
Jacobian. Integrating its slices and using Jensen preserves the power
two for full space-time-phase target sets.

If `mu(E)>=c_*|E|^2`, remove the null support of the singular part and
test `E={p<c}` for its density. This gives `|E|<=c/c_*`. For two laws
on a common box of volume `V`, choose `c=c_*V/4`; their common density
mass is at least `c_*V^2/8`. Thus this weaker receiving estimate still
pays ASH's uniform oscillation contraction. The already audited exit
tail and Holder iteration apply because separability and the original
ellipticity bounds survive every required dilation and translation.

## 3. A fixed leaking smooth source preserves the contradiction

SLA makes one smooth marked restriction of the original A channel,
before all age and observation limits. Outer regularity permits its
off-carrier birth mass to be less than a fixed `epsilon<L_E/4`, while
the cutoff equals one on the compact positive-source carrier. A smooth
normal approximation with a strict transverse mark cutoff retains the
uniform on-carrier gap and TSE's original escape estimate. The entire
off-carrier contribution is at most its finite birth mass, since the
age kernel has integral at most one.

Uniform integrability at fixed velocity observation would give weak
`L1` convergence against the exact indicator of the carrier. Its
recent mass is at most `epsilon+o(1)`, whereas the narrow receiving
limit has carrier mass `L_E>epsilon`. This is a contradiction for ONE
fixed source. It does not require leakage to tend to zero or permit a
moving carrier or an exchange of observation limits.

The accepted rate is `g=W a(t,X,V)` with one smooth compactly supported
`a`; the whole old weight is `G=2-W`. These are different weights.
Smoothness of `a` does not make the source-to-old conditional ratio
smooth. The zero-leak quantitative source estimates are not inherited.
This audit uses TSE's previously established hyperplane-carrier and
actual postbirth escape inputs; it does not reprove that reduction.

## 4. Retaining the full clock requires its atomic drift

Under SDE's stated upper-q clock construction, scheduled B marks remain
even with conditional second moment at most `Cq`. At ordinary times,
paired Taylor differences and the upper row bound pay the drift and
bracket of `W a`. At a scheduled time, the predictable mean and centered
second moment are at most `Cq`. Thus the correct conditional clock is

    A_C(t)=t+sum_(r<=t) q_r,
    dg=xi dA_C+dM,  |xi|<=C,  d<M><=C dA_C.

It is not `dt` alone. The fixed upper q cutoff and finite first q moment
give all finite moments of `A_C(T)` by the Poisson Laplace functional.

For any normalized nonnegative age kernel `k`, let `a_k(r)=int_0^r k`.
Conditional integration of this exact decomposition gives

    R_s^t=a_k(t-s)g_s
          +E_s int_(s,t] a_k(t-u)xi_u dA_C(u).

There is no inverse age scale in the drift remainder. Its clock-average
is `O(t-s)`, but its leading term is generally order one.

## 5. One Hilbert martingale pays every moving terminal

Conditionally on the full clock, form the SINGLE martingale
`N_s=E_s[xi_.]` in `L2(dA_C)`. Its jump energy is at most
`C A_C(T)`. The jump of the previous representation at fixed terminal
`t` is

    Delta R_s^t=a_k(t-s)Delta M_s
       +int_(s,t] a_k(t-u)Delta N_s(u)dA_C(u).

At a scheduled atom, the removed lower-endpoint term is
`-a_k(t-s)xi_s Delta A_C(s)`. It cancels the predictable part of
`a_k(t-s)Delta g_s`; predictability gives no jump of `N` in that atom's
coordinate. This is the key chronological cancellation. For a common
version, first prove the identity at rational terminal times for finite
clock/orthonormal approximations; continuity of `a_k` and the bounded
linear integral functionals then extends it to each actual jump and
all terminals. Evaluation at a deterministic moving terminal does not
differentiate that terminal.

Since `0<=a_k<=1`, Cauchy--Schwarz gives, uniformly in the kernel,

    E sum_s |Delta R_s^(t(s))|^2
       <=C E[A_C(T)+A_C(T)^2]<infinity.

The inherited quadratic Palm bound consequently has an age-independent
budget. The correlated state term is paid by Cauchy--Schwarz with the
fixed-R score bound and physical second jump moment. The finite A
current-birth factor remains `k(t-s)`. The result does NOT bound the
individual fine spatial Student current or make the future term small.

## 6. Scope relative to the inherited repository results

The older XIH statement and its counter-audit cover ALL position-
independent `k(t,v,w)`, conditionally on the stated sharp-failure,
classical-realization and spatial-label reduction chain. ASC and its
root audit similarly cover `kappa(a t+b dot x,v,w)`, including every
autonomous kernel in dimension one. This audit read those statements
and interface reviews; it has not reaudited their entire dependency
chain. SAC/ASH/STV are independent constructive proofs for subclasses,
not enlargements of those earlier theorem scopes. Arbitrary measurable
dependence on the full spacetime base remains unresolved.
