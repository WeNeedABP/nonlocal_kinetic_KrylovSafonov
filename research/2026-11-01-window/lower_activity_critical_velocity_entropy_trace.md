# A critical velocity trace paid by actual relative entropy

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: complete auxiliary inequality. It strengthens FRT's finite-q
trace at the critical half derivative, but does not by itself bound the
rational spatial current or the target entropy gate.

## CVT1. Critical exponential trace

Let m be a probability measure on R with the uniform beta-Frostman
bound m(B(z,r))<=C_0 r^beta for 0<r<=1, where beta>0. There are c,C>0,
depending only on beta,C_0, such that for every nonzero smooth f,

    integral exp(c |f|^2/||f||_(H^(1/2))^2) dm <=C.   (CVT1)

Here H^(1/2) is inhomogeneous. A fixed scalar projection of the actual
velocity on an interior time strip satisfies the premise by PTC, and
the full-clock versions satisfy it under CPC/CFA's stated scope.

Proof. Take an inhomogeneous smooth Littlewood--Paley decomposition
f=sum_(j>=0) f_j. A reproducing Fourier cutoff at scale 2^j has TT*
kernel bounded by C_N 2^j(1+2^j|z|)^(-N). Schur and the Frostman bound
give

    ||f_j||_(L2(m))<=C 2^(j(1-beta)/2)||f_j||_2.

The usual Fourier Cauchy--Schwarz estimate gives
||f_j||_infinity<=C 2^(j/2)||f_j||_2. Interpolating on the same measure
space, for every p>=2,

    ||f_j||_(Lp(m))<=C 2^(j/2-j beta/p)||f_j||_2.

Triangle and Cauchy--Schwarz over j yield

    ||f||_(Lp(m))
       <=C [sum_(j>=0)2^(-2j beta/p)]^(1/2)
                  [sum_(j>=0)2^j||f_j||_2^2]^(1/2)
       <=C_beta sqrt(p)||f||_(H^(1/2)).              (CVT2)

For a general beta one can first reduce it to min(beta,1/2), so only
the stated local Frostman bound and probability mass are used at j=0.
Apply CVT2 with p=2n in the exponential series. Since
(2n)^n/n!<= (2e)^n, choosing c sufficiently small sums the geometric
majorant and proves CVT1. Finite Fourier sums prove the estimate first;
H^(1/2) convergence and the Lp estimates identify the limiting trace,
followed by Fatou. All applications below can retain smooth f directly.

## CVT2. An actual entropy-weighted second moment

Let P be any probability measure absolutely continuous with respect
to m, with normalized relative entropy D(P||m). The entropy variational
inequality and CVT1 give

    integral |f|^2 dP
       <=C ||f||_(H^(1/2))^2 [1+D(P||m)].            (CVT3)

Indeed insert c|f|^2/||f||^2 in
integral g dP<=D(P||m)+log integral exp(g)dm. Truncation justifies the
formula when either side is initially infinite. This is a bound for
the SAME measures and their actual relative entropy; no frozen prior,
Gaussian posterior, or ratio cap is substituted.

For finite measures mu,nu of masses M>0,N>0, assume m=mu/M has the
Frostman bound. Then

    integral |f|^2 dnu
      <=C [N+H(nu||mu)+N log(M/N)] ||f||_(H^(1/2))^2, (CVT4)

where H(nu||mu)=integral log(dnu/dmu)dnu. The bracket equals
N[1+D(nu/N||mu/M)] and is nonnegative. If mu and nu are actual phase
populations, project both onto one velocity direction and use data
processing for normalized relative entropy; the FULL phase entropy
then pays the same velocity test. In the usual old population
1<=M<=2, its normalization changes the Frostman constant only by fixed
factors. The N=0 case is trivial.

## CVT3. Exact resolvent consequence and its limit

For the temporal resolvent A of FRT/RTA, the critical exponent q=1/2
gives

    ||A||_(L2(dt;H^(1/2)))<=C mu^(-1)||b||_2,
    ||partial_z^ell A||_(L2 H^(1/2)))
                       <=C(k/mu)^ell mu^(-1)||b||_2.

Thus actual entropy can replace a crude log-cap in estimates of
velocity tests of this form. For example, when the actual normalized
cohort velocity entropy is uniformly bounded at a time, CVT3 pays its
A-second moment by that entropy instead of by the maximum density
ratio. If the entropy varies in time, its time integral and the
matching Holder/Cauchy--Schwarz factors must be retained; a uniform
pointwise entropy bound is not silently assumed.

At q=1/2 the bare RTA frequency-decay exponent is zero. CVT therefore
does not automatically improve RTA's spatial decay or prove a strict
entropy contraction. In particular an arbitrary spatially dependent
log-ratio cannot be inserted as f without controlling its correlation
with position: the Frostman hypothesis here is on the unconditional
velocity projection, not on velocity conditioned on X. Establishing
such a use for the actual rational current remains an additional step.
