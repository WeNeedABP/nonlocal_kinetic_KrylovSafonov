# Canonical insertion curvature is controlled by the actual gap entropy

Date: 24 November 2026 UTC. Author: /root/two_slot_reserve.
Identifier: **NCB38**, version 1.
Status: exact canonical-source Schur identity and integrated negative-curvature bound; independent audit requested. No finite stable-mark estimate or shifted-prior budget is asserted.

## 1. Same one-hot optimum and exact scope

Use the actual one-hot Moreau functional WCM38, exact 907571e07a7901c9c772233e6f7481659d82c686; the positive-loss and entropy bounds GEM38, exact 89dda5e0947580561628fca950defa862ca0d020; and PKD38, exact 9f06ff6f2bf7212fd538c4f03fc50f2335a59066. The root independently checked the Schur coefficient below before this note was frozen.

Let nu_0,nu_1 be arbitrary finite tagged priors, of total mass M. No source-position moment, density, or compact support is required. Fix Gamma>0, 0<p<=1/4, k>=1, m=2/p, t0=k/(k+1), c=1/t0. Omit empty tags.

For the ACTUAL source optimum s_i=t0 b_i, set

    P=K_Gamma(nu_0+nu_1),
    R_i=K_Gamma(b_i^m nu_i)/P,
    R_(o,i)=t0^m R_i,
    f_i=R_(o,i)^(p/2),
    B_i=K_Gamma(R_i^(p-1)),
    B_(o,i)=t0^(2-m) B_i.

These are the same outputs and source decisions throughout the note. In particular no new optimal output is computed at a shifted prior.

The old output functions f are now frozen. For an inserted source of tag i at any phase z, let s_i(z) be the unique canonical solution

    s_i+(B_(o,i)/k)s_i^(m-1)=1.

It agrees with the actual source on nu_i-almost every original source. Define its insertion gap

    h_i(z)=c[(1-p)sum_j K_Gamma(f_j^2)(z)
                +p B_(o,i)(z)s_i(z)^m
                +k(1-s_i(z))^2]-1 >=0.

The total actual gap is Z=sum_i integral h_i dnu_i.

The canonical h_i is smooth at every inserted phase. For arbitrary finite priors this follows by taking a positive colored mass in a compact set: its Gaussian lower bound, together with the global upper bound for P, makes K_Gamma R_(o,i)^(p-1) and its derivatives finite on source compacts. The resulting outer Gaussian tail has strictly positive quadratic coefficient p. The implicit scalar source equation has derivative at least one. These facts do not require a moment of the prior.

## 2. Exact canonical-source Schur complement

For a trial source value t>=0 define the nonnegative joint loss

    ell_i(t,y)
      =c[(1-p)sum_j f_j(y)^2
                +p t^m f_i(y)^(2-m)+k(1-t)^2]-1.

Young's inequality gives ell_i(t,y)>=0 for every t,y. Put

    F_i(z,t)=integral K_Gamma(y-z)ell_i(t,y)dy.

Then h_i(z)=min_t F_i(z,t)=F_i(z,s_i(z)). Let e be a constant phase direction and put

    kappa_e^2=|Gamma^(-1/2)e|^2.

In the following frozen derivative of F_i, the scalar t is held fixed. Exact source stationarity and the positive scalar Hessian give

    partial_ee h_i
      = integral (partial_ee K_Gamma)(y-z)
                              ell_i(s_i(z),y)dy - A_(i,e)(z),

    A_(i,e)
      = 2c s_i^(2m-2) (partial_e B_(o,i))^2
                         /[k+(m-1)B_(o,i)s_i^(m-2)] >=0.     (N1)

Indeed F_tt=2c[k+(m-1)B_(o,i)t^(m-2)] and
F_et=2c t^(m-1) partial_e B_(o,i), so N1 is the ordinary scalar Schur complement F_ee-F_et^2/F_tt. This source response is retained exactly.

Since

    partial_ee K_Gamma
      =K_Gamma{[e^T Gamma^(-1)(y-z)]^2-kappa_e^2},

positivity of the same loss gives the pointwise frozen lower bound

    integral (partial_ee K_Gamma)ell_i
      >=-kappa_e^2 h_i.                                    (N2)

