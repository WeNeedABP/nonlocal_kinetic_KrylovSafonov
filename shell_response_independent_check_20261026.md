# Independent check: additive kinetic shell response and velocity-prior width

Date: 2026-10-26. Author: `/root/fresh_target_attack/crossing_cycle/pair_entropy_check`.
Status: exact linear additive-model calculation, author checked.
This is not a statement for arbitrary spatially dependent kernels.
The parent requested the smooth-prior versus concentrated-prior comparison;
the Fourier derivation and estimates below were reconstructed independently.

## SRC1. Exact Fourier response and sign convention

Let L0 have velocity Fourier symbol -kappa |eta|^sigma, where kappa>0 and
0<sigma<2. Use the convention

    p_hat(eta)=integral_R exp(-i eta v)p(v)dv.

Consider zero initial data and one spatial mode

    partial_t rho+v partial_x rho=L0 rho
       +epsilon r^(-sigma) a(t) exp(i k x) exp(i eta0 v)p(v).

Complex notation is only for convenience; real parts obey the real equation.
Write rho=exp(i k x)g(t,v). The velocity Fourier equation is

    partial_t g_hat-k partial_eta g_hat
       =-kappa |eta|^sigma g_hat
         +epsilon r^(-sigma) a(t)p_hat(eta-eta0).

Along the backward characteristic from (t,eta), its frequency at source
clock s is eta+k(t-s). Thus the spatial marginal mode m_k(t)=g_hat(t,0)
is exactly

    m_k(t)=epsilon r^(-sigma) integral_0^t a(t-u)
       exp[-kappa |k|^sigma u^(sigma+1)/(sigma+1)]
       p_hat(k u-eta0)du.                          (SRC1.1)

Take fixed K!=0 and E, and set

    k=K r^(-1-sigma),     eta0=E/r,
    D_K(z)=exp[-kappa |K|^sigma z^(sigma+1)/(sigma+1)].

Then

    m_k(t)=epsilon integral_0^(t/r^sigma)
       a(t-r^sigma z)D_K(z)p_hat((Kz-E)/r)dz.        (SRC1.2)

When E/K>0 the Fourier band of a fixed smooth prior is crossed near
z=E/K, i.e. physical age (E/K)r^sigma. Its age width is 1/|k|,
which is r times the damping lifetime r^sigma. This is the source of
the extra r factor for a smooth fixed velocity prior.

## SRC2. The full Lq interpolation family

If a is bounded and p_hat belongs to Lq(R), 1<=q<=infinity, Holder's
inequality and the affine frequency change of variables yield

    |m_k(t)|<=|epsilon| ||a||_infinity
       (r/|K|)^(1/q) ||p_hat||_Lq ||D_K||_Lq'(0,infinity),  (SRC2.1)

with q' conjugate to q. The endpoint q=1 uses ||D_K||_infinity=1,
and q=infinity uses the finite L1 norm of D_K. In particular

    p_hat in L1: |m_k(t)|<=|epsilon| ||a||_infinity
                                    (r/|K|)||p_hat||_L1;
    p_hat in L2: |m_k(t)|<=C |epsilon| ||a||_infinity
                                          sqrt(r)||p_hat||_L2.

Constants are independent of r,t,E. For 1<=b<infinity,

    ||D_K||_Lb^b
      =Gamma(1/(sigma+1))/(sigma+1)
        [(sigma+1)/(b kappa |K|^sigma)]^(1/(sigma+1)).

With the stated Fourier convention, Plancherel gives
||p_hat||_L2=sqrt(2 pi)||p||_L2. No smoothness assumption beyond the
specified Fourier integrability is used in these upper bounds.

## SRC3. Sharpness and concentration

For fixed K,E>0, a=1, and t/r^sigma tending to T>E/K (including
T=infinity), suppose p_hat is integrable. Dominated convergence after
y=(Kz-E)/r gives

    m_k(t)/(epsilon r)
       -> D_K(E/K) K^(-1) integral_R p_hat(y)dy.     (SRC3.1)

For a smooth probability density with p(0)>0 this limit is
2 pi p(0)D_K(E/K)/K>0. Thus the O(r) estimate is attained by a fixed
Gaussian prior. For the same-sign resonance the damping factor at the
band crossing is a fixed positive number, not a power of r.

For r-scale concentrated probability priors

    p_r(v)=r^(-1)P(v/r),    p_r_hat(eta)=P_hat(r eta),

SRC1.2 instead becomes

    m_k(t)=epsilon integral_0^(t/r^sigma)
               a(t-r^sigma z)D_K(z)P_hat(Kz-E)dz.   (SRC3.2)

With a=1 and Gaussian P this has a nonzero O(epsilon) limit. A Dirac
prior at v=0 has p_hat=1 and gives exactly

    m_k(t)=epsilon integral_0^(t/r^sigma)D_K(z)dz

when a=1. The Dirac example is a distributional-source mild model,
not a classical target-kernel counterexample. Other centers can be
handled in a Galilean frame or with the matching temporal phase.

The L2 exponent is sharp uniformly over probability priors with bounded
L2 norm. Let p0,P be fixed Gaussian probability densities and set

    p_r=(1-sqrt(r))p0+sqrt(r) r^(-1)P(v/r),   0<r<1.

Their L2 norms stay bounded. The broad component contributes O(r), and
the narrow component contributes a positive constant times sqrt(r)
by SRC3.2. Thus the response is Theta(epsilon sqrt(r)). More generally,
weighting the narrow component by r^(1/q) gives the sharp uniform
Lq-Fourier exponent in SRC2.1.

For a SINGLE fixed prior with p_hat in Lq, 1<q<infinity, the bound can
be sharpened to o(r^(1/q)): split p_hat into a fixed compact frequency
part and an Lq-small tail in SRC1.2. The compact part is O(r), while
the tail has arbitrarily small coefficient in SRC2.1. This does not
improve the uniform rate over bounded Lq classes.

## SRC4. Exact additive shell operator

Let b>=0 be even, integrable, supported in 1<=|z|<=2, and nonzero. Define

    L_r q(v)=r^(-sigma) integral [q(v+r z)-q(v)]b(z)dz,
    psi(theta)=integral [1-cos(theta z)]b(z)dz.

Its Fourier symbol is -r^(-sigma)psi(r eta), and 0<=psi<=2||b||_L1.
For forcing epsilon a(t)exp(i k x)L_r[exp(i eta0 v)p(v)], SRC1.2 becomes

    m_k(t)=-epsilon integral_0^(t/r^sigma)
       a(t-r^sigma z)D_K(z)psi(Kz)p_hat((Kz-E)/r)dz. (SRC4.1)

Consequently all bounds in SRC2 hold with an extra factor at most
2||b||_L1. The smooth-prior asymptotic in SRC3.1 acquires the factor
-psi(E), which is nonzero for E!=0 under the displayed nonzero L1 shell
hypothesis. Gaussian concentrated priors and the Dirac0 prior give
nonzero O(epsilon) responses, now with negative sign for epsilon>0.
The shell source has zero instantaneous velocity integral because
psi(0)=0, but subsequent kinetic transport creates this marginal mode.

Operator ordering matters: the source above is L_r[exp(i eta0 v)p],
not exp(i eta0 v)L_r p. The latter instead inserts psi(r(ku-eta0)) in
SRC1.1 and can have a further small-frequency suppression for smooth p.
No statement for state-dependent shell coefficients, repeated nonlinear
feedback, arbitrary current-location priors, or the full Holder target
is inferred from this additive calculation.
