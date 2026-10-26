# Paying the entire martingale-color current without spending diffusion

Date: 2026-10-26. Author: `/root`. Status: auxiliary proof, self-reconstructed; independent reconstruction requested.
The exact target remains the marked statement in `launch_message.txt` and is unresolved. This note strengthens the SIC/FCE current estimate in a way useful for the new unconditional entropy balance: the full negative diffusion term can be retained.

Complete interfaces inspected: SCB's original-kernel clock representation, TCG3's copied Schur complement, SIC's current formula as retained in FCE4.3, and HCF's Gaussian score estimates. Write sigma=2alpha, 0<alpha<1, and nu(dq)=c_alpha q^(-1-alpha)dq. All colors below are bounded by one in absolute value. The fixed amplitude a ranges in [a_0,a_1] with a_0>0, so its factors and finite da/a average enter constants.

## SLC1. A square-root leverage integrability identity

Let A_h be the positive copied-clock vertical Schur complement. Only the single-h law

    A_h =_law h^(1/alpha) A_1,
    E A_1^(-1/2)<infinity

is needed here; no assertion about its h-indexed joint scaling is made. Set

    M_H(rho)=E integral_0^H (rho+A_h)^(-1/2) dh.

Then

    integral_0^infinity nu(dq) integral_0^q M_H(rho)^2 d rho
       =(c_alpha/alpha) integral_0^infinity
                                      M_H(rho)^2 rho^(-alpha)d rho
       <=C_alpha H.                                  (SLC1.1)

The equality is Tonelli followed by integral_rho^infinity nu(dq)=(c_alpha/alpha)rho^(-alpha).
Scaling h=Ht and rho=H^(1/alpha)y shows

    M_H(H^(1/alpha)y)=H^(1-1/(2alpha)) M_1(y),

so the right integral in SLC1.1 is exactly H times its H=1 version. For rho>=1, M_1(rho)<=rho^(-1/2). For 0<rho<1, split h at rho^alpha and use respectively rho^(-1/2) and h^(-1/(2alpha)) E A_1^(-1/2). This gives

    M_1(rho)<=C rho^(alpha-1/2),        alpha<1/2,
    M_1(rho)<=C[1+log(1/rho)],         alpha=1/2,
    M_1(rho)<=C,                      alpha>1/2.

After squaring and multiplying by rho^(-alpha), the first exponent is alpha-1>-1; the middle logarithm is integrable against rho^(-1/2); the last exponent is -alpha>-1. At infinity the bound is rho^(-1-alpha). These checks prove SLC1.1 throughout 0<alpha<1. The apparent threshold sigma=1 creates only the harmless middle logarithm, not a missing parameter range.

## SLC2. Gaussian score bound for the actual source-color current

Fix an actual pre-prior P, a current clock q, and noise age s in (0,q), with rho=q-s. Let the actual current hidden state and solution-color martingale be those of SIC:

    dV_s=a_s dB_s,       |a_s|<=L,
    d zeta_s=b_s dB_s.

The hidden prestate is sampled from P. Independently add the copied Gaussian observation with covariance 2a(C_h+rho E_v). Its velocity score has second moment

    ell=[2a(rho+A_h)]^(-1).

Let p be the observation density, m=E[zeta_s|observation], and

    J_s=p E[a_s b_s|observation].

Gaussian differentiation and boundedness of zeta give

    |m_v|<=2 E[|S_1| | observation],
    integral p |m_v|^2 <=4 ell.

Conditional Jensen also gives integral J_s^2/p<=L^2 E b_s^2. Hence Cauchy--Schwarz at the observation level proves the stronger absolute pairing estimate

    integral |2 J_s m_v|
          <=C L (E_P E_B b_s^2)^(1/2) (rho+A_h)^(-1/2). (SLC2.1)

The expectations in the b_s factor concern the SAME actual current pre-prior and Brownian interpolation. No source coefficient is differentiated. The copied clock is independent of these variables, which permits its expectation and h integral to be taken next. Arbitrary singular pre-priors are allowed: convolution with the positive Gaussian supplies the score identities.

## SLC3. All q, all auxiliary h, and original energy

Let

    e_q(P)=E_(prestate,B_q)|f(poststate)-f(prestate)|^2.

Conditional Brownian isometry gives

    integral_0^q E_P E_B b_s^2 ds
      =E_P Var(f(poststate)|prestate)
      <=e_q(P).                                      (SLC3.1)

The initial martingale color is the conditional terminal mean, not silently f(prestate); the inequality is exactly why this distinction causes no loss. The exact original-kernel marginal representation gives

    integral_0^infinity e_q(P)nu(dq)=Gamma_P:=E_P Gamma_K(f).

Integrating SLC2.1 first over copied clock and h, then applying Cauchy--Schwarz in (q,s), yields

    E_copy integral_0^H dh integral_0^infinity nu(dq)
           integral_0^q ds integral |2 J_s m_v|
       <=C [integral nu(dq) integral_0^q E b_s^2 ds]^(1/2)
             [integral nu(dq) integral_0^q M_H(q-s)^2 ds]^(1/2)
       <=C sqrt(H Gamma_P).                           (SLC3.2)

Every integral is nonnegative after taking the displayed absolute value, so Tonelli and finite cutoffs justify the exchanges before the finite bound is obtained. Infinite Gamma makes the assertion vacuous. No current-size cap or positive lower h cutoff is used. Restricting q to an actual finite current annulus gives the same estimate with its actual annular energy, because the second Cauchy factor is bounded on the larger full clock.

For an actual original stopped physical law with tau<=T and energy

    E=E_actual integral_0^tau Gamma_K(f)(physical age,Z_r)dr,

conditional application at its actual pre-prior, followed by physical-time Cauchy--Schwarz, gives

    total absolute martingale-color current <=C sqrt(H T E). (SLC3.3)

This statement presupposes the actual clock/process and stopped-record interface of the application. It does not identify a killed prior with a probability without retaining its cemetery record or appropriate subprobability version. It changes neither the marginal law nor the actual stopping convention.

## SLC4. What is gained, and what is still missing

SIC's earlier Young inequality paid this current by using half of the negative diffusion plus C H E. Equations SLC3.2--3.3 instead pay it absolutely at the square-root energy scale. Thus the FULL passive diffusion term can be kept when combining HCF color freezing with the unconditional clock-mixture Bregman defect. Losing a fixed fraction of that diffusion could obstruct a cancellation with that defect, so keeping its coefficient is material.

No sign or bound for the surviving attached prestate-color covariance is asserted. No uniform microscopic copy charge, physical entropy boundary, spatial overlap, or unrestricted Holder conclusion follows by itself. The all-dimensional directional version requires the corresponding positive copied covariance and uniform directional Schur negative moments; the Gaussian argument itself applies in any observation dimension along the chosen current direction.
