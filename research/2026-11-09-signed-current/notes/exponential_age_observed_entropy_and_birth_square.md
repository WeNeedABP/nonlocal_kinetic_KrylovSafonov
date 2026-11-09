# The exponential age ledger has one favorable birth square

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: EAE.
Status: **written exact entropy/current interface; independent audit requested**.

Exponential survival removes the changed-prior outflow face: the arrival
prior is exactly the occupation prior divided by `h`, after every common
observation. The true birth prior remains different. Its exact quadratic
perspective term is a signed information increment MINUS a nonnegative
birth-refit square. This note preserves that square, all physical and
copy faces, and the distinction between uncopied and copied information.

## 1. Actual source measures and notation

Use HSA v2's unchanged common physical law, actual first selected birth
measure `B(dt,dz,di)`, and exponential occupation `M(dt,dz,di)=dt M_t`.
Births are supported in `[a,b]`, and `T>b` is the fixed common terminal
time. Before the terminal face,

    (partial_t+transport)M_i
       =L_q^* M_i+B_i-M_i/h.                         (EAE1)

The full zero-extended distributional equation also contains
`-delta_T M_i(T)`. The actual true terminal phase is retained. Put

    N_t=M_t/h,       A(dt,dz,di)=dt N_t(dz,di).

The complete arrival record is `A+delta_T M(T)`; its total tag masses
are exactly those of `B`. In particular the interior outflow has the
same posterior as `M_t`, before and after any common observation.

For a finite tagged observed measure `P=(P_0,P_1)`, put

    p=P_0+P_1,    u=P_1/p,
    E(P)=int u^2 dp,
    R(P)=P_1(total)-E(P).

Use the usual zero-mass convention. All functionals are homogeneous
in the finite mass. They are not implicitly normalized separately on
small time fibers.

Let `C_(t,tau)` be one common independent observation channel. Set

    P=N_t C_(t,tau),       Q=B_t C_(t,tau),
    u=P_1/P,              beta=Q_1/Q,
    J(Q|P)=int Q(do)|beta(o)-u(o)|^2.                (EAE2)

For the exact kinetic calculation below, use TFV's convolution
`C_tau=k_tau=g_tau*(D_-tau)_#r_H`, with fixed `H`. It solves
`(partial_tau-v.grad_x)k_tau=A_0 L_nu k_tau` exactly.
The reference amplitude `A_0` is smaller than the retained structural
lower row. The generic algebra in Sections 2 and 5 requires no
differentiation of an arbitrary channel.

## 2. The complete source perspective identity

The two component derivatives of the quadratic perspective are

    Phi_i(u)=2i u-u^2,       i=0,1.

For any two finite tagged measures `P,Q` on the same output space,

    sum_i int Phi_i(u) dQ_i
       =E(Q)-J(Q|P),
    sum_i int Phi_i(u) dP_i=E(P).                   (EAE3)

Thus the source/damping contribution in the `N=M/h` information
equation is exactly

    (1/h)[E(Q)-E(P)-J(Q|P)].                        (EAE4)

There is no additional outgoing refit: the outflow is `N/h`, so its
posterior is precisely `u`. This fact would fail for the uniform-age
taper, whose arrival measure is not a scalar multiple of its occupation
measure.

The associated contribution in BACKWARD physical time to the risk is

    (1/h)[R(P)-R(Q)-J(Q|P)].                        (EAE5)

The nonnegative square therefore has a favorable negative sign in
that risk ledger. Removing it before a prior-alignment estimate would
discard a real available budget.

## 3. Exact kinetic current and all faces

At a positive copy floor, the colored observed equation for `P=N*k_tau`
is

    (partial_t-partial_tau+v.grad_x)P_i
       =(observed actual colored collision action)
            -A_0 L_nu P_i+(Q_i-P_i)/h.              (EAE6)

The changing oblique coarse factor has already been differentiated
in TFV's kernel equation. No extra Student-scale or shear term is
deleted. The actual row stays attached to the latent occupation state.

Let `T_N` denote its full residual passive current,

    T_N(t,tau)=int P(do) int nu(dw)
       [2 Cov_N(I,q(t,Z,w)|O=o) Delta_w u(o)
        -(E_N[q(t,Z,w)|O=o]-A_0)(Delta_w u(o))^2].   (EAE7)

The first term is increment-even paired; it is not asserted to be
absolutely integrable before pairing when `sigma>=1`. The full
receiving tails and the positive-floor score bounds are retained.

