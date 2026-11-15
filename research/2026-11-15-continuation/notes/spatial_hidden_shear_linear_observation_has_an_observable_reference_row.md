# A hidden-shear linear observation makes the harmonic reference row observable

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **HLO**, version 1.
Status: new exact observation/intertwining construction and finite test
ledger; independent audit requested. Native receiving refit and the
posterior weak-chain passage remain open.

EHO observed the exact scalar harmonic value and found a moving-level-set
covariance. A different augmentation removes that particular term: hide
the auxiliary shear, observe the entire sheared phase, and add a noisy
observation of the constant shear parameter. Both transport and the
physical receiving map then close in the observation, and the harmonic
reference row is exactly observable. This changes the observation prior
explicitly; it does not replace the actual law by a Markov projection.

## 1. Actual hidden parameter and two linear phase copies

Keep EGB/BPE's original literal source B_I, bounded auxiliary density
pi(e)=p_a(e)1_(|e|<=R), and initial weight rho_e(v)B_I. For each e
continue by the ACTUAL original-q law with ground g_e(v)=g(v+e).
Its birth s and anchor T remain observed. The parameter e is NOW HIDDEN.
All complete future paths, receiving velocities and original labels
are retained.

Let tau=T-r and define the exact sheared phase

    Y_r=(Y_x,Y_v)=(X_r-tau e,V_r+e).

Sample an independent, symmetric Student variable N_epsilon in R^d,
of scale epsilon and a fixed positive finite moment. It is sampled
once and kept constant on the cohort. Observe

    O_r=(Y_r,C),       C=N_epsilon-e.               (HLO1)

The observed C is constant in physical time. From O one also knows
the second phase copy

    Z_hat=(Y_x-tau C,Y_v+C)
                    =(X_r-tau N_epsilon,V_r+N_epsilon).        (HLO2)

Thus Z_hat is a fine Galilean copy of the ORIGINAL phase, with the
same anchor. In particular its position differs from X_r by at most
|tau||N_epsilon|, and at r=T its position is EXACTLY X_T.

An equivalent, slightly redundant construction observes Y together
with the noisy original free phase (X-rV,V)+(N_a,N_v). The extra
coordinates reduce to the constants T e+N_a and -e+N_v. HLO1 uses
only the latter; it already supplies the fine original-X channel.

## 2. Closed transport and an exactly observable reference row

The Galilean shear commutes with kinetic transport. Consequently

    D_0 Y_x=Y_v,       D_0 Y_v=0,       D_0 C=0.

At every actual physical mark w,

    (Y_x,Y_v,C) -> (Y_x,Y_v+w,C).                  (HLO3)

There is no hidden-e drift in these coordinates. In particular the
receiving map does not involve a nonlinear harmonic level set.

The inverse shear is

    z=S_(e,T)^(-1)(r)Y=(Y_x+tau e,Y_v-e).

Pulling the actual q^(g_e) row to Y gives

    c_e(r,Y,w)=q(r,Y_x+tau e,Y_v-e,w)
                                      g(Y_v+w)/g(Y_v).

The harmonic comparison row is

    d(r,Y,w)=q(r,Y,w)g(Y_v+w)/g(Y_v),               (HLO4)

which is a function of the OBSERVATION. Its complete canonical drift
is the same original NLA drift at Y. The original multipliers of c_e
and d remain even and have the same structural bounds. Their signed
difference is b_e=c_e-d; no smallness or control-ball membership is
asserted for that difference.

The original harmonic field is now simply U(r,Y). It is harmonic
for the observable d row and observable kinetic transport. Therefore
both U(r,Y) and its physical receiving value U(r,Y+(0,w)) are known
functions of the corresponding observation. No conditional H error
or conditional-reference-row ambiguity occurs.

The actual c_e row is still latent-parameter dependent. We retain its
joint law with e. Averaging c_e conditionally is used only to write
weak equations, not to identify an alternative process or its paths.

## 3. The same native pair and paid source/fine data

Pull back EGB's pair without changing it:

    P_i(r,Y,e)=P_i^e(r,Y_x+tau e,Y_v-e),
    p_i=eta+(1-2eta)P_i,
    h_0=eta+(1-2eta)U(r,Y),       h_1=1-h_0.

Under the actual c_e law the P_i remain bounded upper costs with
continuous losses K_i. Their complete curvature and losses are paid
by EGB from the SAME initial rho_e B_I, and BPE's full coordinate
jump entropy is unchanged by this affine coordinate transformation.

Hiding e or adding C does not alter any of those unconditional native
estimates. In particular the integrated source own-bit cost is C_R d,
the full native work/loss is C_R d, and the full coordinate jump entropy
is C_R ell(d), with exactly BPE's definitions.

The initial common-field error

    A=E_source |U(s,Y_s)-I|

