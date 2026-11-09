# The actual source commutator and copied birth-time regularity

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.
Abbreviation: SCW.
Status: **exact weak source identities and a structural first-order
commutator bound; independent audit requested**.

This note identifies a test class on which the actual first-source
calculus is valid without differentiating the physical row. It also
proves time regularity of the copied BIRTH density. These facts do not
assert that an actual resolvent preserves spatial derivatives, and do
not pay MRA's second prior increment automatically.

## 1. Fixed genuine source and conventions

Let the unchanged kinetic Hunt law have generator

    G=partial_t+v.grad_x+L_q,
    L_q F=(1/2)int q(t,x,v,w)delta_w^2 F nu(dw),

where `q` is Borel, increment-even, and lies in one fixed positive
interval. Use the full receiving tail. Choose one fixed genuine
finite gain kernel

    (J F)(t,x,v)=kappa(v) int r(v')F(t,x,v')dv',     (SCW1)

dominated by the actual jump kernel. Here `kappa>=0` is smooth and
supported in `|v|<=R0`, with bounded derivatives through order two;
`r` is a probability density supported in `|v'|<=Rb`. Such a smaller
fixed source can be selected using the lower stable row. Its marks
are attached to the original jumps. No residual evenness is assumed.

Let `S` be its first event after deterministic time `a`. Before that
event put

    zeta_t(dz,di)=P(S>t,Z_t in dz,I=di),
    B_t=zeta_t J,          a<t<b<T.                 (SCW2)

The first-source survival is part of `zeta`. Its killed generator is
`G-J`, not `G-kappa`: killing at a source removes its receiving GAIN.
The birth interval is `[a,b]`. Both ends will be retained. Additional
prebirth selections or true exits introduce their corresponding
boundary measures; they are not silently included in SCW2.

All identities hold separately for each immutable tag. Write
`bar F(t,x)=int r(v')F(t,x,v')dv'` and
`bar kappa=int r(v')kappa(v')dv'`.

## 2. Exact weak first-source commutator

For a bounded test `F`, continuously differentiable in `(t,x)` and
twice continuously differentiable in velocity, with the displayed
generators bounded or justified by stopped localization, killed Dynkin
applied to `JF` gives

    int_a^b B_t(GF)dt
       =zeta_b(JF_b)-zeta_a(JF_a)
          +int_a^b zeta_t([J,G]F+J^2F)dt.          (SCW3)

Here `[J,G]=JG-GJ`. Direct expansion gives

    [J,G]F
      =kappa(v)int r(v')(v'-v).grad_xF(t,x,v')dv'
       +kappa(v)int r(v')L_qF(t,x,v')dv'
       -(L_q kappa)(t,x,v)bar F(t,x),              (SCW4)

and

    J^2F=kappa(v)bar kappa bar F(t,x).              (SCW5)

The two `partial_t F` terms cancel in the commutator. There is no
`partial_t q`, `grad_x q`, or `grad_v q` in SCW4. The row inside the
receiver average is the ACTUAL row at that receiving state, not the
incoming row moved to a receiver.

For comparison, if `B_t^all=mu_t J` is the intensity of ALL events of
the same source under the conservative original population, then

    int_a^b B_t^all(GF)dt
       =mu_b(JF_b)-mu_a(JF_a)
          +int_a^b mu_t([J,G]F)dt.                (SCW6)

There is no `J^2` term in SCW6, because no first-source killing is
present. This distinction is useful when using ASR's all-event source
potential.

If `F` has bounded phase derivatives through order two, SCW4 has the
bound

    ||[J,G]F||_infinity
       <=C[||F||_infinity+||grad_xF||_infinity
                                      +||D_v^2F||_infinity],
                                                        (SCW7)

where `C` depends only on the fixed row bounds and source parameters.
For the nonlocal term, use `|delta_w^2F|<=||D_v^2F|| |w|^2` for
small marks and `4||F||` on the full tail. The same estimate bounds
`L_q kappa`. No regularity of `q` enters.

## 3. The copied birth density is absolutely continuous in time

Fix one probability density `k` on phase with
`grad_x k in L^1`. It can be the genuine positive-age kinetic copy,
with or without an extra fixed coarse factor. Define

    K_o(x)=int r(v')k(o-(x,v'))dv',
    p_(B,i)(t,o)=int zeta_(t,i)(dx,dv)kappa(v)K_o(x).
                                                        (SCW8)

