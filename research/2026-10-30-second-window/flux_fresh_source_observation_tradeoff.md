# Fresh phase-source domination and the sharp observation-variance tradeoff

Date: 2026-10-30. Author: /root/fractional_flux.
Status: written proof; independent audit requested. This is an exact source
and observation interface, not a communication theorem.

## 1. The literal receiver source

Let mu be any finite nonnegative phase/history occupation, let V denote its
velocity, and let pi denote projection to physical time and position. Let
0<=h<=H be supported in |V|<=L. A fixed Gaussian velocity density gamma and
fixed receiving rate q give the source

    lambda(dt,dx,dv)=q pi(h mu)(dt,dx)gamma(v)dv.       (FOT1)

This is the literal compact-departure receiver structure. No phase density
of mu is assumed. The result below also permits any centered Gaussian with
fixed nondegenerate covariance; constants retain that covariance.

For an independent velocity observation with probability density p,
rho=p*_v mu and lambda_p=p*_v lambda. If

    (gamma*p)(y)<=A p(y-v)   for all |v|<=L,          (FOT2)

then direct positive integration gives

    lambda_p<=q H A rho                              (FOT3)

as FULL phase measures. The same further positive time/position smoothing
preserves this inequality. It does not identify the physical evolution of
different observed cohorts.

## 2. Finite-variance kernels with A=O(epsilon^(-1))

In any dimension choose a fixed bounded positive probability density H_tau
comparable to (1+|z|)^(-d-tau), with tau>2. It has a finite second moment,
and its translates by |v|<=L are uniformly comparable. Let g_epsilon be a
centered Gaussian of covariance epsilon^2 I and set, for 0<epsilon<=1/2,

    p_epsilon=(1-epsilon)g_epsilon+epsilon H_tau.      (FOT4)

The elementary polynomial convolution estimate gives

    gamma*H_tau<=C H_tau,
    gamma*g_epsilon<=C H_tau                         (FOT5)

uniformly in epsilon. The first estimate follows by splitting at
|z|=|y|/2 and using the Gaussian tail; the second is a uniformly bounded
family of Gaussians with uniformly bounded covariance, dominated by the
positive polynomial-tail density. Hence

    gamma*p_epsilon<=C H_tau
       <=C_L epsilon^(-1)p_epsilon(. -v), |v|<=L.     (FOT6)

This proves (FOT2) with A<=C_L/epsilon. The centered observation variance is

    S_epsilon=E|Z_epsilon|^2
      =(1-epsilon)d epsilon^2+epsilon E_H|Z|^2
      <=C epsilon.                                  (FOT7)

It follows that the same finite-variance observation simultaneously gives
the phase-source domination (FOT3) and VOC's moment-free transport bound

    integral |K-rJ|^2/n <= C epsilon M mu(total).      (FOT8)

For a normalized recent cohort M=1/delta. All constants are independent
of mu and of its possibly singular phase distribution.

## 3. A universal lower bound on this tradeoff

Let p be ANY centered probability observation law with finite, nonzero
second moment S. Let G have the birth law gamma independently of Z~p.
For a fixed departure velocity v0, suppose the measure inequality

    law(G+Z)<=A law(v0+Z)                             (FOT9)

holds. Testing the nonnegative function |y-v0|^2 gives

    S+E|G-v0|^2 <= A S,
    (A-1)S >= E|G-v0|^2.                            (FOT10)

The cross term vanishes because E Z=0. Truncating the quadratic test and
using monotone convergence justifies the argument directly for measures.
Thus for a fixed nondegenerate Gaussian birth law, no choice of finite-
variance velocity observation can have both A bounded and S tending to
zero. The mixture (FOT4) attains the optimal order A S=O(1); a single
self-similar polynomial-tail kernel can have an unnecessary extra loss.

For a general noncentered noise one may replace v0 and G by their common
translation and use the centered second moment, with the corresponding
mean difference retained explicitly. Only the centered version is used
here.

## 4. Scope in the current entropy problem

These estimates pay a previously explicit interface: the fresh Gaussian
source becomes dominated by the SAME velocity-observed phase population,
without any original phase density or global velocity moment. VOC then
pays its transport-flux covariance against an auxiliary spatial Fisher
term. Neither statement pays the physical collision commutator after the
observation or identifies a common observed evolution for old and recent
cohorts.

The product floor (FOT10) is not an impossibility theorem for the full age
entropy approach. Favorable signed source terms, exact age damping and
correlations from the ancient field remain available inputs. It only
prevents a proof from asserting that both displayed error parameters
can be sent independently to zero for a fixed Gaussian receiver.

The heavy-tail positive potential in DSP is a separate construction:
its tails have exponent sigma<2 and its variance is infinite. It must not
be identified with the finite-variance kernel p_epsilon used here.
