# A finite Shannon passive budget for a Gaussian velocity fibre

Date: 2026-10-27. Author: /root/near_local_audit.
Status: complete auxiliary candidate; independent review requested.

BSD shows that two PHASE atoms have an infinite negative Shannon
full-clock first variation at every sigma<2. This note changes the
initial prior: each of two spatial atoms now carries the SAME full
Gaussian velocity density. For 1<sigma<2 this makes the entire Shannon
passive budget finite, while preserving its favorable sign for arbitrary
state-dependent centered canonical marks. For sigma<=1 the large-current
obstruction remains. This is still a frozen-prior experiment.

Read inputs: BSD, `binary_shannon_full_clock_divergence_20261027a.md`
(`fca40420347bc4b47dd94764d3f75f8975cc4017`), its independent audit;
APB, `arbitrary_phase_binary_clock_bound_20261027a.md`
(`95b50583ea127d988977468f96264ce5605df4ee`), especially its critical
stable-ratio Laplace identity; RGI4 for the physical clock normalization;
and the scalar stable Poisson covariance construction in SCM.

## GFS1. Experiment and theorem

Work in one spatial and one velocity dimension. Fix 1<sigma<2,
a=sigma/2, d>0, and tau>0. Let the fair binary label I choose the
spatial atom X=(-1)^(1-I)d. Independently let U be Gaussian of variance
tau, so the hidden phase point is (X,U). Add an independent copied
Gaussian of covariance 2b C_h, where b lies in a compact positive
interval and C_h is the scalar stable kinetic copied covariance.
All observations are unwrapped on R^2.

At current size q, the velocity mark at hidden (I,U) is
T_(q,I,U)(B_q), B_q normal of variance q. It is independent of the
observation noise conditional on the hidden state. The maps are jointly
measurable and odd, with |T_(q,I,U)(z)|<=L|z|; no continuity in U is
assumed. Canonical odd bi-Lipschitz maps satisfy these hypotheses.
The map may also depend on the copied covariance, provided the same
conditional Gaussian-mark property and uniform L hold.

Let l(O) be the PRE-observation log odds of label one. Define

    psi_1(l)=-log(1+exp(-l)),
    psi_0(l)=-log(1+exp(l)),
    T_Sh(q,h,b)=E[psi_I(l(O_post))-psi_I(l(O))].

Use nu(dq)=2^a a/Gamma(1-a) q^(-1-a)dq, so subordination of a
variance-q Gaussian has generator with symbol -|xi|^sigma. Then

    T_Sh(q,h,b)<=0

for every channel, and the complete absolute budget obeys

    E_copy integral_0^infinity dh integral_0^infinity nu(dq)
                  integral db/b |T_Sh(q,h,b)|
       <=C L^sigma tau^(-sigma) d^(2sigma/(1+sigma)).       (GFS1.1)

Equivalently the right side is C L^sigma
[d/tau^((1+sigma)/2)]^(2sigma/(1+sigma)). Its constants depend on
sigma, the copied-clock normalization, and the compact amplitude
interval, but not on the hidden-state dependence of the marks.

For 0<sigma<=1 the same experiment with a common nonzero additive
mark has infinite negative full-q first variation at every fixed h.
If the maps have a uniform lower radial bound |T(z)|>=ell|z|,
the same divergence holds for all of them. Thus the finite conclusion
has the exact order restriction sigma>1.

## GFS2. The affine logit survives the full Gaussian initial fibre

Write the copied scalar moments as M_(j,h), j=0,1,2, and set

    Btilde_h=2b M_(2,h)
                 -(2b M_(1,h))^2/(tau+2b M_(0,h)),
    mu_h=2b M_(1,h)/(tau+2b M_(0,h)).

The conditional observation laws for the two labels are Gaussians with
the SAME covariance diag(0,tau)+2b C_h. Their sufficient statistic is
S=O_x+mu_h O_v, of variance Btilde_h. Consequently

    l=2d S/Btilde_h,
    D_h=2d^2/Btilde_h,
    b_h=2d mu_h/Btilde_h.                                (GFS2.1)

