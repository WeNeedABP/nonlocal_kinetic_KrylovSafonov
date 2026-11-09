# A first genuine product-velocity source carries a native finite cohort

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.
Abbreviation: FPC.

Status: **written auxiliary theorem; independent audit requested**.
The product structure is claimed at the true birth only. The post-birth
law is the original common Hunt continuation, and no receiving score is
propagated by fiat.

## 1. Fixed common law and one actual first source

Let `(Z_t,I)`, `Z=(X,V)`, be the fixed common strong Markov kinetic
family on `[0,T]`, with immutable binary initial tag and the same
pointwise increment-even row for either tag. Assume the usual upper
stable bound and the native ordinary phase risk estimate

    r(t)=E[(I-b(t,Z_t))^2] <= D,       0<=t<=T.       (FPC1)

The canonical deterministic future trace `b^fine` and its cadlag
path version `B` are those of OPRT/OPS. In particular

    E sup_(0<=t<=T)|I-B_t|^2 <=4D,                    (FPC2)

on a strict prefix of the common-family horizon. If needed, choose
the stated `T` strictly below that horizon throughout.

Fix a deterministic interval `[a,b]` inside `[0,T]`, `Delta=b-a>0`,
and the CBR3 genuine product-velocity source

    J_z(dv')=q 1_(|v|<=R0) r_ell(v')dv',             (FPC3)

where `q>0` is the fixed dominated rate and `r_ell` is the probability
density with the first/second relative score bounds in CBR2. This
channel is obtained by marking actual jumps. It is not subtracted
from the full row, so its possible failure of increment evenness
creates no residual-law drift claim.

Let `S` be the first marked source event after `a`, with `S=infinity`
if none occurs by `b`, and set `E={S<=b}`. Keeping the original path
and marks, the exact joint receiver measure is

    P(S in ds,X_S in dx,I=i,V_S in dv)
      = q ds m_s(dx,i) r_ell(v)dv,                  (FPC4)

    m_s(dx,i)=E[1_(S>=s)1_(|V_(s-)|<=R0)
                         1_(I=i) delta_(X_(s-))(dx)].

This is the predictable compensation formula for the first-event
indicator. Its time integral has at most one point on every path.
There are no deterministic-time jump atoms, and `X` is continuous,
so ordinary-time and pre-jump conventions agree in the `ds` measure.
The factor `r_ell` is independent of the complete incoming record,
including the tag. Selection of the first event changes `m_s`, not
this exact product factor.

## 2. Source mass and time-by-time tag balance

Suppose only that

    E int_a^b 1_(|V_s|>R0)ds <=epsilon Delta,
    0<=epsilon<1.

Writing `p=P(E)`, compensation and `P(S<s)<=p` give

    p=q int_a^b P(S>=s,|V_s|<=R0)ds
      >=q Delta(1-p-epsilon).

Consequently

    p >= q Delta(1-epsilon)/(1+q Delta).             (FPC5)

No conditional-Poisson or Cox formula is assumed for a state-dependent
source hazard. The source can change the future state and hence its
future hazard; the first-event compensator is sufficient.

For a coarse overlap with the birth time `S` revealed, total tag
balance is insufficient. Here is a stronger available condition.
Let `pi_i=P(I=i)>0` and assume, for `ds`-almost every `s in [a,b]`,

    P(|V_s|>R0 | I=i)<=epsilon,       i=0,1.          (FPC6)

The marked count has rate at most `q`, also under either conditional
tag law, since its actual compensator is predictable in the filtration
containing the immutable initial tag. Hence

    P(S<s | I=i)<=q(s-a),
    m_s(R^d,i)>=pi_i[1-epsilon-q Delta].             (FPC7)

If `epsilon+q Delta<=1/2`, the time-s receiver measure in (FPC4)
has both tag masses at least `q pi_i/2` per unit `ds`. Its total
mass per unit `ds` is at most `q`. Thus its normalized tag proportions
are at least `pi_i/2`, uniformly for almost every birth time.
The stable maximal estimate and an initial compact phase support
supply (FPC6) after one structural choice of `R0`; alternatively
(FPC6) can simply be kept as an explicit hypothesis.

If the original per-tag spatial p-moments are uniformly bounded on
the strip, where `0<p<min(1,sigma)`, the same conditional birth measures
have uniformly bounded spatial p-moments: their numerator is bounded
by the original tagged spatial moment and their denominator by (FPC7).
The new velocity has exactly the fixed `r_ell` law. The original
stable upper bound then propagates these moments under the actual
common continuation for any fixed remaining horizon. This is the
usual moment input for a fixed-positive-copy overlap; it says nothing
about a phase density for the physical descendant law.

## 3. A single event pays both native error and receiving refit

Disintegrate (FPC4) in `s`; write

    nu_s(dx,dv,di)=q m_s(dx,i)r_ell(v)dv,
    beta_s(x)=E[I | S=s,X_S=x].                       (FPC8)

The posterior given the complete birth phase and `S=s` is exactly
`beta_s(x)`, because the velocity factor is shared. The conditional
expectation is defined in the finite measure `nu_s`; zero-mass
fibers can be ignored. At `S`, the original trace `b^fine(S,Z_S)`
equals `B_S` on the selected event by OPS. Conditional orthogonal
projection gives the exact identity

    E[1_E (I-B_S)^2]
      = int_a^b int (I-beta_s(x))^2 dnu_s ds
        +int_a^b int [beta_s(x)-b^fine(s,x,v)]^2
                                           dnu_s ds
      <=4D.                                         (FPC9)

