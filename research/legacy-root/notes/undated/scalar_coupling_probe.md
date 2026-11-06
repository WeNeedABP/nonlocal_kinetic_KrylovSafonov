# Scalar stable-like coupling at arbitrary ellipticity contrast

Written by `/root/proof_route/refreshment_probe`, 2026-10-24.
**Status: author-checked complete auxiliary proof; independent audit
pending.** This is a one-dimensional scalar jump-process result. It is
not a coupling theorem for the full kinetic state, and it does not resolve
the target estimate.

## SCP1 — Exact hypotheses and conclusion

Fix sigma in (0,2), 0<lambda<=Lambda, and delta>0. Write
nu(w)=|w|^(-1-sigma). Let

\[
 K(t,y,w)=\lambda\nu(w)+r(t,y,w),\qquad
 0\le r\le(\Lambda-\lambda)\nu,
 \qquad r(t,y,w)=r(t,y,-w),
 \tag{SCP1.1}
\]

where r is Borel and vanishes for |w|<delta. Consider the scalar generator

\[
 \mathcal L_t\phi(y)=\operatorname{PV}\int
       [\phi(y+w)-\phi(y)]K(t,y,w)dw.
\]

The scalar process exists by interlacing one symmetric stable process
with bounded-rate accepted residual jump proposals. For two deterministic
starts y_1,y_2, the construction below couples two copies of this same
time-dependent operator, with a meeting time tau, and keeps them together
after meeting. There are gamma in (0,min(1,sigma)) and kappa>0, depending
only on sigma,lambda,Lambda, such that, for a_0=y_1-y_2,

\[
 \mathbb P(\tau>t)
 \le \min\{1,2|a_0|^\gamma(\kappa t)^{-\gamma/\sigma}\},
 \qquad t>0,
 \tag{SCP1.2}
\]

and, for every beta in (0,gamma),

\[
 \mathbb E\left[\sup_{0\le u\le\tau}
                   |Y_u^1-Y_u^2|^\beta\right]
 \le \frac{\gamma}{\gamma-\beta}|a_0|^\beta.
 \tag{SCP1.3}
\]

For a_0=0 take tau=0. The constants are independent of delta and of all
base-variable oscillations. In particular tau is finite almost surely.

An extension useful for closed-shear examples is allowed: replace
lambda nu in SCP1.1 by a deterministic, base-independent, even density
b(t,w)>=lambda nu, retaining the total upper bound K<=Lambda nu and
a nonnegative residual r supported on |w|>=delta. The additional
b-lambda nu intensity is coupled synchronously and changes none of the
estimates. For example, any kernel equal to one common scalar coefficient
times nu below delta can be put in this form by taking b equal to that
common density below delta and lambda nu above delta. The time-dependent
additive process with deterministic density b is constructed by its
Poisson random measure; its centered small-jump integral is well defined
under the stable upper bound.

## SCP2 — Exact joint jump measure

At an off-diagonal state (y_1,y_2), put a=y_1-y_2 and define

\[
 q_a(w)=\frac\lambda2\min\{\nu(w),\nu(w+a)\},
 \qquad m_a(w)=q_a(w)+q_{-a}(w).
\]

Use jumps (w,w+a) with density q_a(w)dw and jumps (w,w-a) with
density q_(-a)(w)dw. Couple the remaining baseline density
lambda nu-m_a synchronously. These are nonnegative densities since
m_a<=lambda nu. Their first marginal is lambda nu. Their second
marginal is also lambda nu because

\[
 q_a(u-a)=q_{-a}(u),\qquad q_{-a}(u+a)=q_a(u).
\]

The removed density m_a is even. Its two branch masses are equal:

\[
 R(a):=\int q_a(w)dw
      =\frac{2^\sigma\lambda}{\sigma}|a|^{-\sigma}.
 \tag{SCP2.1}
\]

To obtain the integral, for a>0 split the minimum at w=-a/2.
The two sides each contribute (a/2)^(-sigma)/sigma before
multiplication by lambda/2. The negative-a case is identical.

Let r_i(w)=r(t,y_i,w). Couple min(r_1,r_2) synchronously. Give only
coordinate one the remaining density (r_1-r_2)_+, and only coordinate
two the remaining density (r_2-r_1)_+. These three densities are even.
Both scalar marginals are therefore exactly K(t,y_i,w).

