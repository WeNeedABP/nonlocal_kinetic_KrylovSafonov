# Positive-age source calibration reduces to an explicit finite difference

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **PAC**, version 1.
Status: positive genuine-age calibration interface and native fine bound;
independent audit requested. The larger-mark finite difference remains.

For RLC's source, the later posterior in FPT need not be identified with
the original posterior. At a positive Gaussian floor, its calibration
differs from the instantaneous source calibration by a quantitative
Gaussian-translation error. Choosing a genuinely positive source age
small relative to that floor makes this error vanish, uniformly after
the critical horizon integration. The instantaneous excess is RLC6's
explicit physical finite difference. The later source risk has its own
constant native fine budget, with its total source rate displayed.

## 1. The exact marked source and unchanged actual continuation

Fix T, 0<tau<=1, epsilon>0 and the original IRA/RLS experiment. Take
one of the finite nonnegative even ADDITIVE channels b(w)dw from RLS8
or RLC11, supported in B_4, and write ell_b=int b(w)dw>0. Its parameters
may depend deterministically on T,tau and the native stage. Put
a=A tau and z=log(tau_*/tau). The mass, moment and calibration calculations
below extend to any finite even b with this fixed support; the uniform
genuine one-channel realization is asserted only for the stated families.

The desired marked source from RLC17 is the finite natural-law initial
measure

    mu_(b,T,tau)(dx,dW,di)
      =int M_t(dx,dv,di) H_b(v,W)k(W)dW/z,
    H_b(v,W)=int b(w)g(v+w)K_a(W-v-w)dw.                   (PAC1)

No posterior, output weight or Gaussian variable occurs in this
physical source measure. RLC18--21 realize it, up to a structural
constant, as a marked receiving half of a genuine whole original-even
channel. Its reflected companion is retained in that whole channel.
Both the original soft terminal k and RLS's Student k=eta are allowed.

Continue mu by the SAME full natural Q law for a deterministic age
0<h<=tau. The source is frozen at its original (T,tau) parameters.
Define nu_h by observing

    F_h=X_(t+h)+(tau-h)V_(t+h)+epsilon Z

and multiplying by the same output weight h_out(F_h), where either
IRA's bounded h_out or h_out=1 is permitted. The immutable I is retained.
Write p_(i,h), v_h, R_h for its output densities, its OWN posterior and
its Bayes risk. At h=0 this is exactly RLC's receiving experiment nu_b:

    Loss_(nu_0)(u)=S_b^IRA,
    C_0:=Loss_(nu_0)(u)-R_0
          <=(1+eta)D_b+C_eta m_2(b)R.                    (PAC2)

Here u=u(T,tau) is the ORIGINAL posterior and remains frozen. The
finite-difference estimate PAC2 is RLC6. Its proof extends verbatim
from B_1 to the fixed B_4, with structural constants depending on four.
No later posterior is substituted for u.

## 2. Source moments retain the source-rate factor

Fix 0<theta<min(1,sigma). IRA's complete convolution estimate, applied
to both k and <W>^theta k, yields the POINTWISE parent bound

    int (1+|W|^theta)H_b(v,W)k(W)dW/z
                                     <=C ell_b g(v).    (PAC3)

Indeed the inner K_a convolution is O(z), uniformly in its center;
bounded translations of g on B_4 then give
int b(w)g(v+w)dw<=C ell_b g(v). Thus the source has uniformly finite
theta-moment, proportional to ell_b, without an unweighted high
moment of the original parent velocity.

For the natural law, Phi(v)=<v>^theta is a Lyapunov function:

    L_q^g Phi(v)<=C Phi(v),
    E_Q,v sup_(0<=r<=h)<V_r>^theta<=C Phi(v),  h<=1.     (PAC4)

Here the full canonical drift is included. One direct verification of
the first inequality uses
L_q^g Phi=g^(-1)[L_q(g Phi)-Phi L_q g]. The Student function g Phi
has decay power d+sigma-theta between d and d+sigma, so its paired
small action and full large receiving convolution are at most C g Phi.
The bounded native ground potential pays the other term. For the
maximal estimate split physical marks at one: the small compensated
martingale has bounded quadratic variation, its natural drift is
bounded, and the large theta-moment rate is at most C Phi(V). The
subadditivity of the theta-power and the first inequality give PAC4.

