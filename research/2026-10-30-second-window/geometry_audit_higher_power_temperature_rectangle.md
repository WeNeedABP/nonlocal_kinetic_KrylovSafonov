# Independent audit of the higher-power temperature rectangle

Date: 2026-10-30. Auditor: `/root/clock_replica_regularization`.
Frozen source: `geometry_rank_power_entropy_source_rectangle.md`, Git
blob `17a829d0d06a366f5db5d76792e9bc5071619cb2`.
Conclusion: **NO_GAP_FOUND in RPE4--6 and their stated positive-heat,
fixed-velocity-scale scope.** This audit supplies no bound on the raw
base-heat derivative and does not exchange any fine limits.

## HTR1. Higher-power curvature comparison

At the same positive matrix M and direction H, let K0 denote the
trace-zero normalized direction from RPE1. For
`0<alpha<=beta<=1/(2D)`, the exact Hessian gives

    B_alpha[H,H]<=alpha g_alpha tr(K0^2),
    B_beta[H,H]>=(beta/2)g_beta tr(K0^2).

Here B denotes the positive Hessian of Phi. RPE5 gives
`S>=D(D-1)exp(L/(D-1))`, while
`g_alpha/g_beta=exp((beta-alpha)L)`. Since
`beta-alpha<1/(D-1)`,

    S^(-1)B_alpha[H,H]<=C_D(alpha/beta)B_beta[H,H].

No matrix or observed law changes between the two powers.

Pointwise in physical/base/center variables, the compact current
estimate is `sum_i B_alpha[J_i,J_i]<=16D alpha g_alpha`.
The source density is

    R_alpha_density=alpha b zS
                     >=c_m alpha g_alpha S.

Hessian Cauchy--Schwarz followed by Young therefore bounds the
transport by a chosen fraction of `r^(-sigma)R_alpha_density` and
an error `C r^(sigma+2)S^(-1)K_alpha_density`. The preceding comparison
turns this into `C(alpha/beta)r^(sigma+2)K_beta_density`.
This checks RPE11--12 including the location of the small power ratio.

## HTR2. Isotropic temperature and the source sign

For A=I, the exact derivative RPE4 has nonpositive sign if

    z[1-D alpha+(alpha/D)S]>=1.

AM--GM gives `S>=D^2exp(L/D)`. Weighted AM--GM with weights
`1-D alpha,D alpha` then gives

    1-D alpha+D alpha exp(L/D)>=exp(alpha L)=1/z.

Thus `D Phi_alpha(M)[I]<=0`, as claimed.

For `M_eta=M+eta(tr M)I`, the transformed positive gain satisfies
`c b_eta I<=A_eta<=C b_eta I` with
`b_eta=(1+D eta)b`. The transformed trace is
`tr M_eta=(1+D eta)tr M`, so `b_eta>=c_m tr M_eta`.

Split off half the lower isotropic gain. Its entropy derivative is
at most

    c2(1+D eta)(tr M)D Phi_alpha(M_eta)[I]
       =c2(1+D eta)partial_eta Phi_alpha(M_eta),

because `D Phi[I]<=0` and `b>=c_m tr M`; the inequality direction
is correct. The remaining gain retains both a structural lower and
upper bound, so RPE7 still supplies its negative source production
and its O(alpha) mass error. A fixed fraction of that production
pays the higher-power current debit. This reconstructs RPE14--15.

For the compact current, applying the temperature map does not lose
the relative bounds. In particular `-2M<=J_i<=2M` implies
`-2M_eta<=J_(eta,i)<=2M_eta` because the temperature map is positive.
The sharper summed Schur bound is also preserved by its completely
positive trace-plus-identity map, or may be replaced here by a
dimension-dependent sum of those individual relative bounds.

## HTR3. Every rectangle face and every scale factor

Multiply RPE15 by r^sigma and integrate physical time and temperature
over the stated finite rectangle. The physical time term is

    r^sigma integral_0^eta1 [H_alpha(T,eta)-H_alpha(t0,eta)]deta.

The terminal part is nonnegative on the left. The initial part must
be paid. At positive eta,

    Phi_alpha(M_eta)
       <=alpha (1+D eta)(tr M)
                       D log[(1+D eta)/(D eta)].

This follows by bounding each normalized eigenvalue below by
`eta/(1+D eta)` and using `1-exp(-alpha L)<=alpha L`.
The logarithmic bound is integrable as eta decreases to zero, so the
temperature-averaged initial face costs O(alpha) trace mass. The
coarse temperature face at fixed eta1 has the same O(alpha) bound.

The temperature integration is exactly

    -c2 integral_0^eta1(1+D eta)partial_eta H_alpha deta
      =c2H_alpha(0)-c2(1+D eta1)H_alpha(eta1)
                            +c2D integral_0^eta1H_alpha deta.

The fine eta=0 face therefore has the favorable sign. The last
integral, the scalar loss, and the remaining source have nonnegative
sign on the left. The higher-power heat debit acquires the factor
`r^sigma r^(sigma+2)=r^(2sigma+2)`.

After the normalized center integration from CMR, these observations
give precisely the structure of RPE16:

    Hcal_alpha(r,epsilon,0)
       <=C alpha B(1+r^sigma+|I|)
          +C(alpha/beta)r^(2sigma+2)
                                   [-partial_epsilon Vcal_beta].

No physical initial edge has been replaced by a raw determinant
inverse or an unproved source entropy.

## HTR4. Bounded potential and logarithmic limit

The preceding integrable temperature bound with beta in place of
alpha proves `0<=Vcal_beta<=C beta B|I|`. Temperature commutes with
common base heat, and Phi_beta is convex. Thus
`-partial_epsilon Vcal_beta>=0` in the ordinary integrated heat
sense. This checks both parts of RPE17.

For fixed beta and a positive heat scale where the derivative is
defined, the right side after dividing by alpha is independent of
alpha. The scalar function `(1-exp(-alpha L))/alpha` increases to L
as alpha decreases. Monotone convergence therefore gives the
logarithmic shape budget RPE18, with the retained bounded-potential
derivative.

That derivative may be unbounded and concentrate at epsilon=0.
Neither its bounded primitive nor the favorable eta face gives a
uniform pointwise raw-heat bound. The source's final unresolved
boundary statement is consequently necessary and accurate.