At the positive label, l has distribution D_h+sqrt(2D_h)Z; at the
negative label it is reflected. A velocity mark j changes l by b_h j.
Although the mark may depend on U, it is centered conditional on the
hidden state and the observation. Since each psi_i is concave,
conditional Jensen proves T_Sh<=0.

For fixed l and i, the nonnegative centered concavity gap

    G_i(l,z)=2psi_i(l)-psi_i(l+z)-psi_i(l-z)

is increasing in |z|. Indeed for z>=0 its derivative is
psi_i'(l-z)-psi_i'(l+z)>=0. Oddness of the Gaussian mark permits
symmetrization, and |T(B_q)|<=L|B_q| therefore gives

    -T_Sh(q,h,b)
       <=(1/2) E G_I(l, L b_h B_q).                      (GFS2.2)

This comparison is conditional on the true hidden U and observation
before averaging. It does not replace a mark correlated with U by
an independent mark in an equality. The right side is only a valid
upper bound and now depends on the Gaussian-mixture logit alone.

## GFS3. The stable Shannon curvature profile

For 1<sigma<2, let L_sigma have symbol -|xi|^sigma. Put
q_0(l)=exp(l)/(1+exp(l))^2. Twice integrating the centered second
difference gives

    -L_sigma psi_i(l)
       =c_sigma integral_R q_0(l+y)|y|^(1-sigma)dy.       (GFS3.1)

The two labels have the same expression, since their scores differ
by a linear function. To check finiteness and the exponent directly,
use

    G_i(l,z)=integral_(-|z|)^(|z|) (|z|-|y|)q_0(l+y)dy

and integrate z against |z|^(-1-sigma). The inner positive integral
is a constant times |y|^(1-sigma)/[sigma(sigma-1)]; its upper end is
finite exactly when sigma>1. The resulting y kernel is locally
integrable when sigma<2. All changes of order are Tonelli changes of
nonnegative integrands.

Since q_0 has integral one and exponentially decreasing tails,

    c_sigma(1+|l|)^(1-sigma)
       <=-L_sigma psi_i(l)
       <=C_sigma(1+|l|)^(1-sigma).                       (GFS3.2)

For example split |y+l| at |l|/2 for large |l| and use the local
integrability of the power near y=0. The bounded-l range is positive
and bounded by continuity and the same integrable majorant.

If l=D+sqrt(2D)Z, Gaussian concentration gives

    E[-L_sigma psi_1(l)]<=C_sigma(1+D)^(1-sigma).         (GFS3.3)

For D>=1 split at |l-D|=D/2: the central event has |l|>=D/2;
the complement is exponentially rare and the curvature profile is
bounded. For D<=1 its global bound suffices. Integrating (GFS2.2)
in every q therefore proves

    integral nu(dq) |T_Sh(q,h,b)|
           <=C L^sigma |b_h|^sigma(1+D_h)^(1-sigma).      (GFS3.4)

The absolute value equals the negative current because of the sign
already proved. No cancellation between q ranges was used.

## GFS4. Two finite copied-clock moments

On the unit copied interval write

    M_j=integral_0^1 u^j dS_u,       Delta=M_0 M_2-M_1^2.

The following two moments are finite when 1<sigma<2:

    E(M_1/M_2)^sigma<infinity,
    E[M_1^sigma/M_2]<infinity.                          (GFS4.1)

For the first, Cauchy--Schwarz for the positive clock measure gives
(M_1/M_2)^sigma<=(M_0/M_2)^a. The critical-ratio Laplace identity
proved in APB3, with numerator weight one and denominator weight u^2,
reads

    E(M_0/M_2)^a
      =[Gamma(a)Gamma(1-a)]^(-1)
        integral_0^infinity r^(-1-a) log[G(r)/G(0)]dr,
    G(r)=integral_0^1 (u^2+r)^a du.                      (GFS4.2)

The same identity follows directly from the joint stable Laplace
transform and the positive fractional/inverse-power formulas. Since
a>1/2, G(r)-G(0)<=Cr for 0<r<=1: its derivative is bounded by
a integral_0^1 u^(2a-2)du<infinity. For r>=1 the logarithm is
O(1+log r). Both ends of (GFS4.2) are integrable.

