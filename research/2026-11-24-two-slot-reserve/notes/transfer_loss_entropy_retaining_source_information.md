# Loss entropy with the actual source information retained

Date: 24 November 2026 UTC. Author: /root/current_transfer.
Identifier: **LSE38**, version 1.
Status: exact entropy addendum and scoped parameter inequality;
independent audit requested. No physical-current or annealing closure
is claimed.

## 1. Same optimum, measures and zero conventions

Use GEM38, 89dda5e0947580561628fca950defa862ca0d020;
PKD38, 9f06ff6f2bf7212fd538c4f03fc50f2335a59066; and
GCB38, 26251e18163364817e3f8b8973278a0a7368cd71.
All quantities below belong to the SAME one-hot Moreau optimum on the
finite tagged prior nu=nu0+nu1 of mass M>0. No physical population is
changed. Put p in (0,1/4], k>=1, m=2/p, t0=k/(k+1), s_i=t0 b_i,

    P=K_Gamma nu, R_i=K_Gamma(b_i^m nu_i)/P, g_i=R_i^p,
    chi_i(z,y)=b_i(z)^m R_i(y)^(p-1),
    a_i(z)=int K_Gamma(y-z)chi_i(z,y)dy,
    I=sum_i int a_i dnu_i=sum_i int P g_i,
    E=sum_i int P g_i(-log g_i).

Write dB_i=nu_i(dz)K_Gamma(y-z)dy for the original tagged Gaussian
joint measure. Its total mass, summed over tags, is M. The tilted
joint measure has density chi_i relative to dB_i. Empty tags are
omitted, and x log x is zero at x=0. The nonnegative actual joint loss
ell_i is GEM G12, with Z=sum_i int ell_i dB_i and 0<=Z<=M.
At Z=0 all statements below use their continuous zero convention.

## 2. A global tilted entropy distinct from the two conditional entropies

Define phi(x)=x log x-x+1 and

    G=sum_i int phi(chi_i)dB_i>=0,
    G_source=sum_i int phi(a_i)dnu_i>=0.

PKD's identities give the EXACT relations

    G=T_source-E-I+M
      =D_noise+G_source.                                  (L1)

Indeed the integral of chi log chi is
m int a log b+(1-p)E/p=T_source-E. Subtract its mass I and add
the original mass M. Alternatively condition first on the source:
the entropy chain rule splits the generalized joint entropy into
conditional noise entropy plus generalized source-marginal entropy.
All terms are finite by PKD; no infinity-minus-infinity is used.

The exact source tilt a=b+k b(1-b) implies I-M>=-Z/k.
Therefore

    0<=G<=T_source-E+Z/k<=T_source+Z/k.                      (L2)

This preserves T_source rather than replacing it by the larger E/p.
It also keeps the entire original tagged base measure in the entropy.

## 3. A sharp elementary loss estimate

For every a>=1, T>=0 and 0<=x<=a+T,

    x log x<=x log(2a)+T log^+ T.                           (L3)

If x<=2a, this is immediate. Otherwise T>=x-a>a>=1. Since y log y
is increasing there, it is enough to show

    x log[x/(2a)]<=(x-a)log(x-a).

Set u=x/a>2 and discard the nonnegative (u-1)log a. The remaining
inequality is

    u log(u/2)<=(u-1)log(u-1).

The difference is zero at u=2 and has derivative
log[2(1-1/u)]>=0 for u>=2. This proves (L3), with coefficient ONE
in front of T log^+T.

GEM gives ell_i<=a+T_i with a=k+2 and

    T_i=p t0 chi_i, lambda=p t0<=1/4<1/e.

For every r>=0,

    (lambda r)log^+(lambda r)<=lambda phi(r).                 (L4)

It is trivial when lambda r<=1. Otherwise
phi(r)-r log(lambda r)=1-r(1+log lambda)>=0.
Applying (L3)--(L4) and integrating gives

    sum_i int ell_i log ell_i dB_i
         <=Z log[2(k+2)]+p t0 G.                            (L5)

For Z>0 compare ell_i dB_i with the equal-mass reference (Z/M)dB_i.
Its nonnegative relative entropy is

    D_loss=sum_i int ell_i log[ell_i/(Z/M)]dB_i.

Thus the sharpened loss entropy estimate is

    0<=D_loss<=Z log[2(k+2)M/Z]+p t0 G
                  <=Z log[2(k+2)M/Z]+p t0(T_source+Z/k).      (L6)

The additive term is proportional to the ACTUAL gap, not to M alone.
At zero gap, ell=0 almost everywhere and both sides are zero.
This improves GEM G16 by keeping the source information and by using
coefficient one in the elementary inequality. GEM's original bound
remains valid and is not overwritten.

## 4. A freely chosen Gaussian moment parameter

Let xi=Gamma^(-1/2)(y-z) and W2=sum_i int ell_i|xi|^2dB_i.
For any fixed 0<theta<1/2, the Gaussian entropy inequality gives

    W2-nZ
      <=D_loss/theta
        +nZ{log[1/(1-2theta)]/(2theta)-1}.                    (L7)

To verify it, normalize ell dB to mass one. Its relative entropy
against dB/M is D_loss/Z, and the latter reference has standard
Gaussian noise. The variational entropy bound with theta|xi|^2 uses
E exp(theta|xi|^2)=(1-2theta)^(-n/2). Subtract nZ after rearranging.
No source location moment is needed.

Combining (L6)--(L7) retains the exact coefficient
(p t0/theta)G instead of first replacing G by output entropy. The
centered moment W2-nZ is nonnegative in GCB's matrix-identity scope.
The inequality itself is valid for every finite tagged prior for which
the displayed actual joint loss is defined; GEM ensures finiteness.

## 5. Conditional parameter use with all p-induced covariance retained

This last calculation is restricted to the compact-support positive-band
differentiability scope of PKD/GCB. Fix the tagged prior, k and a positive
matrix Sigma. Let Gamma=p^r Sigma with a fixed 0<r<1. The COMPLETE
explicit p derivative, including this covariance change, is

    partial_p Z=-t0 T_source+[r/(2p)](W2-nZ).                 (L8)

Choose theta=(1+r)/4 in (L7), and put

    d_r=2r/(1+r), c_r=(1-r)/(1+r),
    L=log[2(k+2)M/Z]>=1.

Equations (L2),(L6)--(L8) yield

    partial_p Z
      <=-c_r t0 T_source+C_(n,r)(Z/p)L.                     (L9)

For an explicit verification, the coefficient of G is d_r t0;
replace G by T_source+Z/k. The remaining terms are

    (Z/p){d_r L+(rn/2)[log(2/(1-r))/((1+r)/2)-1]}
       +d_r t0 Z/k.

They are bounded by C_(n,r)(Z/p)L because p<=1/4, k>=1 and L>=1.
The constant is finite for each fixed r<1. Thus if p'(t)<0, its
combined power and p-induced covariance contribution is at least

    |p'|{c_r t0 T_source-C_(n,r)(Z/p)L}.                     (L10)

This leaves a genuine fraction of the source information available,
with a gap-relative logarithmic debit and no independent mass clock.
It is only a parameter inequality. If Sigma also changes, its own
literal covariance contraction is ADDITIONAL. The actual physical
current, native material or stopped-death terms are also additional.
No new actual law for a varying-parameter objective is declared here.

For r=1 the displayed choice theta approaches the forbidden endpoint
1/2 and the favorable coefficient vanishes. The extra Gaussian term
then cannot be omitted. The natural/native observer clock, its fine
endpoint and any workable parameter schedule must still be checked
separately. The authoritative regularity target remains unresolved.
