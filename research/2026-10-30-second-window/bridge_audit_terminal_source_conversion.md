# Independent audit: terminal two-time source conversion

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `clock_terminal_rectangle_source_conversion.md`, frozen Git blob
`074736d894f99e5f89827fe86b9ce5c4ef1e84bd`.
Status: **NO GAP FOUND in the stated weak, fixed-observation result.**
This audit does not supply the spatial-current estimate or a uniform
unsmoothed diagonal trace.

## TSCA1. The ordinary physical filtration is essential

The accepted birth sum C is a finite-channel weighted point process.
Its predictable rate a is bounded by a_max=lambda_A/2 because every
birth weight already contains W_(r-)/2<=1/2. Its compensated martingale
is square integrable on finite horizons. All statements below use the
ordinary progressive physical history, with only past marks and flags.

The exact Duhamel solution of dZ_h=-Z_h dt/h+dC/h gives, for a fixed
terminal t,

    B_s^t=E[Z_h(t)|F_s]
         =e^(-(t-s)/h)Z_h(s)+R_s^t,
    R_s^t=(1/h)E[integral_s^t e^(-(t-r)/h)a_r dr|F_s].

Consequently 0<=R_s^t<=a_max(1-e^(-(t-s)/h)). The weak terminal
parameter derivative is

    partial_t E[Z_h(t)phi(Z_s)]
       =-(1/h)E[Z_h(t)phi(Z_s)]
         +(1/h)E[a_t phi(Z_s)]

for almost every t>s. Conditional Fubini and the bounded rate justify
this derivative without differentiating a, the row, or a carrier set.
The full-clock conditional version has a random finite-atom envelope;
it cannot inherit the deterministic ordinary-filtration bound. The
source retains this distinction explicitly.

## TSCA2. Incoming source and jump cross term

Compensation of the accepted marked births gives the exact identity

    (S_tr-S_in)(phi)
      =E sum_r b_r[phi(r,Z_r)-phi(r,Z_(r-))].

The incoming measure uses the pre-jump state in its predictable form.
Replacing it by Z_t under dt is harmless since the actual jump
compensator has no deterministic-time atoms. Incoming and receiving
measures have the same total mass, but are not equal as state measures.

The incoming domination S_in<=a_max 1_E dt mu_t is correct: the old
whole weight 2-W is at least one, and a is supported over the departure
base E. Velocity Gaussian convolution preserves E. For 0<theta<1,
log_+(r)<=r^theta/theta and Holder give

    integral (G_R*S_in)log_+r
       <=(a_max/theta) [integral_E n]^theta
                         [integral_E m]^(1-theta).

Finite whole mass and the physical recent escape bound N_h(E)<=Ch
therefore imply O(h^theta). The comparison is for the actual physical
recent ratio; it is not valid merely by renaming an A-interior ratio
which includes a fresh accepted birth.

## TSCA3. The small-strip bracket estimate

Differentiating e^(-(t-s)/h)Z_h(s) in s cancels its two deterministic
Z_h terms and leaves e^(-(t-s)/h)dC_s/h. Therefore

    dR_s^t=dM_s^(R,t)-e^(-(t-s)/h)a_s ds/h,
    dM_s^(R,t)=dB_s^t-e^(-(t-s)/h)dM_s^C/h.

The endpoint is R_t^t=0. On [t-epsilon,t], Ito's formula for R^2 yields

    E Delta<M^(R,t)>
       = (2/h)E integral e^(-(t-s)/h)a_s R_(s-)^t ds
          -E[(R_(t-epsilon)^t)^2]
       <=a_max^2 epsilon^2/h^2.

The final inequality uses R_s^t<=a_max(t-s)/h and integrates t-s.
The proof neither assumes a point-process martingale representation
for B nor excludes additional information martingales. The negative
initial square is correctly discarded. All quantities are integrable
since the finite-horizon discounted weight is bounded by 1/h.

For a smooth compact state test phi, the stable upper bound implies a
pathwise deterministic bound d<M^phi>_s<=K_phi ds: its squared velocity
increments are at most C_phi min(|w|^2,1). Kunita--Watanabe then gives

    E Var_(t-epsilon,t)<M^(R,t),M^phi>
       <=a_max sqrt(K_phi) epsilon^(3/2)/h.

This is the needed extra square-root gain after division by epsilon.
The same bound also proves the expected cross measure is absolutely
continuous in ds, even if the other martingale has a singular bracket.

## TSCA4. Weak diagonal source restoration

The product formula for B_s^t phi(s,Z_s) retains its jump covariation:

    d_s E[B_s^t phi(s,Z_s)]
       =E[B_s^t A_s phi(s,Z_s)]ds
           +dE<B^t,M^phi>_s.

Here A_s includes the test time derivative, kinetic transport, and the
actual collision row. The cross measure decomposes as

    dE<B^t,M^phi>_s
       =e^(-(t-s)/h)(S_tr-S_in)(ds,phi_s)/h
          +dE<M^(R,t),M^phi>_s.

For a compact continuous terminal-time test chi away from zero, the
second term has terminal-strip average at most
C_phi ||chi||_(L1) sqrt(epsilon)/h. For the first, Fubini turns the strip
integral into an ordinary one-sided approximate identity applied to
the finite dt-absolutely-continuous source measure. Its limit is

    (1/h) integral chi(s)(S_tr-S_in)(ds,phi_s).

The incoming part in the terminal derivative has the same legitimate
diagonal trace. Indeed,

    E[a_t phi(s,Z_s)]-E[a_t phi(t,Z_t)]

converges to zero in the terminal-strip average by bounded a_t,
bounded continuous phi, and the cadlag state path. Left and right
states agree for dt times almost surely. Dominated convergence in
(dt,dP), or its Cesaro form, suffices; no time continuity of a is used.
The recent-measure and death terms pass in the same ordered weak sense.
Thus terminal-parameter differentiation contributes S_in/h-death,
whereas physical-history differentiation contributes
(S_tr-S_in)/h. Their sum restores precisely S_tr/h-death.

This is an identity at fixed smooth tests or fixed positive observation
and ratio-regularization parameters. A family of entropy tests needs
finite uniform K_phi at that fixed stage, obtainable after the stated
cutoffs and smoothing. Nothing here bounds K_phi as the spatial
observation tends to zero or authorizes interchanging those limits.

## TSCA5. Whole denominator signs and rates

For W_s=2^(-N_A(s)), independent A-channel Poisson increments imply

    E[2-W_t|F_s]=2-c(s,t)W_s,
    c(s,t)=exp(-lambda_A(t-s)/2).

Differentiation in t gives +(lambda_A/2)c rho_s^W. Differentiation in
s gives the martingale

    (c W_(s-)/2)(dN_A-lambda_A ds).

Its state-test cross term is c(S_all-S_all,in), with
S_all,in=(lambda_A/2)rho_s^W ds. The diagonal restores the positive
whole receiving source S_all. In particular the sign in the terminal
derivative and the factor one half both agree with the halving of W
at every base A event, regardless of endpoint acceptance.

This does not contradict the zero old bridge drift in DTE after
conditioning on the full clock. Ordinary physical conditioning also
changes future clock-event probabilities under the terminal weight;
the two conditional current decompositions need not agree termwise.

## TSCA6. Exact remaining obligation

The result pays the physical two-time source conversion and its weak
fixed-parameter diagonal. It does not pay the clock-conditioned
covariance-rectangle terminal edge, the centered-increment incoming
history contribution, or the signed mixed spatial current required by
DLG. In particular no uniform base-smoothing trace, no free anti-heat
Fisher budget, and no resolution of the original Holder target is
inferred from this audit.
