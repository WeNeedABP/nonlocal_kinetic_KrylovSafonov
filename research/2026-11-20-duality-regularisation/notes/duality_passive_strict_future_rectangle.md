# Passive labels in the strict-future clock rectangle

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **PSC34**.
Status: exact finite passive-label experiment and signed rectangle.
The residual matrix history is still present. No kinetic communication
or target theorem is claimed.

Complete sources read: SFC34,
`mollification_strict_future_clock_marginal_rectangle.md`, exact blob
**b622efc540fd05f7e3aac9dc29f23d4f1f0104e3**; the signed Hellinger matrix calculation V18,
`duality_hellinger_centered_score_no_log.md`, blob
**b4f1effbab70812ee7018ccef8cd7cf6eda44092**; CWT34,
`duality_poisson_association_and_terminal_history_absorption.md`, blob
**ed6ca61fda8939b64b74d7e06ecfa777aa549f6b**; and PCA34 version 2,
`duality_passive_cohort_gaussian_action_and_spatial_gate.md`, blob
**3710d0e6cea1ad431bf78085cb535ef008c943ba**.

The concrete new reason to revisit passive labels is SFC's rigorously
averaged physical law with only a strictly future clock observed. The
exact outgoing concavity gaps survive in this experiment. Moreover,
the incoming heat cancellation is stronger than CTA absorption when
the features are immutable labels.

## 1. One original physical law and a harmless label floor

Let I in {0,1} be the immutable entrance label, with fixed positive
weights. It never enters the physical row selection. Let mu_t be the
actual physical-past law, including I as a LATENT variable and averaged
over all past original Q labels. Write z_j for its physical state.
For a temporary `0<kappa_label<1/2` use the fixed features

    ell_i(I)=kappa_label+(1-2kappa_label)1_(I=i),
    ell_0+ell_1=1.                                  (PSC1)

These features are constants on each original path, on every genuine
residual mark bridge, and through its initial germ. They are not
current physical height functions and no signed height generator is
inserted. The corresponding two phase measures are

    nu_i^kappa(t)=(1-2kappa_label)nu_i(t)+kappa_label mu_t^phase.

At any common positive observer their density ratio is bounded between
`kappa_label/(1-kappa_label)` and its reciprocal. Thus finite tests are
bounded, without changing the physical law or feedback.

Use exactly SFC's independent copy of the STRICTLY FUTURE residual
clock and the same original two-branch decomposition

    P_(j,Q)=c G_Q+(1-c)R_(j,Q),
    G_Q=N(0,c_- Q I),       rates c nu_a, (1-c)nu_a.

The observation is the single Gaussian output with the future clock
as a common tag. In forecast coordinates with r>0,

    n_i(t,r,C;y)=int ell_i(I) K_C(y-M_r z_j)mu_t(dj),
    Ebar(t,r)=E_future int sqrt(n_0 n_1)dy,
    M_r(x,v)=(x+rv,v),       D_r w=(rw,w).            (PSC2)

The future covariance is SFC F1; its actual Gaussian covariance is 2C.
At deterministic (t,r), the actual past law and strictly future clock
are independent. No past clock, actual future endpoint, bracket,
initial label or observation noise is revealed separately.

## 2. Physical tangent, copy deletion and exact cancellation

For a physical branch P=G or R, let n_i^(+,P,Q) be the true pushed
population at the base observer C, with the SAME immutable ell_i:

    n_i^(+,P,Q)(y)=int mu_t(dj)ell_i(I)
                       int P_(j,Q)(dw)K_C(y-M_r z_j-D_r w).

Let T_i^0 be the pre optimal Hellinger tests and define

    X_P=sum_i int T_i^0(n_i^(+,P,Q)-n_i),
    D_P=sum_i int T_i^0 n_i^(+,P,Q)-E_P^+>=0.

The independent copy deletion is the frozen-pre heat gain

    Heat_pre(Q,C)=H(K_(C+bQ DD^T)nu_0^kappa,
                         K_(C+bQ DD^T)nu_1^kappa)-E(C).