Combining PAC3--4 gives the mass and displacement bounds from the
ORIGINAL CURRENT parent (t,x,v), before integrating its law:

    total output mass /ell_b <=C g(v),
    output integral |F_h-x|^theta /ell_b
                       <=C g(v)(tau^theta+epsilon^theta). (PAC5)

For the second bound use |X_(t+h)-x|^theta<=h^theta sup|V_r|^theta,
(tau-h)^theta|V_(t+h)|^theta<=tau^theta sup|V_r|^theta, and the
independent Gaussian moment. Every actual large jump and every
reference velocity is included. No endpoint g is assumed conserved:
the source in PAC1 already contains its correct receiving weight and
the subsequent Q law is conservative.

## 3. Uniform native fine budget for the normalized descendant source

PAC5 has the same current-parent mass domination and displacement
inputs as the original sharp-decoder classifier. In particular the
current decoder is theta_j(t,X), not a new descendant field. Its
bad-parent contribution is bounded by the unchanged g-weighted
ordinary fidelity. The same separated-level classifier, horizon
change of variables and layer cake therefore give

    int_(z0)^M int_T R_h(T,tau_*exp(-z))/ell_b(T,tau)
                                      dT dz<=C_fine+o_j(1). (PAC6)

This is uniform over deterministic choices 0<h(T,tau)<=tau, the stated
channel families (indeed the mass and moment proof uses only their
fixed support bound), their rates ell_b>0, and
the prescribed positive floors. Zero channels are omitted. The
original native restriction M<=c_f/alpha remains. This proof uses
no source-age lower bound and no inverse h factor.

Thus a later source risk has been supplied with a proved fine bound.
It is not the original R, and PAC6 is not a pointwise comparison of
their posteriors. In particular multiplying by an arbitrary source
clock or adding this population to the original one requires its
own explicit calculation.

## 4. Exact ballistic increment and Gaussian total-variation control

Let the source start at (x,W,i), and use the same independent Gaussian
Z at ages zero and h. The focal output difference is exactly

    F_h-F_0=int_0^h (tau-r)dV_(t+r).                    (PAC7)

The deterministic transport part cancels. For the full natural law,
after integration against PAC1,

    E_mu |F_h-F_0|^theta
                         <=C ell_b tau^theta h^(theta/sigma). (PAC8)

Here is a full-mark estimate. Split actual marks at rho=h^(1/sigma).
The canonical drift of the small part is
int_(|w|<=rho)w q(w)[g(V+w)/g(V)-1]nu(dw), of size at most
C rho^(2-sigma). There is no duplicated annular compensator.
The small martingale in PAC7 has expected quadratic variation at
most C tau^2 h rho^(2-sigma). Its theta-moment is therefore at most
C tau^theta h^(theta/sigma); the drift is smaller. For all remaining
marks the full natural rate satisfies

    int_(|w|>rho)|w|^theta q(w)g(V+w)/g(V)nu(dw)
                           <=C[rho^(theta-sigma)+<V>^theta]. (PAC9)

To check the nonuniform large-sender region, split at
|w|=(1+|V|)/2. The inner translations have bounded ground ratio.
In the outer region the Student tail and its integrability bound
the receiving integral by C<V>^theta. Subadditivity of the theta-power
pays the complete large-jump sum. PAC3--4 then prove PAC8, since
h<=h^(theta/sigma) for h<=1. No physical tail was discarded.

For Gaussian translation in L1,
||phi_epsilon(.-a)-phi_epsilon(.-b)||_1
<=C min(1,|a-b|/epsilon)<=C epsilon^(-theta)|a-b|^theta.
Couple the two physical outputs as in PAC7, retain each color, and
then multiply their output densities by 0<h_out<=1. This proves

    sum_i ||p_(i,h)-p_(i,0)||_1
                <=C ell_b (tau/epsilon)^theta h^(theta/sigma). (PAC10)

There is no derivative of q, u, or either colored density in PAC10.
The positive Gaussian floor is essential to this particular estimate.

## 5. Calibration is L1-stable and the genuine trace is nearly identity