This is the true copied birth density `B_(t,i)*k`. For almost every
time its derivative, in `L^1(do)`, is

    partial_t p_(B,i)(t,o)
       =int zeta_(t,i)(dx,dv)
          [kappa(v)v.grad_x K_o(x)
             +(L_q kappa)(t,x,v)K_o(x)
             -kappa(v)bar kappa K_o(x)].           (SCW9)

In particular,

    ||partial_t p_(B,i)(t)||_(L^1)
       <=C zeta_(t,i)(total)[1+||grad_x k||_(L^1)]
                                                        (SCW10)

and the map `t -> p_(B,i)(t)` is absolutely continuous in `L^1`.
For the all-event source `mu_tJ`, omit the last negative term in
SCW9 and replace `zeta` by `mu`.

To prove this, apply the killed martingale identity to the source
test `kappa(v)K_o(x)`, first with bounded smooth output integration
tests. Its velocity dependence is ONLY `kappa(v)`, so the collision
term is `(L_q kappa)K_o`; it does not differentiate the receiving
row or the unsmoothed law. Fubini and
`int K_o(x)do=1`, `int|grad_xK_o(x)|do<=||grad_xk||_1` give SCW10.
The resulting vector-valued integral equation proves the stated
absolute continuity. Smoothing `k` and passing in `L^1` extends the
formula to the stated kernel class.

Thus copied birth time regularity is available at each positive copy
scale even when the physical row is merely Borel. Its constant grows
with the copy's spatial derivative norm. It is not a uniform
zero-copy bound, and it is not a relative bound on
`partial_t p_B/p_B`.

## 4. A structural weak commutator for the capped resolvent

Let `R_h` be the complete capped physical resolvent of RSE, with the
true phase frozen at `T`. Extend the ANALYTIC gain `J` at `T` by
SCW1 solely to define terminal test values; no physical source event
at or after the cap is asserted. Let `F` be bounded with bounded
`partial_tF`, first spatial derivatives, and all second phase
derivatives. Define

    S_T(F)=||F||+||partial_tF||+||grad_xF||
           +||D_v^2F||+T||D_xD_vF||+T^2||D_x^2F||,
                                                        (SCW11)

with harmless fixed constants absorbed in this norm. Then

    ||J R_hF-R_h JF||_infinity<=C h S_T(F).         (SCW12)

This estimate holds for every `0<sigma<2`; it requires no first
velocity moment. Here is the direct proof, which avoids an unjustified
second generator derivative.

For an actual elapsed duration `d<=T`, use on `[0,d]` the backward
FREE-FLIGHT TEST

    Phi_s(x,v)=F(t+d,x+(d-s)v,v).

Its kinetic transport derivative is zero. The full even collision
generator is bounded by

    C[||F||+||D_v^2F||+T||D_xD_vF||+T^2||D_x^2F||]

uniformly in the physical state and in the actual row. Stopped Dynkin
and nonexplosion therefore give

    |Q_(t,t+d)F_(t+d)(x,v)-F(t+d,x+dv,v)|
       <=C d S_T(F).                              (SCW13)

For starting velocities in the receiver support, the remaining free
flight changes `F` by at most
`d(||partial_tF||+Rb||grad_xF||)`. This bounds
`J(P_u-Id)F` by `C min(u,T)S_T(F)`, including the true cap.

On the other hand,

    G(JF)=kappa bar(partial_tF)
              +v kappa.grad_x bar F+(L_q kappa)bar F

is bounded everywhere by `C S_T(F)`, because the incoming multiplier
is compactly supported. Dynkin bounds `(P_u-Id)JF` by the same
quantity. Subtract and average in the exponential age. Since its
mean elapsed capped duration is at most `h`, SCW12 follows.

The localization in SCW13 retains the true stopped value of the
bounded free-flight test; after removing the stopping box, its bounded
collision integral permits dominated convergence. The possibly
unbounded terms `partial_s Phi_s` and `v.grad_x Phi_s` cancel before
integration. No absolute velocity moment has been inserted.

## 5. The exact domain issue for a copied posterior loss

