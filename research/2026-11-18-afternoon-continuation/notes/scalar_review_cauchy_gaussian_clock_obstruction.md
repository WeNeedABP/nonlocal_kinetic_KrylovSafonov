# Independent audit of the scalar Cauchy Gaussian clock obstruction

**SC-GCO30-A1. 18 November 2026.**
Reviewer: /root/repository_identity.

Verdict: **NO_GAP_FOUND.** The obstruction concerns GBC30's full
pointwise frozen Gaussian comparison, not the target or GBC's
decision-uniform native Bregman estimate.

Audited complete source:
[communication_gaussian_frozen_clock_cauchy_obstruction.md](communication_gaussian_frozen_clock_cauchy_obstruction.md),
GCO30 v1, blob 24bfb13a356b6e36926b9f3892e70440313743b3.

## 1. Independent Gramian calculation

At d=1 and sigma=1,

    Gamma_r=[[r^4/4,r^3/3],[r^3/3,r^2/2]],
    det Gamma_r=r^6/72,
    D_r^T Gamma_r^(-1)D_r=6/r^2.

For Sigma=a0 Gamma, the normalized physical mark line has length
sqrt(6)/(sqrt(a0) r) per unit velocity mark. Differentiating the
Gaussian at fixed physical output Y, and using Gamma'_r=rD_rD_r^T,
gives exactly

    r partial_r log G=-3+3p^2,

where p is the normalized projection onto that mark line. The
orthogonal Gaussian factor cancels from physical jump ratios.
The stable substitution h=sqrt(6)w/(sqrt(a0)r) yields

    r L_cG/G=(c sqrt(6)/sqrt(a0)) J(p).

Both the age power and the amplitude power are therefore correct.

## 2. Independent sign and normalization check

For the Levy measure |h|^(-2)dh,

    integral (cos(xi h)-1)|h|^(-2)dh=-pi |xi|,

so J(p)=-pi |D|g(p)/g(p), with g(p)=exp(-p^2/2).
Writing

    S(p)=integral_0^infinity exp(-xi^2/2)sin(p xi) dxi

and integrating by parts gives S'=1-pS, S(0)=0. Thus

    |D|g(p)=sqrt(2/pi)
       [1-sqrt(2)p exp(-p^2/2)
                         integral_0^(p/sqrt(2)) exp(t^2)dt].

At p0=2/sqrt(3), y=p0/sqrt(2) satisfies y^2=2/3. The subtracted
term is bounded by 2(1-exp(-2/3))<1 using v^2<=v on [0,1].
The last strict inequality follows from log(2)>2/3, for example
by strict Jensen on the integral of 1/x over [1,2].

Hence J(p0)<0 while the dilation score is exactly one. Every
positive retained generator amplitude makes the required exponent
strictly greater than one.

## 3. Uniform gap

Let A=-J(p0)>0 and B=max(J(2),0). The tests p0 and 2 imply

    gamma0>=max(1+A v,9-B v),  v=(1-epsilon)c sqrt(6)/sqrt(a0)>0.

Replacing J(2) by B is a valid weakening even if J(2) is negative.
The two affine functions intersect at v=8/(A+B), giving the
amplitude-independent lower bound

    gamma0>=1+8A/(A+B)>1.

If B=0, the same minimum is nine. Finiteness of J at both fixed
points follows from ordinary even pairing at zero and the integrable
Cauchy tail. No numerical estimate is required.

## 4. Scope

The conclusion already holds for one constant allowed row at the
scalar Cauchy tuple. Therefore amplitude tuning within GBC's stated
compatible Gaussian family cannot establish its gamma<1 premise
uniformly over the structural class. The additional nonnegative
contrast penalty only worsens that premise.

This does not obstruct an integrated native current that retains
extra field-dependent reserve, a different observation profile, or a
proved weighted outer-power comparison. It does not negate the
audited p=1 GBC error measure or claim a Holder counterexample.