For every fixed u in [0,1], Loss_p(u) is 1-Lipschitz in the sum of
the two colored L1 norms. The Brier perspective p_0p_1/(p_0+p_1)
has both partial derivatives in [0,1], so Risk(p) has the same
Lipschitz property, including zero-mass points. Therefore

    |C_h-C_0|<=2 sum_i ||p_(i,h)-p_(i,0)||_1,
    C_h:=int p_h|u-v_h|^2.                              (PAC11)

This bounds the actual refitting excess, not just the loss of one
smooth test. Arbitrarily rough native rows are permitted.

FPT's positive-age trace has the sharper short-age form

    Phi_0<=exp(C h/tau) P^Q_(t,t+h)Phi_h.               (PAC12)

To verify it, keep the proof's actual posterior relative-score scale
ell_tau=tau^(1+1/sigma), but split the physical law at
rho_tau=tau^(1/sigma), rather than h^(1/sigma). The paired-small
relative generator and the complete complementary event rate are
both at most C/tau throughout 0<=r<=h. The positive no-event sublaw
therefore gives exp(-C h/tau), with all other event cohorts retained
in the full expectation. No smallness of a coefficient derivative
is used. The proof covers both fixed choices of terminal k above.

Integrate PAC12 against the exact marked source, use the Brier
identity at age h, and combine PAC2, PAC10--11. The result is

    S_b^IRA <= exp(C h/tau) [ R_h+(1+eta)D_b+C_eta m_2(b)R
                    +C ell_b (tau/epsilon)^theta h^(theta/sigma) ].
                                                               (PAC13)

Every posterior in this formula has its stated measure. In particular
the original u has not been identified with v_h or with a future IRA
posterior. The only remaining source calibration is the displayed
instantaneous finite difference and ground-moment cost.

## 6. A genuine-age choice with a uniform critical-prefix error

For 0<xi<1 and 0<epsilon<=1 choose the positive age

    h(T,tau)=xi epsilon^sigma tau.                       (PAC14)

Then exp(C h/tau)<=exp(C xi), and the last error in PAC13 is at most

    C ell_b xi^(theta/sigma) tau^(theta+theta/sigma).      (PAC15)

For the critical reaction coefficient 1/(tau z) and any current
weight bounded by C z, its integrated contribution on EVERY positive
prefix is at most

    C (sup ell_b) xi^(theta/sigma)
       int_0^H tau^(theta+theta/sigma-1)d tau
                              <=C (sup ell_b)xi^(theta/sigma). (PAC16)

This bound is uniform in the fine floor and positive epsilon. One
may take xi to zero in the allowed native sequence; each actual
source age remains positive at every stage. The same choice gives
a factor tending to one in front of R_h, whose fine integral is
controlled by PAC6. No inverse-age fidelity factor is introduced by
this argument. The displayed D_b term is still present, with its
actual coefficient; PAC16 does not pay it for larger marks.

## 7. Scope of the advance

For the localized channels of RLC11, RKR absorbs the D_b term and
the source-rate term is already covered by RLC15's integrable risk
clock. For RLS's larger reference increments, PAC13 now replaces the
previous unspecified positive-age calibration by an explicit D_b,
a ground second moment, a later source risk with the proved rate-
normalized fine bound, and a vanishing critical-prefix error.

Neither the larger-mark finite difference nor the later source risk
has the signed estimate required to cancel the remaining far reaction.
PAC6 alone is a finite fine budget, not a native-vanishing term or a
permission to reuse it after arbitrary feedback. The exact target
remains unresolved.

Exact dependencies:

- RLC v1, `634994fec31dbbab1e0193d193c43531cae83982`:
  marked genuine source, instantaneous calibration and local payment.
- FPT v1, `6b6e4af31789ff42e0559ae75ef24980871bb171`:
  posterior relative scores and positive actual no-event trace.
- IRA v1, `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`:
  complete reference moments and original native classifier.
- TGS v1, `68af9ef1ce1eaaeb3cc2671706463ecf7b1463e5`:
  full natural continuation and whole-channel fidelity convention.
- RKR v1, `bab46f6afa2c623590d1bcb012530cd2bbad71a4`:
  retained squares used only in the localized case.