SFC's finite-slab derivation now has NO continuous height term:

    (partial_t-partial_r)Ebar
      =E_C[c int X_G nu_a
               +(1-c)int(X_R-Heat_pre)nu_a].        (PSC3)

For the common Gaussian physical mark the post population is exactly
the common convolution of the pre population. Therefore

    X_G=Heat_(c_-Q,D)(n_0,n_1)+D_G.                  (PSC4)

This is an ordinary full heat gain, with no inverse-power tempering
factor and no physical height tangent.

For the residual mark attach its genuine actual bridge W_s, 0<=s<=1,
with original Q, `d<W>_s=Q A_s ds`, and the genuine endpoint law R.
Use the mirror observation

    n_i^op(s,y)=int ell_i(I)
       K_(C+bQ(1-s)DD^T)(y-M_r z_j-D W_s)dP(j,W).

The start and end are EXACTLY

    E_op(0)=E(C+bQ DD^T),      E_op(1)=E_R^+(C).

Consequently

    X_R-Heat_pre=E_op(1)-E_op(0)+D_R.               (PSC5)

There is no further entrance debit. In SFC F13's height notation,
the immutable feature case has m=u and hence
`R_entr=Heat_pre`; those two terms cancel exactly. In particular
NONE of the positive Gaussian heat action PSC4 is spent on a separate
incoming frozen-feature history.

PSC5 retains the genuine matrix diffusion and mirror antiheat inside
the bridge. Calling the incoming heat canceled does not remove that
operational mirror term.

## 3. Exact local matrix action without a height current

Put `e=sqrt(n_0^op n_1^op)`, let D also denote the embedded output
gradient `D_r^T grad_y`, and write

    d=D log(n_1^op/n_0^op),
    A_i=E[A_s ell_i K]/n_i^op,
    Abar=(A_0+A_1)/2,        B=A_1-A_0.

All latent histories and actual matrices are retained. Itô for the
bounded immutable labels gives simply

    partial_s n_i^op=(Q/2)D_jD_l(A_i,jl n_i^op)
                                      -bQ Delta_D n_i^op.

There is no Kunita--Watanabe height current, no convex-height birth,
and no physical pA loss. The integrated Hellinger identity is

    dE_op/ds=(Q/8)int e[Abar:(d tensor d)-B:Dd]
                                      -(bQ/4)int e|d|^2. (PSC6)

Assume `lambda_* I<=A_s<=Lambda_* I` and put
`Delta_*=Lambda_*-lambda_*`. With actual observer covariance
`Sigma_s=2(C+bQ(1-s)DD^T)`, set

    Kappa_s=D_r^T Sigma_s^(-1)D_r,
    kappa_s=tr Kappa_s,
    I_s=(1/4)int e|d|^2,
    G_s=int e|D log e|^2.

V18's centered Gaussian-score covariance identity yields

    dE_op/ds >= (lambda_*/2-b)Q I_s
                  -(Delta_*/4)Q[kappa_s E_op-G_s]. (PSC7)

In particular, when b<=lambda_*/4,

    dE_op/ds >=(lambda_*/4)Q I_s
                                      -(Delta_*/4)Q kappa_s E_op. (PSC8)

The unestimated signed B:Dd in PSC6 and the nonnegative common-score
reserve in PSC7 remain available. Intrinsic coefficient potentials
may be inserted with their actual source identities and endpoint
normalization, but they are not asserted here merely from PSC8.

## 4. The passive rectangle keeps the complete Gaussian reserve

Let psi(t)=exp(-gamma t), `w_delta(r)=(R/r)^delta`, 0<=delta<1,
and work on `0<=t<=T`, `epsilon<=r<=R`. Write

    C_R=int_0^T psi(t)Ebar(t,R)dt,
    F_epsilon=int_0^T psi(t)w_delta(epsilon)Ebar(t,epsilon)dt,
    A_initial=int_epsilon^R w_delta(r)Ebar(0,r)dr,
    B_age=int_0^T int_epsilon^R psi(t)w_delta(r)Ebar(t,r)dr dt/r.