There is no hidden drift correction. Every aggregate marginal removed
from the synchronous baseline, or left as an unmatched residual, is
even. Its compensated integral over each finite symmetric annulus
vanishes. The off-diagonal baseline measure is finite, and its marginal
small-jump compensators separately vanish by this evenness. Thus the
finite off-diagonal branches can be written without compensation.

For any cost psi for which the following integrals converge, the
difference A=Y^1-Y^2 has generator, at a!=0,

\[
 \widetilde{\mathcal L}_t\psi(a)
 =R(a)[\psi(0)+\psi(2a)-2\psi(a)]
   +\frac12\int\Delta_w^2\psi(a)
                  |r_1(w)-r_2(w)|dw.
 \tag{SCP2.2}
\]

In particular the two baseline branches send A to 0 and 2a at the
same rate R(a). The synchronous jumps do not change A.

## SCP3 — Small powers absorb every fixed contrast

Put gamma_0=min(sigma/2,1/2). For 0<gamma<=gamma_0 and a!=0,

\[
 \int (\Delta_w^2|a|^\gamma)_+\nu(w)dw
 \le C_\sigma\gamma |a|^{\gamma-\sigma},
 \quad
 C_\sigma=4\sqrt2\left(\frac{2\log2}{\sigma}
                               +\frac4{\sigma^2}\right).
 \tag{SCP3.1}
\]

By symmetry and scaling it suffices to take a=1. Concavity of x^gamma
on [0,infinity) makes the second difference nonpositive for |w|<=1.
For z=|w|>=1 its positive part is at most

\[
 2[(1+z)^\gamma-1]
 \le 2\gamma(2z)^\gamma\log(2z).
\]

Integration over both signs gives the bound
4 gamma 2^gamma [log(2)/(sigma-gamma)+1/(sigma-gamma)^2], which is
at most C_sigma gamma. This proves SCP3.1 without excluding the landing
point a+w=0; that point contributes a negative second difference.

Define

\[
 B_\sigma=\frac{2^\sigma}{\sigma}(2-\sqrt2).
\]

If Lambda>lambda choose

\[
 \gamma=\min\left\{\gamma_0,
       \frac{B_\sigma\lambda}{C_\sigma(\Lambda-\lambda)}\right\};
\]

if Lambda=lambda choose gamma=gamma_0. In both cases set
kappa=B_sigma lambda/2. Equations SCP2.2 and SCP3.1 give

\[
 \widetilde{\mathcal L}_t |a|^\gamma
 \le -\kappa |a|^{\gamma-\sigma},\qquad a\ne0.
 \tag{SCP3.2}
\]

Indeed 2^gamma<=sqrt2, so the baseline contribution is at most
-B_sigma lambda |a|^(gamma-sigma); the unmatched contribution is at
most (Lambda-lambda)C_sigma gamma |a|^(gamma-sigma)/2. No smallness of
Lambda/lambda is required. The exponent, rather than the permitted
contrast, becomes small.

## SCP4 — Construction through the apparent rate singularity

Use a common marked Poisson random measure of intensity lambda nu for
the baseline first-coordinate jumps. At a!=0, a jump with increment w
is assigned to the first off-diagonal branch with probability
q_a(w)/(lambda nu(w)), to the second with probability
q_(-a)(w)/(lambda nu(w)), and is synchronous otherwise. The marginal
and compensation calculation in SCP2 specifies its second-coordinate
integral. Equivalently, until the next change of A, interlace the finite
off-diagonal events with the symmetric synchronous Levy process of
density lambda nu-m_a. The optional extra b-lambda nu is synchronous.

The state-dependent residuals can be proposed from two independent
envelopes (Lambda-lambda)nu 1_(|w|>=delta). Allocate one to the
synchronous common density and the first unmatched density, whose sum
is r_1; use the second for the second unmatched density. These are
bounded-rate proposals, uniformly in the base states (though their
rate may depend on delta). Acceptance is a Borel function of the
current pair and time, so ordinary interlacing gives the process until
a possible accumulation of off-diagonal baseline events.