For the second moment, condition on the ranked clock jump sizes J_k.
Their time marks U_k are independent uniform variables on [0,1],
independent of the sizes. This follows first for each finite jump-size
cutoff from the Poisson product intensity, and then by the usual
monotone limit. Put T=sum J_k=M_0 and w_k=J_k/T. Then

    M_1^sigma/M_2
      =T^(sigma-1) (sum w_k U_k)^sigma/(sum w_k U_k^2)
      <=T^(sigma-1) (sum w_k U_k^2)^(a-1).

The function s -> s^(a-1) is convex. Jensen, followed by the uniform
marks, gives

    E[(sum w_k U_k^2)^(a-1) | (J_k)]
       <=sum w_k E U_k^(-2(1-a))
       =1/(2a-1)=1/(sigma-1).                           (GFS4.3)

Finally E T^(sigma-1)<infinity because 0<sigma-1<a. This proves the
second assertion. In particular no positive stable moment at its
critical index a has been used.

## GFS5. Integrate all horizons with the correct fibre geometry

Marginal copied scaling gives M_(j,h)=_law h^(j+2/sigma)M_j.
Let r=2b h^(2/sigma). Equations (GFS2.1) become

    b_h=2d M_1/[h(tau M_2+r Delta)],
    D_h=2d^2(tau+rM_0)/[r h^2(tau M_2+r Delta)].           (GFS5.1)

The symbol r in this section is only this scalar clock coefficient;
it is unrelated to the hierarchy separation ratios in other notes.

Since (1+D)^(1-sigma)<=1, the first copied moment in GFS4 gives

    E[|b_h|^sigma(1+D_h)^(1-sigma)]
                     <=C d^sigma tau^(-sigma) h^(-sigma).              (GFS5.2)

The alternative inequality (1+D)^(1-sigma)<=D^(1-sigma) gives,
by exact algebra,

    |b_h|^sigma D_h^(1-sigma)
       =2 d^(2-sigma) h^(sigma-2) M_1^sigma
          /[tau M_2+r Delta] * [r/(tau+rM_0)]^(sigma-1)
       <=C_b d^(2-sigma) tau^(-sigma)
                          h^(sigma-2/sigma) M_1^sigma/M_2.

The second copied moment therefore proves

    E[|b_h|^sigma(1+D_h)^(1-sigma)]
                   <=C d^(2-sigma) tau^(-sigma)
                                                h^(sigma-2/sigma).   (GFS5.3)

These two bounds hold for EVERY h>0, not merely in asymptotic regimes.
Use (GFS5.3) on 0<h<h_d and (GFS5.2) on h>h_d, where

    h_d=d^(sigma/(1+sigma)).

The first exponent is integrable at zero exactly when sigma>1,
and the second is integrable at infinity exactly when sigma>1.
Both integrals have the same scale

    tau^(-sigma) d^(2sigma/(1+sigma)).

Combining with (GFS3.4) and integrating b over its compact positive
logarithmic interval proves (GFS1.1). Tonelli is legitimate throughout
because every negative current has already been replaced by a
nonnegative concavity gap.

## GFS6. The remaining order boundary and actual-time scope

At any fixed positive h and copy, b_h>0. A common nonzero additive
Gaussian mark makes the wrong logit tail linear, so

    -T_Sh(q,h,b)>=c |b_h|sqrt(q)-C E(1+|l|)

for large q. Its full q integral is infinite for sigma<=1, as in BSD.
With the lower radial bound ell, monotonicity of the concavity gap
compares every mark from below with the common ell-linear mark and
proves the same conclusion. The full initial velocity density does
not repair that large-jump first-moment boundary.

For sigma>1, however, the Gaussian fibre substantially changes the
small-horizon geometry. Its regression coefficient removes the
additional h^(-2/sigma) factor from the velocity logit derivative.
The exact estimate above proves finite full-clock negative current,
rather than merely a favorable sign or a heuristic small-h expansion.

The two label-conditional phase laws are Gaussian only in this FROZEN
experiment. General adaptive evolution does not preserve that form,
and no assertion is made that the later posterior logit stays affine.
Thus this result removes one integrability obstacle for a full-fibre
Shannon test; it does not by itself supply an actual-time entropy chain
rule or the missing CSO occupation-overlap lower bound.