Every displayed integrand is nonnegative. Thus the ordinary source
birth risk and the receiver refit from the original full-phase
posterior to the source's spatial-only posterior are both paid by
one native maximal bound. There is no expected number of source
events multiplying the error; the source partition contains only
the first event. After normalization by the total source mass the
bound is `4D/p`, with (FPC5) supplying a structural `p>0` whenever
the stated parameters are structural.

## 4. The actual descendants retain a small native posterior ledger

Keep `S` as an immutable observed coordinate. For each birth time
`s`, evolve `nu_s` by the SAME common transition family `Q_(s,t)`.
Strong Markov conditioning at the actual stopping time `S` gives
exactly this descendant law; conditioning the first source does not
change the future generator once its true receiving state is fixed.
Let

    b_s(t,z)=E[I | S=s,Z_t=z],
    r_s(t)=int [I-b_s(t,z)]^2 d(nu_s Q_(s,t)),
                                                    s<=t<=T. (FPC10)

These are finite-mass risks, so no division by a small time-fiber
mass is hidden. For a fixed `t>=b`, use the original decoder
`b(t,z)` and its optimality on each source cohort:

    int_a^b r_s(t)ds
      <=E[1_E (I-b(t,Z_t))^2] <=r(t)<=D.             (FPC11)

The same assertion with `s<=min(b,t)` holds at earlier deterministic
times, using the event `{S<=t}`. Orthogonal projection also pays the
ordinary-time refit between `b_s(t,z)` and the original `b(t,z)`
on the selected descendant measure, with total at most `D`.

For almost every `s`, the normalized cohort uses a common Markov
continuation and a fixed initial tag law. Apply OPRT and OPS to that
cohort, then multiply by its birth mass and integrate in `s`.
Measurable posterior versions can be obtained by including `s`
as the immutable coordinate in the standard Borel state space;
the same deterministic future-averaging construction produces the
cohort receiving trace. The nonnegative Fubini/Tonelli passage gives

    int_a^b E_(nu_s) sup_(s<=t<=T)
                    |I-b_s^fine(t,Z_t)|^2 ds <=4D,   (FPC12)

and the full actual-row energy inequality

    int_a^b int_s^T int mu_(s,t)(dz) int q_actual(t,z,w)
       [b_s^tr(t,z+(0,w))-b_s(t,z)]^2 nu(dw)dt ds
      <=int_a^b [r_s(T)-r_s(s)]ds <=D.               (FPC13)

The first inequality includes all physical marks and true receivers.
It is the cohort's own posterior, not a replacement of the global
posterior on a changed prior. The original physical risk at `T`
pays its total terminal risk by (FPC11).

## 5. What the product birth does, and does not, control

At each exact birth time, CBR2 applies to (FPC4), with arbitrary
actual attached coefficient row, and gives its normalized paired
positive-current bound

    B_s^birth(h)<=C/(ell^sigma+h).                   (FPC14)

The constant does not depend on `s`, the spatial tag geometry, or
the finite mass. This remains true after adding `S` as an observed
coordinate and integrating the positive-current and risk numerators.

Equations (FPC11)--(FPC13) provide the new finite-cohort native
control at positive physical ages. They do NOT propagate the
vertical density-score bounds used in (FPC14).

The transport mismatch is already exact for a free flight. If a
birth law is `mu_i(dx) r_ell(v)dv`, its age-c law is the pushforward
by `(x,v)->(x+c v,v)`. After any positive common convolution,
the relative scores inherited from `r_ell` act in the direction

    D_c=grad_v+c grad_x,                             (FPC15)

not in `grad_v`. Distributionally, differentiating the source v
variable transfers `D_c` to the receiving density. For a spatial
atom and fixed `c>0`, the zero-copy limiting measure is supported
on `x-cv=x0`. A uniform pure-velocity relative first-score bound
as the copy tends to zero would imply uniform bounded domination
under small vertical translations, by integrating the logarithmic
derivative. Weak passage would give the same domination for that
limiting measure. Any nonzero vertical translation moves its
support to a disjoint parallel plane, which is impossible.
This free-flight observation is a geometric diagnostic, not a
stable-elliptic counterexample: the actual remaining stable noise
could supply new smoothing, and proving the required quantitative
version is precisely the open propagation obligation.

The next concrete question is whether the paid cohort energy
(FPC13), together with actual kinetic transport and the fixed upper
row, controls the difference between the tilted birth derivative
(FPC15) and the physical receiving direction, or directly controls
the integrated signed normalized current. No such inference is
included in (FPC14).

## Frozen dependencies

- CBR, `research/2026-10-29-window/binary_curvature_budget_and_fresh_receiver.md`,
  blob `5dd3b3572b229db29b7b87e036d95964a0d24507`.
- OPRT, `ordinary_posterior_cadlag_receiving_trace.md`,
  blob `a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`.
- OPS, `ordinary_posterior_stopping_time_version.md`, current v3;
  its mathematical v2 (including the maximal inequality) is preserved
  at blob `d444564019610c59260ca6061ac762069427bf51`.
- The actual source construction uses only the CBR dominated marking
  on the same common family. FPR's exact row is an eligible instance;
  no change of its small-jump law is used.