This is not an assertion that an infimum of Gaussian convolutions is a supersolution; N1 includes the nonnegative response debit explicitly.

## 3. The response debit is a conditional Gaussian entropy

At every inserted phase define the actual backprojection tilt

    d rho_(i,z)(y)
       =K_Gamma(y-z)R_i(y)^(p-1)dy/B_i(z),

and its relative entropy against the same source Gaussian,

    D_(i,z)
       =integral d rho_(i,z)
                        log[R_i(y)^(p-1)/B_i(z)] >=0.        (N3)

The constant normalization t0 cancels from this conditional probability. Its Gaussian tails have positive quadratic coefficient p, so its required moments and entropy are finite at each fixed z. Set

    a_i(z)=b_i(z)^m B_i(z).

The exact old-source conditional-noise entropy is

    D_noise=sum_i integral a_i D_(i,z)dnu_i < infinity.      (N4)

This is GEM's same analytic joint measure, not a physical law. GEM and PKD also give

    D_noise=[(1-p)/p] E-S,
    E=sum_i integral P R_i^p(-log R_i^p),
    S=sum_i integral a_i log B_i dnu_i >=0,
    E<=10 Z log(eM/Z).                                     (N5)

The conditional Gaussian variational inequality proves

    |integral xi d rho_(i,z)|^2 <= 2D_(i,z),
    xi=Gamma^(-1/2)(y-z).

For example compare against exp(theta.xi-|theta|^2/2) and optimize theta. Differentiating the Gaussian backprojection also gives

    Gamma^(1/2)grad log B_i=integral xi d rho_(i,z).

Therefore

    |partial_e log B_i|^2 <= 2 kappa_e^2 D_(i,z).             (N6)

Discarding only k from the positive denominator in N1 yields

    A_(i,e)
      <=[2c/(m-1)] s_i^m B_(o,i)
                                  |partial_e log B_i|^2
      <=[4t0/(m-1)] a_i kappa_e^2 D_(i,z),                  (N7)

where s_i^m B_(o,i)=t0^2 a_i. This accounts for every power of t0 and p.

## 4. Integrated negative curvature and its available weights

Combining N1, N2 and N7, then integrating the ORIGINAL tagged priors, proves

    sum_i integral (-partial_ee h_i)_+ dnu_i
      <=kappa_e^2[Z+4t0 D_noise/(m-1)]
      = kappa_e^2[Z+4t0 p D_noise/(2-p)]
      <=kappa_e^2[Z+2E]
      <=kappa_e^2 Z[1+20 log(eM/Z)].                         (N8)

For the second inequality use N5 and
4t0(1-p)/(2-p)<=2. The negative source entropy S has only been dropped at this explicitly identified one-sided step. The sharper preceding formula retains the exact D_noise.

These are finite honest integrals. Indeed the absolute frozen term in N1 is bounded, after old-source integration, by

    kappa_e^2(W2+Z),

where W2 is GEM's positive joint-loss noise moment. The integrated response term is finite by N4 and N7. Thus both signs of the old-source canonical Hessian are integrable; N8 does not rely on subtracting two undefined quantities.

More generally, for any measurable old-source weights 0<=q_i(z)<=Q,

    sum_i integral q_i(z) partial_ee h_i(z)dnu_i(z)
      >=-Q kappa_e^2[Z+4t0 p D_noise/(2-p)].                 (N9)

The weights may vary arbitrarily with the source. This is a directional local-curvature estimate on the old tagged measures, not a selected stable-row theorem.

## 5. Exact remaining finite-mark obligation

A finite stable mark evaluates h_i(z+Lw) and h_i(z-Lw). Integrating its Taylor remainder evaluates Hessians at shifted phases while retaining the old source weights. N8 only integrates the Hessian at the OLD source measure. The shifted canonical sources still use the old optimized output, and need not form the actual variational optimum for the shifted measure.

Consequently N8 cannot simply be integrated along a physical mark and charged to the same Z. No bound for those shifted measures has been proved here. The receiving response, native constraints, any true stopped death measure, and full physical tails remain part of a complete current argument.

The precise new result is that local negative source curvature has the actual gap/conditional-noise entropy resource in N8, with no additive mass floor. Transferring that resource to the complete finite receiving current remains open.
