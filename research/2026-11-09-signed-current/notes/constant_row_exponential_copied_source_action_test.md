# A constant-row test retains a first-order copied source action

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.
Abbreviation: ECS.
Status: **written actual-source method test; independent audit requested**.

Even the complete copied birth/outflow source action, with its favorable
birth-refit square retained, need not be `o(h)` when the corresponding
uncopied spatial information loss is `o(h)`. This happens for a constant
full stable row and one genuine first product-velocity reset. The example
does not have a vanishing ORIGINAL native budget on a fixed physical
horizon and does not refute the kinetic Hölder target.

## 1. Precise scope and notation

Work in `d=1`, fix `1<sigma<2`, and let the actual velocity be a symmetric
stable process with constant row `q0>0` against
`nu(dw)=|w|^(-1-sigma)dw`. Set `X'=V`. The full receiving tail and all
actual jumps are present. Fix a reflected independent kinetic copy
`g_tau^A` with `0<A<q0`, and write

    C_tau lambda=lambda*g_tau^A

for phase convolution at each retained physical time. There is no time
convolution; physical time is always part of the observation.

For a finite tagged measure `lambda`, let

    R(lambda)=int b_lambda(1-b_lambda)d lambda,
    b_lambda=d lambda_1/d lambda.

Use HSA's actual birth measure `B` and exponentially surviving occupation
`M_h`, with fixed source window `[0,b]` and fixed cap `T>b`. Put

    A_h=M_h/h,       E_h=true capped terminal face.

Thus the COMPLETE arrival record is `A_h+E_h`, with the same total tag
masses as `B`. For the copied interior arrival and birth, define

    P_h=C_tau A_h,        Q=C_tau B,
    u_h=b_(P_h),         beta=b_Q,
    J_h=int Q |beta-u_h|^2.                           (ECS1)

The complete birth/interior-outflow source action in the backward risk
identity is

    S_h(tau)=R(P_h)-R(Q)-J_h.                         (ECS2)

The sign and the negative square are those of EAE's exact source
linearization. Any additional true terminal source action has absolute
value at most a fixed multiple of `E_h(total)` and will be retained as
an explicitly bounded error below.

We construct the source independently of `h` and prove that

    R(B projected to (t,x))=0,
    R((A_h+E_h) projected to (t,x))
                  <=C h^(1+sigma)+C exp(-c/h)=o(h),  (ECS3)

but for at least one FIXED positive copy age `tau0`,

    liminf_(h->0) S_h(tau0)/h >0.                    (ECS4)

In particular the negative copied birth-refit square has not been
discarded to obtain the obstruction.

## 2. An actual first reset with compact pure spatial birth labels

Start the original law with balanced initial bit `I`, positions
`x_0=-a`, `x_1=a`, where `a>0` is fixed, and velocity zero.
The constant-row dynamics is independent of the initial position, so
the two full tagged laws are spatial translates of one common law.

Choose a smooth probability density `r_c`, compactly supported in
`[-R_b,R_b]`. Let

    kappa(v)=kappa0(1+v^2)^(-(1+sigma)/2),
    J_v(dv')=kappa(v) r_c(v')dv'.                    (ECS5)

For a sufficiently small FIXED `kappa0>0`, this is a dominated actual
jump channel. Indeed, on the support of `r_c`,

    |v'-v|<=C_(R_b)(1+v^2)^(1/2),

so `kappa(v)r_c(v')|v'-v|^(1+sigma)` is uniformly bounded by a constant
times `kappa0`. Choose that constant below `q0-A` if a source below the
copy-excess row is desired. Marking this channel does not change the
underlying constant actual row. Its total rate is bounded.

Let `S` be the first such actual marked event, retained only when
`S<=b`. Choose `psi` smooth, `0<=psi<=1`, equal to one near zero,
and supported in `[-a/4,a/4]`. At `S`, retain the birth with independent
acceptance probability

    psi(X_S-x_I).                                    (ECS6)

This depends on the known prebirth record and initial bit, but NOT on
the receiving velocity. `X` is continuous. It therefore preserves the
exact product receiver `r_c`. Under the spatial translation coupling,
the acceptance event and `S` have the same law for both initial tags.
The retained event is known at `S`; the physical future after the true
receiver is still the same constant-row family.

