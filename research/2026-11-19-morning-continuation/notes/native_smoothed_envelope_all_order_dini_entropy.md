# All-order actual square-Dini entropy for the compatibly smoothed envelope law

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **SDE32**, version 1.
Status: auxiliary consequence of the precise SCM32 source/law input
specified below. No common original-contact component or unrestricted
target conclusion is asserted.

## 1. Exact input and division of obligations

Use SCM32, `alternative_semiconcave_uniform_mollification_source.md`,
frozen blob `b4c68977385d1d6a635f03053c869feba41cf9d7`, read in full.
Its compatible averaging and full-tail Jensen bound are its results,
not rederived as new claims here. Its Section 5 expressly requires a
legitimate actual stopped-law source passage, including source-contact
buffers, subcritical full receivers and true-exit uniform integrability.
The application below RETAINS that premise. The present note proves
the curvature and square-Dini consequences once that actual law has
been constructed; it does not replace its construction by a formal
generator or an assumed density.

The entropy theorem is EAD,
`research/2026-10-28-window/entropy_approximation_square_dini.md`,
blob `c768eb6483a15983af4500de266b21f73296f129`, with independent audit
`98eacc08d2872bed4f008be97ed77cd23c348f98`. Both complete files were
read. EAD assumes an actual conservative kinetic semimartingale with
full even elliptic row, zero symmetric-truncation drift, no continuous
velocity martingale part and a spare positive initial moment. It
proves phase-TIME LlogL from an actual-law critical square-Dini budget.
It does not require an endpoint phase density as an input.

The source/exit treatment follows the same unchanged-law flux argument
as GDC32, blob `5e8c18538b2565a7d02e6f1447126a5ebef8e320`. The new
geometric input is the genuinely smooth compatible envelope from SCM,
so the small-mark exponent is 2-kappa rather than 1-kappa. This allows
every fixed `0<sigma<2` in the critical Dini calculation.

## 2. Fixed metric mollifier and a square-root estimate for its average

Retain SCM's notation

    Q_t(dx,dv)=|dx-(t-T_*)dv|^2/(2delta)+b|dv|^2,
    A_Q(t)=b+(t-T_*)^2/(2delta),
    tau_a(t,x,v)=(t,x+a_x+(t-T_*)a_v,v+a_v),
    |a|_Q^2=|a_x|^2/(2delta)+b|a_v|^2.

Fix one nonnegative smooth probability mollifier on the Euclidean unit
ball in R^(2d), and obtain rho_eta by its linear pullback and dilation
to `|a|_Q<=eta`. Assume 0<eta<=1 and, harmlessly for the native metric,
`A_Q^*:=sup_t A_Q(t)>=1`. Set

    V(t,z)=int U(tau_a(t,z))rho_eta(a)da.               (SDE1)

The average V is nonnegative and inherits the GLOBAL metric bound

    |sqrt(V(t,z'))-sqrt(V(t,z))|<=sqrt(Q_t(z'-z)).      (SDE2)

Indeed sqrt(V) is the L2(rho_eta) norm of the vector
`a -> sqrt(U(tau_a z))`. The reverse triangle inequality for that norm,
followed by U's pointwise square-root Lipschitz bound, proves (SDE2).
No unique original contact or phase density is used.

At the unshifted center one also has

    sqrt(U(t,z))<=sqrt(V(t,z))+eta,                    (SDE3)

because every translated square root is at least
`(sqrt(U(t,z))-eta)_+`.

## 3. A genuine velocity Hessian bound with no original-field derivatives

For a unit physical velocity direction e, differentiation of V at
fixed x is integration by parts in the compatible translation direction

    e_t=(-(t-T_*)e,e).

Its squared metric length is A_Q(t). For the fixed reference mollifier,

    ||D_(e_t)^2 rho_eta||_1<=C_rho A_Q(t) eta^(-2),
    int D_(e_t)^2 rho_eta=0.

Subtract U(t,z) in this last zero-mass integral. Since on the support
of rho_eta the square-root bound gives

    |U(tau_a z)-U(t,z)|<=2eta sqrt(U(t,z))+eta^2,

