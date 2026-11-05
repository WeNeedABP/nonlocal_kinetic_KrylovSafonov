# Gaussian packets quantify the early free-flight layer

Date: 2026-10-25. Author: `/root/direct_regularization`. Status: complete auxiliary calculation, self-checked; separate review requested. This refines FFE's fixed-radius smoothing diagnostic. It neither proves nor refutes the original Holder estimate or AT_theta.

## GFL1. Exact setup

Work in one position and velocity dimension and 0<sigma<2. Write gamma_a for the centered one-dimensional Gaussian probability density of variance a, with gamma_0 interpreted as a point mass. Fix a smooth even nonnegative bump psi, nonincreasing on [0,infinity), equal to one on [-1,1], and zero outside a larger compact interval. Fix r>0 and set psi_r(z)=psi(z/r).

Take the smooth probability density

    f_epsilon(x,v)=gamma_(epsilon^2)(x) gamma_1(v),
    0<epsilon<1.

These are genuine admissible initial densities for the full constant-kernel kinetic process with forward transport T(f)=-v f_x and collision generator

    L phi(v)=lambda int [phi(v+w)-phi(v)] |w|^(-1-sigma) dw,

interpreted by even centered differences. Their velocities have fixed Gaussian tails and all moments. No bounded-start uniformity or counterexample to the target is inferred from this choice.

Use FFE's future free flight S_s f(y,v)=f(y-sv,v), fixed-radius coherence E_s, and first variation A_s. For the Gaussian pair, Y=X+sV has variance epsilon^2+s^2, and V conditional on Y=y is Gaussian with mean b_s y and variance q_s, where

    b_s=s/(epsilon^2+s^2),
    q_s=epsilon^2/(epsilon^2+s^2).

Thus, writing F_q=psi_r*gamma_q,

    E_s(f_epsilon)=G(s/epsilon),
    G(u)=(psi_r*gamma_(2/(1+u^2)))(0),
    A_s(y,v)=2 F_(q_s)(v-b_s y)-G(s/epsilon).        (GFL1)

The posterior pair variance is 2q_s; this accounts for the factor two in G.

## GFL2. Exact full stable collision formula

An actual velocity jump w sends (y,v) to (y+s w,v+w). Its centered posterior residual therefore changes by

    (v+w)-b_s(y+s w)-(v-b_s y)
       =(1-b_s s)w=q_s w.                           (GFL2.1)

Under the original f_epsilon, R=V-b_sY is itself Gaussian of variance q_s. Applying FFE2's exact first variation and integrating R gives

    C E_s(f_epsilon)
      =2 lambda int [(psi_r*gamma_(2q_s))(q_s w)
                         -(psi_r*gamma_(2q_s))(0)]
                                      |w|^(-1-sigma)dw
      =2 q_s^sigma [L(psi_r*gamma_(2q_s))](0).       (GFL2.2)

The second equality is the substitution z=q_s w. This is an exact identity for the full stable collision generator, with the same source coefficient at every base. No vertical difference at fixed future y has been substituted for the oblique difference.

All integrals are legitimate. The function L psi_r is bounded and continuous, by the centered second-difference bound at small jumps and boundedness at large jumps. Convolution commutes with this translation-invariant generator. Therefore

    [L(psi_r*gamma_(2q))](0)=(L psi_r*gamma_(2q))(0)

is continuous for q in [0,1] and bounded there. Moreover psi_r*gamma_(2q) has a strict global maximum at zero for every q>0; at q=0 it has a plateau but is not constant. Consequently L at zero is strictly negative for every q in [0,1]. Compactness gives constants 0<c<=C<infinity, depending on r,psi,sigma,lambda, such that

    c q_s^sigma <= -C E_s(f_epsilon)
                              <= C q_s^sigma.       (GFL2.3)

Strict maximality for q>0 follows, for example, by writing the even decreasing bump as a positive superposition of centered interval indicators; each interval's Gaussian convolution is strictly decreasing for positive arguments. This also avoids assuming a strict derivative of psi on its plateau.

## GFL3. The whole early layer tends to zero

Fix tau>0 and P_tau=int_0^tau E_s ds. Equations GFL2 give

    -C P_tau(f_epsilon) is comparable to
       I_sigma(epsilon)=int_0^tau
                    (epsilon^2/(epsilon^2+s^2))^sigma ds
       =epsilon int_0^(tau/epsilon)(1+u^2)^(-sigma)du.   (GFL3.1)

For fixed tau, its asymptotic orders as epsilon decreases to zero are

    epsilon,                         if sigma>1/2;
    epsilon log(1/epsilon),           if sigma=1/2;
    epsilon^(2sigma),                if 0<sigma<1/2.    (GFL3.2)

“Comparable” means upper and lower positive constants independent of epsilon sufficiently small. These follow by comparing the integrand with u^(-2sigma) for u>=1. In every target order the collision contribution tends to zero.

In contrast, FFE1's exact free-transport identity gives

    T P_tau(f_epsilon)=G(tau/epsilon)-G(0)
                     ->1-G(0)>0.                    (GFL3.3)

The last inequality follows because a nondegenerate Gaussian has positive probability outside the plateau of psi_r. Thus the early virtual-flight layer does not restore a uniform coherent-core collision source for this family. The full kinetic derivative is the sum of these two explicitly computed contributions.

## GFL4. Integrable weights do not restore that source

More generally let w be any fixed integrable weight on (0,tau), and define P_w=int_0^tau w(s)E_s ds. Then P_w is bounded in absolute value by ||w||_1 on probability densities. By GFL2 and dominated convergence,

    C P_w(f_epsilon) ->0.                            (GFL4.1)

This statement does not require w to be positive. Its only use of boundedness is the integrable majorant C|w(s)|.

For the useful nonnegative weights w(s)=s^(-a), 0<=a<1, the sharper calculation is

    -C P_w(f_epsilon) is comparable to
      epsilon^(1-a) int_0^(tau/epsilon)
                            u^(-a)(1+u^2)^(-sigma)du.

Its orders are epsilon^(1-a) when 2sigma+a>1, epsilon^(2sigma)log(1/epsilon) at equality, and epsilon^(2sigma) when 2sigma+a<1. All tend to zero.

For these same weights the physical transport derivative is

    T P_w(f_epsilon)
      =epsilon^(-a) int_0^(tau/epsilon) u^(-a)G'(u)du
      ~ c_a epsilon^(-a),
    c_a=int_0^infinity u^(-a)G'(u)du in (0,infinity).   (GFL4.2)

Indeed G is smooth and strictly increasing on u>0, G'(u)=O(u) near zero, and its approach to one at infinity is exponentially fast because psi has a fixed plateau. Those facts justify differentiation and the integrable endpoint limits. At a=0 this recovers GFL3.3.

## Scope and remaining obligation

This is a smooth actual-law initial-data countercheck for an auxiliary entropy construction, at one admissible constant stable kernel. It excludes importing APC's vertical collision source into bounded fixed-radius free-flight averages, including every fixed integrable virtual-time weighting. It does not exclude density-adaptive weights, a different functional, or a useful signed identity integrated over actual physical evolution. Such changes must retain their additional derivative terms. It also does not supply a counterexample to the backward Holder estimate.