The exact directed information equation is

    (partial_t-partial_tau)E(P)
       =T_N+(1/h)[E(Q)-E(P)-J(Q|P)].                (EAE8)

Integrating over `[t_0,t_1] x [tau_0,tau_1]` gives the COMPLETE left
side

    int_(tau_0)^(tau_1)[E(P(t_1,tau))-E(P(t_0,tau))]dtau
      +int_(t_0)^(t_1)[E(P(t,tau_0))-E(P(t,tau_1))]dt.
                                                        (EAE9)

The right side is the double integral of EAE8. At the birth start,
`M_a=0`; at `T` the true face is the observation of `M_T/h`.
Equivalently the zero-extended equation has the terminal measure
`-delta_T M_T/h`. Its posterior is the same as that of the terminal
occupation face, so it has no independent refit. The birth integrand
is zero outside its real support `[a,b]`. No birth support edge,
terminal face, or copy edge has been discarded.

As in TFV, the determinant-one kinetic shear removes global transport
before the phase perspective is integrated. This does not require a
nonexistent first absolute velocity moment. A spatial cutoff would
have its own genuine flux terms and is not inserted here.

On an interior physical/copy diagonal `t=L-tau`, put `r_L(tau)=R(P)`
and `r_(B,L)(tau)=R(Q)`. Tag-mass balance in EAE1 and EAE8 give

    d_tau r_L
       =T_(N,L) dtau
          +(1/h)[r_L-r_(B,L)-J_L]dtau.             (EAE10)

If a genuine fixed independent source `f_G G` is split inside the
actual physical row, then

    T_N=T_(N,res)-f_G D_G(P),
    D_G(P)=int P(do) int G(dw)|u(o+(0,w))-u(o)|^2.  (EAE11)

Both the actual physical source square in EAE11 and the distinct
immigration square `J/h` in EAE10 remain favorable. Neither source
is declared to be an artificial receiving row.

## 4. The new birth square aligns its own canonical field, with a paid remainder

Let `u_M(t,z)=dM_1(t)/dM_t` be the ordinary occupation posterior, and
let `u_M^tr` be the canonical trace of EBT. For the actual birth measure,
EBT proves

    int B(dt,dz)|beta_B(t,z)-u_M^tr(t,z)|^2
       <=Delta_BA<=4rho(T).                         (EAE12)

At each `(t,tau)`, define the SAME-field mean on the observed BIRTH
prior

    v_Q(o)=E_B[u_M^tr(t,Z)|O=o].                     (EAE13)

This is not the ordinary fitted `u` on `N*C`. Conditional contraction
gives

    int Q|beta-v_Q|^2
       <=int B_t|beta_B-u_M^tr|^2.

Consequently, for every `epsilon>0`,

    int Q|v_Q-u|^2
       <=(1+epsilon)J(Q|P)
           +(1+1/epsilon)
                       int B_t|beta_B-u_M^tr|^2.    (EAE14)

After integration in physical time, the second term is paid by EBT11's
birth trace budget, stated here as EAE12. With the source factor `1/h`, its total cost is
`O(D/h)` on a native family. A bounded coefficient weight multiplies
both constants. Absorption requires its numerical multiple of
`(1+epsilon)J/h` to fit inside the actually reserved negative fraction
in EAE10. No arbitrary colored receiving channel can be substituted
for `Q=B*C`.

The distinction is useful: the UNCOPIED birth trace is now a proved
own-population object, and the COPIED prior mismatch is aligned using
the explicit favorable birth square. It is not asserted that copying
alone directly bounds `J` by EAE12.

## 5. What the native common spatial decoder pays uniformly through an observation

For the compact incoming/receiving source and exponential age,
HSA17--19 give one deterministic binary spatial decoder `chi_R(t,x)`
with

    int |I-chi_R|dA <=C sqrt(D),
    int |I-chi_R|dB <=C(D+h sqrt(D)),
    h=D^theta,      0<theta<1/2,
    R^sigma=h/sqrt(D).                              (EAE15)

The terminal record contributes at most `exp(-(T-b)/h)` to bounded
errors. The following label-replacement fact is uniform over EVERY
common observation channel and requires no copied-score regularity.

If `I,J` are binary latent variables under a finite measure and `C`
is any common channel, then

    |Risk(I|C)-Risk(J|C)|<=int |I-J|.                (EAE16)

Indeed, for any candidate output estimator `a` in `[0,1]`,
`|(I-a)^2-(J-a)^2|<=1_(I!=J)`. Taking the infimum first for one
label and then for the other proves both inequalities. Apply this
with `J=chi_R(t,X)` separately under `A` and `B`.