(SDE3) proves the pointwise estimate

    |e^T D_v^2V(t,z)e|
             <=C_rho A_Q(t)[1+sqrt(V(t,z))/eta].       (SDE4)

The convolution is in all phase variables, so these velocity
derivatives exist smoothly at every fixed time. No Hessian of an
original classical h_i enters the constant. Time regularity and the
commuting material derivative are those kept by SCM.

For a received velocity v+s w, (SDE2) gives
`sqrt(V(t,x,v+s w))<=sqrt(V(t,x,v))+sqrt(A_Q^*)|w|`
when |s|<=1. Integrating the second derivative along the two velocity
segments yields, for |w|<=1,

    |delta_w^2 V(t,z)|
       <=C_rho A_Q^*[1+(sqrt(V(t,z))+sqrt(A_Q^*))/eta]|w|^2
       <=M_(Q,eta)(1+sqrt(V(t,z)))|w|^2,              (SDE5)

where one may take

    M_(Q,eta)=C_rho A_Q^*(1+sqrt(A_Q^*))/eta >=1.       (SDE6)

Thus all dependence on the compatible metric and smoothing scale is
explicit. In particular
`log M_(Q,eta)<=C_rho+(3/2)log A_Q^*+log(1/eta)`.

## 4. The full selector's critical square-Dini budget

Choose any

    sigma<kappa<2,     0<epsilon<=1,

and use precisely SCM14's full row

    q=m-r_* delta_w^2V/
                 sqrt((delta_w^2V)^2+epsilon^2 min(|w|^kappa,1)^2),
    m>r_*>0.                                         (SDE7)

For the native interval, m=(Lambda+lambda)/2 and r_*=Lambda/2.
The row is common, increment even, and remains between m-r_* and
m+r_*. The exact regularizer source is

    C_epsilon=(r_* epsilon |S^(d-1)|/2)
                                [1/(kappa-sigma)+1/sigma]. (SDE8)

Write `b_reg=2-kappa>0`. On |w|<=1, (SDE5) gives

    |q-m|^2<=r_*^2 min(1,
           [M_(Q,eta)(1+sqrt V)/epsilon]^2 |w|^(2b_reg)).

The elementary capped radial integral is

    int_0^1 min(1,A^2 r^(2b_reg))dr/r
       =A^2/(2b_reg),                 0<=A<=1,
       =[log A+1/2]/b_reg,            A>=1.

Consequently, retaining the full outer marks as well,

    int |q(t,z,w)-m|^2 min(1,|w|^sigma)nu(dw)
       <=C{1/sigma+(1/b_reg)
                  [1+log(M_(Q,eta)/epsilon)+(1/2)log(1+V(t,z))]}.
                                                               (SDE9)

The harmless additive constant absorbs
`log(1+sqrt V)<=(1/2)log(2(1+V))`. Formula (SDE9) is valid for EVERY
fixed sigma<2. For instance kappa=(sigma+2)/2 simultaneously satisfies
the source and Dini integrability conditions, while keeping both
denominators equal to (2-sigma)/2. Their deterioration as sigma tends
to two is not discarded.

## 5. The OWN-law source pays the height term without a height cutoff

SCM15 supplies, on its buffered valid region,

    TV+L_q V+overline(Res)
       <=A+C_epsilon+C_eta(V+eta^2)^theta_S,
    C_eta=C_(d,sigma) r_* (A_Q^*)^(sigma/2) eta^beta_S,
    beta_S=min(sigma,1-sigma/2),
    theta_S=(2-sigma-beta_S)/2 in (0,1).               (SDE10)

The residue overline(Res) is averaged original-contact work, exactly
as in SCM. It is not replaced by unaveraged work at the center.
For the assumed legitimate actual q-law stopped at its honest source-
domain exit tau, SCM's conditional class-D passage gives

    E V(t wedge tau,Z_(t wedge tau))+eta^2 <=B_T,

    B_T=[(y0+eta^2+(A+C_epsilon)T)^(1-theta_S)
                     +(1-theta_S)C_eta T]^(1/(1-theta_S)),
    y0=E V(0,Z_0),                 0<=t<=T.            (SDE11)

The corresponding averaged residue budget is
`y0+(A+C_epsilon)T+C_eta T B_T^theta_S`; no part is spent twice
in the entropy calculation below.

