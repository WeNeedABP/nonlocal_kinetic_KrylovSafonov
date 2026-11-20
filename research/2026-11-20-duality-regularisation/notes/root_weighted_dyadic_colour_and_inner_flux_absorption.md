# Weighted dyadic colour dissipation closes the finite-flux inner errors

Date: 20 November 2026. Author: /root.
Identifier: **DPW34**.
Status: exact weighted dyadic identity and conditional absorption of the two finite-flux covariance terms at their actual common stable observer. This is not a complete kinetic estimate: the positive physical tail, the auxiliary transport identity, and any changing radius/profile must still appear in the same final rectangle.

Complete inputs read: SDP34 v1 **7f003fe727d098bcdeb3708811eeb7e1602f1fdc** and its v2 allocation clarification **43a0b940e5202ef055057cb3d4a0ec0ec0901d2a**; TCM34 **307fc8cd6a3eb7f8a852e707097c9946581b17b1**; SFG34 **e2ee7ca3bf540b79bc180e7ff3d541058da119d3**. The primary Hou--Zhang Theorem 1.1 at <https://arxiv.org/html/2410.18614v2> was independently reopened: only the autonomous isotropic observation and its all-order relative derivative bounds are used.

## 1. Fixed physical populations, with the correct colour risk

At one physical time let mu_0,mu_1 be positive finite measures and mu=mu_0+mu_1. Let K_h be the SAME deterministic kinetic stable observation as SDP, with independent convolution increments. Set

    a_i(h)=K_h*mu_i,       a=a_0+a_1,
    pi_h=a_1/a,
    M(h)=int a pi_h(1-pi_h),
    P(h)=int a pi_h^2=int dmu_1-M(h).              (DPW1)

Here M is quadratic colour overlap, not Hellinger affinity. M is nondecreasing in h by conditional Jensen. The source tag b=dmu_1/dmu is allowed to take any value in [0,1]; it need not be an indicator. SDP's Hessian budget reads

    int a|D_v^2 pi_h|^2<=C h^(-4/sigma)Delta M(h),
    Delta M(h):=M(h)-M(h/2)>=0.                    (DPW2)

No density of either physical measure is assumed. The prior is fixed only during the auxiliary integration; the result can subsequently be integrated over actual physical time.

## 2. Exact weighted telescoping, including the fine strip

Fix 0<e<H, delta>=0 and w(h)=(H/h)^delta. Use the notation

    B_(e,H)=int_e^H w(h)M(h)dh/h,
    I_(e,H)=int_e^H w(h)Delta M(h)dh/h.

A change of variables h=2s gives the exact identity

    I_(e,H)
      =(1-2^(-delta))B_(e,H)
        +2^(-delta)int_(H/2)^H w(h)M(h)dh/h
        -2^(-delta)int_(e/2)^e w(h)M(h)dh/h.       (DPW3)

The formula holds also when e>H/2; oriented interval cancellation gives the same algebra. Its last term is nonpositive and is explicitly retained before taking an upper bound. Since M(h)<=M(H) on the coarse strip, for delta>0

    I_(e,H)
       <=(1-2^(-delta))B_(e,H)
          +[(1-2^(-delta))/delta]M(H)
       <=log(2)[delta B_(e,H)+M(H)].               (DPW4)

At delta=0 the limiting statement is I_(e,H)<=log(2)M(H). This improves a total-mass bound and avoids replacing the age weight by its possibly diverging supremum. It does not drop a positive fine boundary, and it introduces no density or regularity premise on mu.

For an infinite lower limit with delta>0, the uncombined bulk may diverge when M(0+)>0. DPW3 is therefore first used at the genuine finite fine face e. It never asserts integrability at zero merely from monotonicity.

## 3. The SFG potential-ratio mismatch is relatively absorbable

Reserve an actual common physical stable branch lambda_0>0 FIRST, e.g. lambda_0=lambda/2. Form the finite SFG matrix flux only from the residual original row k-lambda_0. Choose the fixed soft exponent L>d+sigma/2+2 as in SDP. Put

    R(h)=varrho h^(1/sigma),     0<varrho<=varrho_*,
    m_i=Psi_R*_v a_i,            m=m_0+m_1,
    theta=m_1/m,
    B_i=K_h*F_(i,R),             B=B_0+B_1,
    Z_R=c_(sigma,L)R^(2-sigma).