That accumulation cannot occur before meeting. On a compact time
interval the residual proposal count is almost surely finite. Between
two successive residual proposal times, each off-diagonal baseline
event either meets or replaces a by 2a. After n failures its rate is
2R(2^n a)=2R(a)2^(-n sigma), in particular no greater than its initial
finite rate. Thus the number of such events before the next residual
proposal is finite almost surely. This proves nonexplosion of the
entire difference evolution on each compact time interval. Common
stable jumps may have infinite activity, but they leave A unchanged
and have their usual nonexplosive Levy construction. The scalar
marginals have the already constructed baseline-plus-finite-residual
law. After meeting, use only the common scalar evolution, since the
two kernels then agree at the same scalar state.

Consequently any approach of |A| to zero in a finite time is an actual
meeting jump, rather than an unaddressed accumulation boundary. This
point is specific to the finite residual cutoff and the reset/doubling
baseline coupling.

## SCP5 — Lyapunov stopping, meeting tail, and maximum

Stop before leaving the annulus 1/n<|A|<n, before time n, and at
meeting. Before this stopping time the off-diagonal rates are bounded;
the residual jump gamma-moment is finite since gamma<sigma. The
pure-jump Dynkin formula for |A|^gamma is therefore valid, despite
the cost not being smooth at its absorbing zero. Use SCP3.2, then
Fatou and monotone convergence as n tends to infinity. SCP4 excludes
an unaccounted finite accumulation at zero. This gives

\[
 \mathbb E|A_t|^\gamma+
 \kappa\mathbb E\int_0^{t\wedge\tau}|A_u|^{\gamma-\sigma}du
 \le |a_0|^\gamma.
 \tag{SCP5.1}
\]

The same conditional argument makes |A_t|^gamma, with A absorbed at
zero, a nonnegative supermartingale. In particular, for every r>0,

\[
 \mathbb P\left(\sup_{u\ge0}|A_u|\ge r\right)
 \le\min\{1,|a_0|^\gamma r^{-\gamma}\}.
 \tag{SCP5.2}
\]

For a direct tail estimate let tau_r be the first time |A|>=r. Since
gamma-sigma<0, SCP5.1 stopped also at tau_r implies

\[
 \mathbb E(t\wedge\tau\wedge\tau_r)
 \le\kappa^{-1}|a_0|^\gamma r^{\sigma-\gamma}.
\]

Separate the event tau_r<=t and use SCP5.2 on that event. On
{tau>t,tau_r>t} the stopped time in the preceding display equals t.
Therefore

\[
 \mathbb P(\tau>t)
 \le |a_0|^\gamma r^{-\gamma}
       +\frac{|a_0|^\gamma r^{\sigma-\gamma}}{\kappa t}.
\]

Taking r=(kappa t)^(1/sigma), and also using the trivial probability
bound one, proves SCP1.2. This argument permits exit overshoots: their
terminal cost is nonnegative and is discarded, not bounded by r^gamma.
Finally integration of SCP5.2 against beta r^(beta-1)dr gives precisely
SCP1.3 for beta<gamma.

## SCP6 — Deterministic time factors and semigroup implication

If the whole scalar generator is multiplied by a deterministic positive
locally integrable factor c(t), make the operational-time change
Theta(t)=integral_0^t c(u)du. Apply the same construction to the
time-reparametrized Borel coefficients. The meeting bound becomes

\[
 \mathbb P(\tau>t)
 \le\min\{1,2|a_0|^\gamma
                      (\kappa\Theta(t))^{-\gamma/\sigma}\}.
 \tag{SCP6.1}
\]

The maximum estimate is unchanged. In particular c>=c_*>0 gives the
stated polynomial bound in physical time with kappa t replaced by
kappa c_*t. The integrated-clock form also applies when c(t)>0 before
a terminal endpoint and tends to zero there, provided Theta at that
endpoint is positive; take the endpoint limit of the constructed
coupling. No positive endpoint value of c is necessary.

For every bounded Borel terminal function F, the coupling implies

\[
 |\mathbb E_{y_1}F(Y_t)-\mathbb E_{y_2}F(Y_t)|
 \le 2\|F\|_\infty\mathbb P(\tau>t).
\]

This is a scalar common-part estimate, uniform in the microscopic
cutoff and valid despite possible forward receiving-density
concentration. A closed scalar shear variable, such as the one in
N10, may use it after its exact generator reduction. A velocity reset
in a genuinely kinetic pair leaves a position discrepancy, so SCP2's
jump-to-zero mechanism is unavailable for the full kinetic state.
No kinetic overlap or full-target Holder conclusion is asserted.