Write its birth density in time as

    B(ds,dx,dv,di)=nu_s(dx,dv,di)ds,
    nu_s(dx,dv,di)=m_s^i(dx)r_c(v)dv,
    m_s^i(dx)=E[1_(S>=s)1_(I=i) kappa(V_(s-))
                   psi(X_(s-)-x_i)delta_(X_(s-))(dx)]. (ECS7)

The independent acceptance mark has already been averaged in this
formula. This is the first-event compensation identity, not a
conditional-Poisson formula.

At `s=0`, each incoming mass is `kappa(0)/2`. Its weak continuity for
small `s` follows from the ordinary stable kinetic process with the
bounded marked killing; an explicit generator calculation is given
in Section 5. Choose one small fixed `b>0` so both time-fiber masses
remain bounded below by `kappa(0)/4`. The source has positive fixed
total mass `p`, and its time-fiber tags are balanced by translation
invariance.

At every retained birth,

    |X_S-x_I|<=a/4,       |V_S|<=R_b.                (ECS8)

Thus the SAME deterministic spatial bit

    chi(x)=1_(x>0)

equals `I` at birth. The birth phase is compact, both tags have positive
mass at every source time, and the tag is genuinely a spatial birth
datum. No terminal singularity or measurable coefficient is involved.

## 3. The uncopied short-age loss is smaller than the age

Conditional on the true birth record, the postbirth velocity increments
are a new symmetric stable process `L_r` of row `q0`. At physical age `u`,

    |X_(S+u)-X_S|<=u R_b+u sup_(r<=u)|L_r|.

Every birth is at distance at least `3a/4` from the sign interface.
For `u` below one fixed positive `u0`, a wrong sign therefore implies

    sup_(r<=u)|L_r|>=c_a/u.

The stable maximal bound gives

    P(chi(X_(S+u))!=I | F_S)<=C u^(1+sigma),
                                                       0<u<=u0. (ECS9)

For larger ages use the trivial bound one. Averaging the independent
exponential age and keeping the actual cap yields

    error(A_h,chi)<=C p h^(1+sigma)+p exp(-u0/h),
    error(E_h,chi)<=p exp(-(T-b)/h).                 (ECS10)

This proves ECS3. In fact the own FULL-phase birth-to-death posterior
risk is no larger, since the same spatial bit is an available decoder
and the true birth risk is zero.

For `sigma>1`, the scale `D_h=h^(1+sigma)` satisfies `sqrt(D_h)=o(h)`.
Thus even a small own birth/death risk budget at that scale is compatible
with this example. The original full-population fixed-horizon native
budget is a different object and is not asserted to tend to zero.

## 4. Exact constant-row copy chronology gives a positive copied gap

Let `E_u(x,v)=(x+uv,v)`, and let `Q_u^c` be the additive kinetic
forward transition of row `c`. The genuine reflected-copy identity is

    (nu Q_u^A)*g_tau^A
                    =(E_u)_#(nu*g_(tau+u)^A).        (ECS11)

For example its Fourier factors are identical: the combined noise
exponent integrates `|eta+r xi|^sigma` over `-tau<=r<=u` after the
free-shear substitution. Equivalently it is the exact SFC directed
transport cancellation. This identity includes the physical free
flight and its spatial/velocity correlation.

Since `q0>A`, the actual transition adds an independent forward kinetic
noise of row `q0-A` to the right-hand side of ECS11. An invertible common
shear preserves Bayes risk, and an additional common independent noise
can only increase it. Therefore

    R((nu Q_u^(q0))*g_tau^A)>=R(nu*g_(tau+u)^A).      (ECS12)

First reveal the age `u`. Then the observed physical time `t=s+u`
identifies the birth time `s`, and the deterministic shear can be
undone. Define

    r_B(tau)=R(C_tau B)
            =int_0^b R(nu_s*g_tau^A)ds.             (ECS13)

When the age is hidden, risk can only increase. Equivalently, finite
measure Bayes risk is concave and homogeneous under mixtures. Keeping
only ages `0<u<T-b`, for which EVERY birth is before the cap, gives

    R(P_h)>=int_0^(T-b) e^(-u/h) r_B(tau+u)du/h.     (ECS14)

The omitted longer-age terms are nonnegative. Subtracting `r_B(tau)`
retains the exact missing survival mass:

    R(P_h)-R(Q)
      >=int_0^(T-b)e^(-u/h)[r_B(tau+u)-r_B(tau)]du/h
                          -e^(-(T-b)/h)r_B(tau).    (ECS15)