The full-tail relative comparison in SDP gives m comparable to a, uniformly at this small fixed varrho. Positivity gives 0<=B_i<=C Z_R m_i I. Define the SAME receiving common stable action

    A(h)=int a(y)int |w|^(-d-sigma)
                     |pi_h(y+(0,w))-pi_h(y)|^2dw dy. (DPW5)

Its actual physical coefficient lambda_0 is kept in every allocation. The exact outgoing concavity gap for Psi_R and its original-kernel domination give

    int m|theta-pi_h|^2<=C R^sigma A(h).           (DPW6)

Using DPW2 and the relative carrier comparison,

    |int(theta-pi_h)B:D_v^2 pi_h|
       <=C varrho^(2-sigma/2)h^(-1/2)
                                      sqrt[A(h)Delta M(h)]. (DPW7)

Consequently, for every eps_A>0,

    int_e^H w |int(theta-pi_h)B:D_v^2 pi_h| dh
      <=eps_A int_e^H w A(h)dh
          +C eps_A^(-1)varrho^(4-sigma)
                             [M(H)+delta B_(e,H)]. (DPW8)

This is the same term as TCM's mass/potential mismatch. Its remainder is a multiple of the coarse overlap and the correct age bulk, not of the total physical mass. Choose eps_A as a real reserved fraction of lambda_0, then varrho small enough to absorb that multiple if the final rectangle has these positive terms. No physical stable branch is spent twice.

## 4. A generic bound also treats the finite matrix-colour covariance

Let

    R_pot=B_1-theta B.

Since R_pot=(1-theta)B_1-theta B_0 and the two B_i are positive and bounded by C Z_R m_i I,

    |R_pot|<=C Z_R m theta(1-theta),
    int |R_pot|^2/m<=C Z_R^2 M_Psi(h),
    M_Psi(h)=int m theta(1-theta).                 (DPW9)

For the common Psi_R channel, concavity gives

    M_Psi(h)-M(h)<=X_(Psi_R)(h)<=C R^sigma A(h).  (DPW10)

Here X is its full tangent at the actual a_i, and the outgoing concavity gap is nonnegative; this is a SAME-observer common-channel statement. Thus DPW2 and Cauchy--Schwarz give

    |int R_pot:D_v^2 pi_h|
      <=C varrho^(2-sigma)h^(-1)
                                     sqrt[M(h)Delta M(h)]
        +C varrho^(2-sigma/2)h^(-1/2)
                                     sqrt[A(h)Delta M(h)].  (DPW11)

For delta>0, eps_B>0 and eps_A>0, weighted Cauchy--Schwarz and Young, followed by DPW4, yield

    int_e^H w |int R_pot:D_v^2 pi_h|dh
      <=eps_B delta B_(e,H)+eps_A int_e^H w A(h)dh
        +C[ varrho^(4-2sigma)/(eps_B delta)
                     +varrho^(4-sigma)/eps_A ]
                                      [M(H)+delta B_(e,H)]. (DPW12)

The matrix-colour term and the mass/potential term can therefore BOTH be absorbed in such a rectangle by choosing an actual common-action allocation and then, for example,

    varrho^(4-2sigma)<<delta,
    varrho^(4-sigma)<<lambda_0,                   (DPW13)

with constants accounting for the specified allocations and structural row bounds. This is possible for every fixed sigma<2. The dependence deteriorates as sigma approaches 2; no uniform-in-sigma assertion is made.

The conclusion is narrower than a full estimate: it controls the two signed finite small-flux Hessian terms once the correctly signed rectangle is available. It does not say the physical density and its potential coincide, and it never differentiates a source-row coefficient or a moving covariance label.

## 5. What is still missing

The residual original kernel has a genuine positive finite tail at rate C R(h)^(-sigma)=C varrho^(-sigma)/h. As varrho decreases to absorb DPW12, this tail rate increases. Its complete observed action has not been shown favorable or negligible. UFT34's fixed-observer density-power estimate is critical at zero age and cannot be substituted for that missing argument.

Also, K_h here is a stable kinetic observation, while TCM wrote an explicit Gaussian transport current. One must derive and use the actual stable-observer transport/auxiliary identity before claiming the coarse+delta-bulk rectangle invoked conditionally above. A change in R(h) must be retained whenever a differentiated functional contains F_R or Psi_R. DPW does not use such a derivative, but it does not license deleting it elsewhere.

Finally, the fine/coarse/initial/terminal faces, native source, true exits, and j-first limit must refer to the SAME experiment. The unweighted and finite weighted inequalities above are genuine progress on inner covariance errors; they do not prove the unrestricted target or a generic adjoint phase-Lq theorem.