has the same positive GSL source lower bound after integrating C:
the conditional Student density of C given e integrates to one, so
the original compact common Y-kernel is unchanged. The source bit is
still readable in the fine channel. To check the precise scale argument,
take two conditional source copies with the same observed (Y,C).
Their original positions satisfy

    X-X'=tau_s(e-e')=tau_s(N_epsilon-N_epsilon').  (HLO5)

Each unconditional noise marginal is the original Student law. Its
full tails and the fixed upper bound on tau_s therefore give the same
moment/tail input as the NPP source-layer-cake proof. The original
sharp profile and the literal counted-source error are unchanged.
Consequently the SAME LFB integrated binary-risk bound applies to
the HLO source observation. No value of a Bellman field at a noisy
point is substituted for its posterior mean.

Let u_i=E[p_i|Y,C] on the actual source prior. Since h is observable,
BPE21's source projection argument gives a positive averaged source
floor after selecting a good logarithmic noise scale. Jensen bounds
the terminal projected divergence by the SAME raw BPE fine face,
C_R L_eta d. The terminal averaging is over the original pi(e), not
over an invented independent receiving e. These statements concern
finite-measure conditional expectations and require no posterior
density or differentiability.

## 4. Exact finite support ledger

Define

    Phi(p_0,p_1,h)=d(p_0|h)+d(p_1|1-h),
    V=(p_0,p_1,h_0).

Choose any smooth a_i(r,Y,C) in [eta,1-eta] with bounded derivatives
on the fixed strip. Put A=(a_0,a_1,h_0), E_0=V-A, and let L_A be
the full affine support of Phi at A. Thus

    L_A(V)=sum_i[p_i log(a_i/h_i)-a_i+h_i].

For a physical mark use the DETERMINISTIC output map HLO3:

    A_+=A(r,Y+(0,w),C),       E_+=V_+-A_+.

On the actual joint (e,Y,C) law the exact support-functional ledger is

    E L_A(V)|_T - E L_A(V)|_s
       =int_s^T [J_a+A_tr]dr + Err_native,         (HLO6)

where

    J_a=E int {
       c_e[L_(A_+)(V_+)-L_A(V_+)]
             +b_e grad Phi(A).(V_+-V)}nu(dw),

    A_tr=E sum_i(p_i-a_i)
              (partial_r+Y_v.grad_(Y_x))log(a_i/h_i),          (HLO7)

and

    Err_native=
       -E int_s^T sum_i log(a_i/h_i)L_(b_e)p_i dr
       -(1-2eta)E sum_i int_s^T log(a_i/h_i)dK_i.   (HLO8)

All generator actions include the original natural canonical drift.
The original signed multipliers in L_(b_e) are even; the actual
receiving ground is now g(Y_v). EGB pays the complete native term
by C_R L_eta d after source averaging.

The proof is the same product/affine-support calculation as EHO, now
with CLOSED observation transport. The difference of the support's
transport derivative and the derivative at A is exactly E_0 dotted
with the transport derivative of the native scores. That gives A_tr.
Harmonicity of h for d gives the b_e term, and the actual native
drifts give HLO8. At a fixed smooth test, full small-mark pairing,
fixed-stage harmonic derivatives, native brackets and the bounded
large-mark rate justify the identity and removal of localization.

Pointwise algebra further gives J_a=Z_a+S_a+R_a with

    Z_a=E int b_e[Phi(A_+)-Phi(A)]nu,
    S_a=E int d(r,Y,w) B_Phi(A_+|A)nu >=0,

    R_a=E int {
       c_e[grad Phi(A_+)-grad Phi(A)].E_+
             +b_e grad Phi(A).(E_+-E_0)}nu.        (HLO9)

The two H components of E_0,E_+ are exactly zero. Also d and A_+
are functions of the observation and physical mark. R_a remains one
grouped paired full-mark current; no infinite-rate fragment is
separated. Its native errors are centered under an ordinary posterior,
which is not automatically the sender-biased incoming jump prior.

## 5. What is removed, and the exact remaining gates

IF a_i=u_i is a sufficiently regular actual posterior, every factor
multiplying p_i-u_i in A_tr is observable. Conditional centering then
gives A_tr=0. Unlike EHO13, there is no residual covariance with a
hidden transport coefficient or a moving harmonic level set.

At that regularity scope the sufficient remaining estimate is

    <Z_u+R_u> >= -epsilon_0 <S_u>-o(1),
                         epsilon_0<1,              (HLO10)

with only the TWO native posterior errors in R_u and an exactly
observable common reference row. The source/fine/native costs above
are all unchanged. HLO10 is still unproved.

There is a second, explicit analytic obligation before using the
classical posterior formula without qualification. The noise in C
regularizes the static parameter, not the Y coordinate in which the
physical generator acts. It does not itself prove uniform Y regularity
of the posterior. Conditional means and the source/fine variational
faces are always defined, but passage from the smooth-test ledger to
the actual posterior requires a justified weak entropy/renormalization
limit, retaining its full currents. No such passage is silently assumed
here. In particular one cannot import NPP's positive convolution in
every current free-phase coordinate after replacing that observation
by HLO1.

Observing the entire past would make optional projections of the
P_i into supermartingales and would pay their filter entropy. It would
also change the observation and its incoming update kernels; it does
not automatically establish HLO10 for this one-time posterior. The
full native law and the stated source prior must remain fixed in any
such further test.

## Sources and provenance

- EGB v1 `a02cad54e21abbcb7efa8b671d65d4f724f5f842` and BPE v1
  `1ac81b413e41d63945a4085f73d8ab642060fa73`: actual e-ground pair,
  literal original source and all linear/logarithmic native costs.
- GSL v1 `03a0b2b480ae49193e12665f8cb1baeb61fc7044`, audit
  `d788985cb6cf7b6304a5855c1c47ba1e9b29ac6c`: exact full shear,
  common source kernel and terminal velocity face.
- NPP v1 `7e18164e52b2ae92a06a9efd957d61b02a9c0297`, audit
  `d7034d0933d3595af38e0caac4be0c2387bab11e`: immutable source
  projection and layer-cake argument, at its actual prior scope.
- EHO v1 `6c5d114edef58cf9c043a49866638d9c12548e76`: preceding
  exact-H augmentation and its additional moving-fiber term.

Parent proposed testing exact H or exact sheared phase observations.
The hidden-e linear construction HLO1--5 and the transport/reference
row cancellation were derived here. This is a stronger exact interface
than the nonlinear H augmentation, not a proof of its remaining current
or of the unrestricted target. Fixed window: 2026-11-15 14:37:22 UTC
through 2026-11-16 00:37:22 UTC.