Let I_res be the actual original residual Palm integral of `Q I_s`,
H_res the corresponding integral of `Q kappa_s E_op`, and let
G_action and D_G,total denote the physical-time/age/Q integrals of
the two terms in PSC4, with nu_a and without c. Define D_R,total
similarly, without the factor 1-c. Then PSC3--8 and the exact graph
integration give

    [1-gamma R/(1-delta)]C_R+A_initial+delta B_age
       +(1-c)(lambda_*/4)I_res
       +c G_action+c D_G,total+(1-c)D_R,total
      <=F_epsilon+[R/(2(1-delta))]exp(-gamma T)
                         +(1-c)(Delta_*/4)H_res+Exit. (PSC9)

The age comparison is used AFTER the temporary forecast-coordinate
floor has been removed at the fixed positive age window. It then uses
monotonicity of the genuine future Gaussian observer in current
coordinates, so `int w_delta Ebar dr<=R Ebar(t,R)/(1-delta)`.
The terminal bound follows from mass(n_0)+mass(n_1)=1, hence E<=1/2.
True source exits, if populations are removed, are charged with their
actual secants. At fixed label floor their integrated removal is at
most a finite floor-dependent constant times
`R P(exit)/(1-delta)`; the full crossing mark precedes removal.

There is no physical source coefficient p tau A and no separate old
or frozen-pre history on the right of PSC9. The entire physical
Gaussian reserve is still available. The actual residual matrix
history remains and cannot be dropped.

## 5. Safe limiting order and native physical faces

First work on finite mark bands and a positive observer covariance
floor. If the physical law retains marks outside the chosen band,
their exact terms stay in the identity until the full passage. Here
the small-Q physical tangent is particularly simple: labels are fixed,
and the even endpoint row acts only on the smooth Gaussian output
test. Its second moment is at most C Q. No C2 bound for the native
height field is needed for this particular signed small-mark passage.

At each fixed positive lag, the stable future Gramian inverse moments
and the exact logarithmic fraction integral control H_res, as in CWT.
Thus the temporary covariance floor can be removed using the genuine
future observer, not a persistent artificial fine-scale covariance.
Positive reserves pass by their original nonnegative limits.

The label floor is only a test regularization. Sending it to zero
changes the populations by total variation at most C kappa_label and
their affinities by at most C sqrt(kappa_label). At positive observer
covariance both nonzero cohorts have positive densities everywhere.
Use local convergence of the tests and Fatou for the positive reserves;
the adverse history is dominated by the same structural positive-lag
bound. The physical law is fixed throughout. At native source exits
take j first at each fixed floor and lag before removing that floor.

Native coarse positivity follows from the two positive passive cohort
masses, the original upper-row phase tightness, and the same two-mark
future Gaussian observation event. Native fine smallness must use the
actual original height/classifier barrier. PCA6c alone concerns raw
physical affinity and is not an upper bound after phase smoothing.
The existing exponential-scale native pair classifier supplies such
a fine face, and a more flexible height-core fine scale may be used
only with its complete tail/noise proof.

CWT's terminal-region mechanism also survives: for passive labels the
comparison Gaussian bridge has a monotone pure-heat profile and its
entire endpoint increase is the ordinary Gaussian heat action in
PSC4. The region `Q(1-s)<=vartheta c0` can be paid by a small portion
of delta B_age and a small portion of G_action. No allocation of
that action to an incoming heat debit is needed first.

PCA9's small Gaussian action is a DIFFERENT, raw original-state
passive action. It cannot be substituted for G_action after the phase
observer: adding spatial noise can create a velocity heat gain that
was zero before that observation. The exact remaining task in PSC9
is a same-observer signed residual matrix/history comparison, or a
direct kinetic no-segregation argument retaining the physical carrier.
