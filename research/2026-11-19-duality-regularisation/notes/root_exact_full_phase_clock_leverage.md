# Exact mean leverage of the full kinetic stable-clock Gramian

Date: 2026-11-19. Author: `/root`.
Status: exact clock-only identity and normalization of the two Gaussian history carriers. It does not condition an original native source on the future clock.

Let `0<a=sigma/2<1` and let S have Levy measure
`nu(dq)=c_nu q^(-1-a)dq`. In dimension d put

    E_u=(-u I_d,I_d)^T,
    Sigma_r=integral_(0,r] E_u E_u^T dS_u,
    L_r=||E_0^T Sigma_r^(-1) E_0||.                           (L1)

The scalar clock makes the matrix inside this norm a scalar times I_d.
The inverse moment proof in
`root_delayed_future_gramian_clock_and_coherent_transfer.md`,
`3d8fb266a0362c27cb970028b09d70b6c4cca9eb`,
uses two separated clock intervals and proves positivity and all needed inverse moments. It also implies integrability of the negative part of log det Sigma_r. Its positive part is integrable because
`||Sigma_r||<=C_r S_r` and a positive stable variable has every positive moment below a. Thus all logarithmic expectations below are finite at positive r.

## 1. Log-determinant increment and reversal

Sigma has positive semidefinite jumps `q E_r E_r^T` and no continuous part.
On any interval [epsilon,R] with epsilon>0, the matrix determinant lemma and the finite-variation chain rule give

    log det Sigma_R-log det Sigma_epsilon
       =d sum_(epsilon<t_j<=R)
            log(1+q_j L_edge(t_j-)),

    L_edge(r)=||E_r^T Sigma_r^(-1) E_r||.                    (L2)

One can first retain finite jump sets and use positive limits; or use the matrix finite-variation chain rule directly after localization away from singularity. The remaining infinite small-jump sum is nonnegative.

The deterministic matrix
`J_r=[[-I_d,-r I_d],[0,I_d]]` is an involution, has determinant of absolute value one, and maps E_u to E_(r-u). Time reversal of the Poisson clock on (0,r) therefore shows

    J_r Sigma_r J_r^T has the same law as Sigma_r,
    L_edge(r) has the same law as L_r.                       (L3)

At deterministic r, its left limit and value agree almost surely. No reversal of the original state-dependent physical process is involved.

## 2. Exact leverage moment

Stable scaling gives

    Sigma_r has law A_r Sigma_1 A_r^T,
    A_r=diag(r^(1+1/(2a)) I_d,r^(1/(2a)) I_d).

Consequently,

    E log det Sigma_R-E log det Sigma_epsilon
          =d(2+2/a) log(R/epsilon),
    E L_r^a=r^(-1) E L_1^a.                                (L4)

The exact scalar integral is

    I_a=integral_0^infinity log(1+x)x^(-1-a)dx
                         =pi/[a sin(pi a)].                 (L5)

Integration by parts reduces it to the standard beta integral
`a^(-1) integral_0^infinity x^(-a)/(1+x)dx`.
Applying the actual Poisson compensation formula to L2, then L3–L5, proves

    c_nu I_a E L_1^a=2+2/a,

    E L_r^a
       =[(2+2/a)a sin(pi a)/(c_nu pi)]/r.                    (L6)

Compensation uses only the scalar clock's own predictable past in L2.
The expectation equality then uses the clock-only reversal. It does not insert an anticipative weight into an original source inequality.

## 3. Exact masses of the two full history carriers

For the heat-leverage upper carrier with Gaussian amplitude b>0,

    k_min(q,s)=min(1,q s L_r/b)/s,

the complete q,s integral, averaged over the strictly future clock, is

    E integral nu(dq) integral_0^1 k_min(q,s)ds
      =[(2+2/a) sin(pi a)/(pi a(1-a))] b^(-a)/r.              (L7)

Indeed `integral Psi(x)x^(-1-a)dx=1/[a^2(1-a)]` and L6 apply.
This is the heat-leverage upper convention in the source-only theorem.
Replacing heat leverage by literal actual-covariance leverage would
retain its corresponding factor `2^(-a)`.

For the positive original-matrix score carrier the actual covariance is
`2b[Gamma_r+q(1-s)D_rD_r^T]`. After the invertible forecast shear its
directional Gaussian-score variance is

    kappa_s=(1/(2b)) L_r/[1+q(1-s)L_r].

Thus

    integral_0^1 q kappa_s ds
                =(1/(2b)) log(1+q L_r),

    E integral nu(dq) integral_0^1 q kappa_s ds
                =(1+1/a)/(b r).                             (L8)

This exact constant confirms both the mirror-endpoint dependence and the retained inverse amplitude. There is no cutoff at large q, no finite second moment of S, and no dependence on a latent spatial or velocity moment.

The computation gives the mean part of the delayed-clock estimate with an exact constant. Its variance and its original-profile source transfer still require the separate finite-range and delayed-adaptation arguments. In particular L8 does not make the total critical age measure finite down to zero, nor make a bounded Gaussian potential pay an order-N copy bank.