The function `r_B` is nondecreasing. The copy noise itself has independent
age increments along `D_-tau w=(-tau w,w)`; its Bayes-risk derivative is
the usual nonnegative additive-noise square in that direction. On every
strict positive-age interval this derivative is finite and `r_B` is
locally absolutely continuous. One may verify the needed score bound by
the exact time-reversal symmetry

    g_tau(x,v)=g_tau(-x-tau v,v):

the direction `D_-tau` becomes the pure vertical direction under this
linear map, so the genuine-copy vertical derivative bounds apply.

The compact separated spatial births give `r_B(tau)->0` as `tau->0`
by the sign decoder and the small spatial-noise tail. At every positive
age, strict positivity of the genuine copy density and the two positive
time-fiber tag masses imply `r_B(tau)>0`. Hence there is a fixed positive
age `tau0` at which the ordinary derivative exists and

    r_B'(tau0)>0.                                    (ECS16)

At such an age, the elementary approximate-identity calculation in
ECS15 gives

    liminf_(h->0)[R(P_h)-R(Q)]/h>=r_B'(tau0)>0.       (ECS17)

This lower bound already shows that the uncopied `o(h)` information
comparison does not transfer to a new independent copy. Section 5
checks that its favorable birth-refit square is smaller than `h` in
this very example.

## 5. The copied birth-refit square is `o(h)`

All arguments in this section fix one positive copy age, in particular
the `tau0` from ECS16. Write the colored copied birth densities as

    q_i(s,o)=(nu_s^i*g_tau^A)(o),        0<=s<=b.

They are strictly positive for every output `o` and every source time
in this interval. They are `C^1` in `s` as `L^1(do)` functions, with a
uniform derivative bound. Here are details for that assertion, so no
regularity of a general birth measure is being assumed.

Before its first marked reset, the actual process has sub-Markov test
generator

    G^- phi=v partial_x phi+L_(q0)phi-J phi,
    J phi(x,v)=kappa(v)int r_c(v')phi(x,v')dv'.        (ECS18)

The last term is `-J phi`, not merely `-kappa phi`: the killed event
is an actual marked jump with its receiving value. Let

    K_tau(o;x)=int r_c(v')g_tau^A(o-(x,v'))dv',
    F_o^i(x,v)=kappa(v)psi(x-x_i)K_tau(o;x).