Continue the actual law by the midpoint row m from its LITERAL exit
phase. The predictable multiplier is q before tau and m afterward.
It remains a full even elliptic row and retains exact physical
transport. Source growth and true-exit uniform integrability are the
SCM/UGL hypotheses, not consequences of a fictitious bounded receiver.

Nonnegativity, Jensen and (SDE11) give

    E int_0^(T wedge tau) log(1+V(t,Z_t))dt
                                      <=T log(1+B_T). (SDE12)

Combining (SDE9) and (SDE12), the actual full predictable residual
has the finite critical budget

    E_R=E int_0^T int |q_actual(t,w)-m|^2
                         min(1,|w|^sigma)nu(dw)dt
       <=C T{1/sigma+(1/(2-kappa))
             [1+log(M_(Q,eta)/epsilon)+log(1+B_T)]}.   (SDE13)

No height modification of q has been made. This is a budget on the
same actual smoothed-envelope law that carries (SDE10)-(SDE11).

The exit flag can remain in its history. To match EAD's phase-row
notation, disintegrate the actual marked flux at each time given the
current phase. Its effective even multiplier k_eff is still elliptic,
has exactly the actual marginal weak forward equation, and satisfies
the conditional Jensen bound

    int rho_t(dz)|k_eff(t,z,w)-m|^2
                              <=E|q_actual(t,w)-m|^2.

EAD's proof uses precisely that forward flux and squared residual
moment; it does not require a new Markov realization of k_eff. This
is the same current-law argument checked in GDC32.

## 6. The EAD conclusion and native parameter order

Use the constant one-dimensional Hilbert summand m and residual
k_eff-m in EAD. Under its spare initial-moment hypothesis, (SDE13)
therefore gives

    actual phase-TIME occupation is absolutely continuous,
    int_0^T int rho(t,z)log_+rho(t,z)dz dt<=C_T(1+E_R). (SDE14)

The actual stopped occupation and its physical-time-retaining spatial
projection inherit EAD's stated local uniform-integrability result.
This is not an assertion of a phase density at every specified
terminal time. A positive initial stable moment is available uniformly
for the native compact entrances; the structural upper row propagates
the spare moment with the original full tails.

At a genuine zero-birth anchor U(0,z_i)=0, (SDE1) and U's metric bound
give V(0,z_i)<=eta^2. In the classical native approximation the bound
is `(sqrt(2delta_j/alpha)+eta)^2`, tending to eta^2 when j tends to
infinity first at fixed alpha. The smoothing entrance cost is therefore
explicit. It is not silently called zero at fixed eta.

For a native application, fix the metric, eta, epsilon and kappa;
construct the actual full law and complete its source/exit passage at
the fixed classical stage; then take the prescribed j limit at fixed
alpha and the subsequent alpha limit. At these fixed parameters,
(SDE11)-(SDE14) are uniform in the native indices whenever the original
SCM source data are uniform. Sharpening the metric or letting eta,
epsilon, kappa vary requires keeping every displayed constant.

Honest conditional restarts from a past event with V<=H0 use y0<=H0
in (SDE11) and the same entropy calculation. Future-selected rare
cohorts do not inherit that statement without their normalization or
an additional relative comparison. Under kinetic time normalization,
the physical-time integral in (SDE13) acquires the same inverse time
factor as GDC; an unnormalized small budget is not a free small
normalized one.

## 7. What remains separate

The actual law pays averaged original contacts, while EAD describes
the center occupation. Moving from this center law to a common
original-contact spatial component still requires the actual
translation/contact/receiver argument. The same applies to immutable
color or raw-profile fidelity: neither is a consequence of an entropy
bound alone.

The smooth curvature also gives an unweighted full square-action
estimate when `2(2-kappa)>sigma`, simultaneously with kappa>sigma only
for sigma<4/3. That is a stricter, different condition; it is NOT needed
for (SDE14). No all-order path-space Girsanov equivalence or uniform
phase kernel lower bound is inferred from the all-order critical Dini
estimate.

The next native test is to preserve the source-averaged contact image
and its retained-color geometry under the same compatible smoothing,
then compare its quantitative communication mass with the complete
source/height budget. The exact target remains unresolved here.