Therefore the copied source-risk difference can be replaced, in
integrated physical time, by the copied risk difference of the SAME
latent spatial bit `chi_R`, with error `O(sqrt(D))`, uniformly down
to every positive copy floor. Its cost after division by `h` is
`O(sqrt(D)/h)=o(1)`. With an additional bounded weight `w`, multiply
this bound by `||w||_infinity`; a denominator floor `eta` costs the
explicit factor `1/eta`.

This is NOT a claim that `chi_R(t,X+copy)` predicts the tag. The
replacement label is `chi_R(t,X)` at the actual LATENT position.
The two observed conditional means of that bit are still fitted on
different priors.

### 5.1. Retaining the birth square gives a bounded tag-blind source test

There is a particularly direct form of the complete source action:

    R(P)-R(Q)-J(Q|P)
       =sum_i int (i-u(o))^2[dP_i(o)-dQ_i(o)].      (EAE17)

Keep `u` fixed as the observed posterior of the actual tag under `P`.
Replacing `i` by the same latent bit `chi_R(t,x)` in the right side
costs at most the sum of its birth and arrival decoder errors. The
replacement becomes the pairing of the UNTAGGED signed prior
`N_t-B_t` with

    Psi_(t,tau)(z)
       =int C_(t,tau)(z,do)
                     [chi_R(t,x)-u(t,tau,o)]^2,
    0<=Psi<=1.                                     (EAE18)

Thus the whole source action, INCLUDING its negative birth square,
has a common bounded tag-blind representation up to the uniform
`O(sqrt(D)/h)` integrated error. No refitting of `u` to another prior
was made in this step.

HSA's weak equation may be paired with EAE18 only after its
transport/collision trace or approximation is justified. Boundedness
alone does not make the Borel `chi_R` a smooth kinetic test. In
particular, smoothing it separately can introduce uncontrolled spatial
derivatives. This is the exact remaining analytic use of EAE18, not
an omitted zero-cost step.

## 6. The remaining copy-information difference is explicit

For any common channel `C`, define the independent-copy loss

    L_C(lambda)=R(lambda C)-R(lambda)>=0.

The signed source-risk difference in EAE10 decomposes exactly as

    R(N_t C)-R(B_t C)
       =[R(N_t)-R(B_t)]
          +[L_C(N_t)-L_C(B_t)].                     (EAE19)

The full-phase uncopied bracket has time-integrated absolute value
`O(D)` by OPS/EBT. After projection to position, the corresponding
uncopied bracket has integrated absolute value `O(sqrt(D))` by HSA.
Any channel retaining the exact physical position has risk no larger
than that spatial risk. These are genuine paid source terms.

For a kinetic observation with nonzero independent spatial noise, the
second bracket in EAE19 is not controlled by those facts. Each copy
loss is nonnegative, but their difference has no inferred sign. EAE16
allows the immutable bit to be replaced by the common LATENT spatial
bit at a small cost; it does not bound the remaining difference of
copy losses for that bit on the two priors.

EBT also supplies the one-sided fine face

    limsup_(tau->0) int_J R(N_(L-tau)*k_tau)dL
       <=C[D+H^sigma D/h],                          (EAE20)

for fixed `H` and each fixed native law/age parameter, with the stated
strict physical-time interval. This is `o(h)` on the chosen age
diagonal. It supplies no polynomial copy-floor rate.

The precise next task is therefore to use the actual resolvent and
native transport to control EAE18 or the second bracket in EAE19,
while retaining the favorable source squares and every face. Merely
substituting the uncopied information increment for the copied one
would not prove such a bound. No unrestricted target theorem is
claimed here.

## Frozen dependencies

- HSA v2, `hidden_first_source_age_resolvent_and_exact_faces.md`, blob
  `f217602b466765f49bdaad921292c9c1f033e22b`.
- EBT, `exponential_source_posterior_receiving_trace.md`, blob
  `1dd8b14c7c326386d61b02519ead8a9cdb0bb2b7`.
- TFV, `transported_fixed_velocity_observation_and_native_fine_face.md`,
  blob `68c81526cb857e6d7cbc8a123e24260e9ea595f0`.
- SAD v3, `selected_actual_age_binary_spatial_decoder.md`, blob
  `e4a51c7f736f7bc47cd2fd042d2a0b1da3b7f3a9`.
- SFC, `research/legacy-root/notes/2026-10-27a/standard_unrevealed_future_copy_balance_20261027a.md`,
  blob `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`, for the paired
  positive-floor perspective calculation and directed sign convention.