Then `q_i(s,o)` is the prebirth semigroup applied to `F_o^i`, with the
initial tag mass. Directly,

    G^- F_o^i
      =v kappa(v)[psi_i'(x)K_tau+psi_i(x)partial_x K_tau]
        +psi_i(x)K_tau[L_(q0)kappa(v)-c_kappa kappa(v)],
    c_kappa=int r_c(v')kappa(v')dv'.                 (ECS19)

The functions `v kappa(v)` and `L_(q0)kappa(v)` are bounded. The genuine
positive-age copy and its spatial derivative are integrable. Therefore

    sup_(x,v) int |G^- F_o^i(x,v)|do <infinity.

The displayed functions are bounded continuous functions of the phase
with values in `L^1(do)`. Dynkin's formula, or the bounded perturbation
formula for the prebirth semigroup, therefore yields the asserted
`C^1(L^1)` birth-density property. Strong continuity can be checked on
compact phase sets and then by tightness; no derivative of a hidden
coefficient is used. It also proves the positive small-time mass used
in Section 2.

For `0<t<b`, the interior arrival copied density is exactly

    p_(h,i)(t,o)
       =int_0^t e^(-u/h)[(nu_(t-u)^i Q_u^(q0))*g_tau^A](o)du/h.
                                                               (ECS20)

Let `z_h(t)=1-e^(-t/h)` and `p_tilde_(h,i)=p_(h,i)/z_h(t)`.
This normalization does not change its posterior. On the compact birth
phase support, the map

    u -> (nu_s^i Q_u^(q0))*g_tau^A

is differentiable at zero in `L^1`, uniformly for these finite source
measures, and is locally Lipschitz there with a uniform bound. To check
this, apply the actual generator to the smooth copied test: its transport
term has `L^1` norm at most `|v| ||partial_x g_tau||_1`, and its stable
term at most `C(||D_v^2 g_tau||_1+||g_tau||_1)`. Birth velocities are
compact. For small positive ages, `sigma>1` gives a uniform finite first
velocity moment, so the same integrated bound persists. The explicit
constant-row semigroup, or its bounded-test Duhamel formula, gives the
strong `L^1` derivative.

Combining this fact with the `C^1(L^1)` dependence of `q_i(t)` gives,
for every fixed `0<t<b`,

    [p_tilde_(h,i)(t)-q_i(t)]/h -> d_i(t) in L^1(do),
    ||p_tilde_(h,i)(t)-q_i(t)||_1 <=C h.             (ECS21)

The constant in the second line is uniform for `0<t<b`: the conditional
exponential age truncated at `t` has mean at most `h`. The derivative
`d_i(t)` is the ACTUAL postbirth copied generator derivative minus the
physical-time derivative of the copied birth density. It is not obtained
by applying a naive closed observed generator to `q_i`.

We use the following elementary finite-measure posterior fact. If two
positive colored densities `q_i` are strictly positive and
`(p_(h,i)-q_i)/h` converges in `L^1`, then

    int (q_0+q_1)|b_q-b_(p_h)|^2=o(h).               (ECS22)

Indeed the integrand is bounded by
`2 sum_i |p_(h,i)-q_i|`. Dividing that dominating bound by `h` gives
a uniformly integrable family. On any subsequence, take a further
subsequence where the `L^1` difference quotients converge pointwise.
Strict positivity of `q_0+q_1` then makes the posterior difference
`O(h)` pointwise, so the squared integrand divided by `h` tends to zero.
Uniform integrability and the subsequence principle prove ECS22.

Apply ECS22 at each `t` to the normalized density in ECS21. Its posterior
is `u_h`. The uniform `Ch` bound in ECS21 gives an integrable bound for
the refit divided by `h` on the fixed source-time interval. Dominated
convergence in `t` proves

    J_h/h ->0.                                      (ECS23)

There is no omitted initial-time boundary layer: dividing by `z_h(t)`
changes only mass, not posterior, and the conditional mean-age bound
in ECS21 is uniform down to positive `t`. There is no birth atom at
`t=0` or `t=b`. The birth measure vanishes outside `[0,b]`, so no extra
refit integral is created by the post-window arrival tail.

Equations ECS17 and ECS23 prove ECS4. The true capped face has mass at
most `p exp(-(T-b)/h)`, so every bounded terminal entropy pairing divided
by `h` tends to zero. The cap has been estimated, not discarded.

## 6. Exact limitation

This is an actual full stable common law, an actual first marked reset,
a legal prebirth selection, a genuine compact product receiver, retained
physical time, and an independent memoryless death clock. The copied
source test also retains its negative birth-refit square.

It rules out the implication

    uncopied spatial birth/arrival information loss=o(h)
       =>complete copied source action=o(h)

under those hypotheses alone. The missing derivative is the ordinary
copy-age information gain already present for a constant row; it is
not a singular-coefficient artifact.

The original fixed-horizon native near-binary classical-profile budget
does not tend to zero in this family. That stronger compatibility may
still control the source action together with other signed terms.
The example does not refute such a combined estimate, does not refute
the HSA or EBT identities, and is not a counterexample to the complete
kinetic regularity target.

## Exact interfaces used

- HSA v2, `hidden_first_source_age_resolvent_and_exact_faces.md`, blob
  `f217602b466765f49bdaad921292c9c1f033e22b`: true first-source measure,
  exponential occupation, physical-time supports and cap.
- SFC,
  `research/legacy-root/notes/2026-10-27a/standard_unrevealed_future_copy_balance_20261027a.md`,
  blob `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`: genuine reflected
  copy and its exact directed chronology. ECS11 is independently
  checked by the Fourier interval identity above.
- EAE, `exponential_age_observed_entropy_and_birth_square.md`, blob
  `fcf4498fe632050a10d1211475ba115b0be10b3e`: source action and its
  favorable birth-refit square. ECS2 states the tested action explicitly.
- EBT, `exponential_source_posterior_receiving_trace.md`, blob
  `1dd8b14c7c326386d61b02519ead8a9cdb0bb2b7`: own uncopied posterior
  energy. Its independently paid receiving trace is consistent with
  ECS3 and does not remove the copied action ECS4.