For a fixed positive copy density `k_tau` and any bounded output
estimator `u(t,o) in [0,1]`, the IMMUTABLE-label loss test is

    F_i(t,z)=int k_tau(o-z)[i-u(t,o)]^2do,
          i=0,1.                                  (SCW14)

If `k_tau` has the required `L^1` phase derivatives, `F_i` has all
those phase derivatives with bounds depending only on their kernel
norms. No derivative of the physical posterior is used. If in addition
`u` has a bounded time derivative, SCW12 applies with its explicit
time norm. Such time regularity is NOT an assumption of the target.

For the weak source identity SCW3 there is a better statement. Take a
smooth time cutoff supported strictly inside `(a,b)` and mollify `u`
in time. SCW4 contains no time derivative of the mollified estimator.
Moreover, SCW9--10 allow its source-time derivative term to be
integrated by parts against the actual copied birth density. The
result extends to bounded Borel `u` by dominated convergence on the
copied ordinary strip. Thus the source identity can be interpreted
distributionally for SCW14 without imposing a time derivative on `u`.
Its bound still contains the positive-copy spatial kernel norms.

For precision, the extension keeps the time cutoff, so no undefined
pointwise time trace of an arbitrary Borel `u` is evaluated. Phase
convolution supplies uniform continuity on compact phase sets, allowing
one common full-time-measure set to be selected from countably many
phase points before integrating against a possibly singular physical
law. Alternatively SCW9 pairs directly with bounded measurable output
losses after the time integration by parts. A terminal or birth-time
atom needs its specified actual trace and its separate boundary term.

This resolves the single copied-SOURCE testing issue at a positive
copy floor. It does NOT imply that `R_hF_i` has bounded phase derivatives.
In particular, applying SCW12 again with `F=(R_h-Id)F_i` is unjustified
without a new regularity estimate for the actual resolvent.

Indeed the bounded-operator expansion

    [J,R_h](R_h-Id)F
       =[J,R_h^2]F-(R_h+Id)[J,R_h]F                (SCW15)

only gives a first-order `O(h S_T(F))` bound from SCW12 and its
gamma-age analogue. It does not give `O(h^2 S_T(F))`. MRA's rapid-time
diagnostic explains why a generic second-order claim needs extra
premises.

## 6. What immutable labels and CPB do and do not change

Keeping the immutable bit in SCW14 already makes the copied loss
phase-smooth. Replacing that bit by a bounded classical native field
can preserve integrated losses at the known decoder error, but its
derivatives are different terms. CPB pays bounded predictable tests
of `T W_j` and `L_(q_j)W_j` on the ORIGINAL preexit occupation. The
prebirth occupation `zeta_t dt` is dominated by that original
occupation before the same exit, so these paid tests remain legitimate
there, with the actual exit face retained.

CPB does not directly pay `T W_j` on the receiving birth measure
`zeta J`, nor a test weighted by an unbounded copy score. SCW3 moves
such a receiving derivative to its exact commutator and endpoints;
SCW4 retains the spatial derivative term produced in that move.
Calling the native field classical does not give a structural bound
for that term. Its fixed-field derivative norm may depend on `j`.

The precise remaining obligation for MRA is therefore to use actual
source/transport structure to control the second prior increment, or
to prove a signed estimate in which the extra commutator terms cancel.
The copied birth density's time regularity and the first-order bound
SCW12 are valid new inputs, but neither supplies this missing second
step.

## Frozen inputs

- CPB, `classical_prelimit_common_folded_transport_bridge.md`, blob
  `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
- HSA v2, `hidden_first_source_age_resolvent_and_exact_faces.md`, blob
  `f217602b466765f49bdaad921292c9c1f033e22b`.
- RSE, `complete_resolvent_scale_markov_and_posterior_energy.md`, blob
  `efc2329ebdb49d3d6bd016154da3709ecf9ffa05`.
- MRA, `changing_mean_age_copied_resolvent_and_prior_commutator.md`, blob
  `2e6bf3bf6cf8aa7730627a47fee37f1771f4f072`.

ECS previously used a special constant-row copied-birth derivative.
SCW9 gives its general bounded measurable-row version for this fixed
smooth incoming source, with the exact first-source killing term.
All identities above retain the same physical law and source.
