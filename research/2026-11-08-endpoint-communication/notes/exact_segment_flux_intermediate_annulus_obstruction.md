# Intermediate annuli obstruct the exact segment-flux telescope too

Date: 2026-11-09 UTC. Author: /root.
Abbreviation: JSC. Status: **new exact-flux method obstruction; independent audit requested.**
This is not a counterexample to the exact Holder target.

Frozen inputs read completely:

- JSF, exact_positive_jump_segment_flux.md, blob e0188708ab2e323db9494e2faa0de5e1eea961cf.
- KJN, research/2026-11-05-native-overlap/notes/krylov_jump_actual_forward_null_telescope_obstruction.md, blob 0bc93e4f9a16932038df04ae60c83b05b8ee289b.

The original KJN bands contain whole forward-null annular pairs, so JSF's scalar exact tensor annihilates their perturbations on those bands. This note computes different bands which cut between the two constituent annuli. The exact positive forward tensor then has the same type of divergent logarithmic amplitude loss. Its original large-jump remainder cancels the forward action and cannot be discarded.

## 1. The same actual laws and the new potential

Use KJN's fixed d=1, 0<sigma<2, 1<p<2, 0<theta_0<theta_1, smooth positive actual density mu_t, and actual conservative rows k_N. In particular lambda=3/4 and Lambda=5/4 may be kept, independently of N. Every law has the SAME mu_t on 0<=t<=1. Its construction, full tails, zero symmetric-truncation drift and transport are unchanged.

Use KJN's kinetic Gaussian covariance Sigma_h and write R=h^(1/sigma). Let J_(N,R) be JSF's EXACT positive core segment tensor for k_N mu_t. Define

    P_(t,h)^theta=mu_t*g_(theta Sigma_h),
    Q_(N,t,h)^theta=R^(sigma-2) J_(N,R)*g_(theta Sigma_h),

    V_(N,t)^seg(h,theta)
        =int |Q_(N,t,h)^theta|^2
                            (P_(t,h)^theta)^(p-2) dx dv.      (JSC1)

The normalization is inside Q. There are structural c,C,h_*>0 and
h_N down to zero such that

    sup_(N,t,h<=h_*,theta in [theta_0,theta_1])
              [int(P_(t,h)^theta)^p+V_(N,t)^seg(h,theta)]<=C, (JSC2)

but

    int_0^1 int_(h_N)^(h_*)
       [V_(N,t)^seg(h,theta_0)-V_(N,t)^seg(h,theta_1)]
                                                   dh/h dt>=cN. (JSC3)

At every h the integrand is nonnegative, because R is fixed during the amplitude comparison and numerator and denominator receive the same extra Gaussian convolution. JSC2 follows directly from JSF12 and KJN's uniform Lp bound for mu_t: for the natural covariance at h=R^sigma, the parameter R^2||(Sigma_h^-1)_(vv)|| is fixed.

Thus even an EXACT positive forward tensor does not by itself give the desired scale telescope.

## 2. Which annular part the core includes

Retain KJN's even annuli

    A(u)=1_(1/2<|u|<5/8),
    B(u)=1_(7/8<|u|<1),

its g_rho(v)=chi_v(v)cos(v/rho), and

    psi_F=int(1-cos u)F(u)|u|^(-1-sigma)du>0,
       F=A,B.

The jth perturbation multiplied by the actual density is exactly

    H_j mu_t
       =chi_x(x)cos(n_j x) rho_j^sigma/C_*
           [A(w/rho_j)L_(B,rho_j)g_(rho_j)(v)
             -B(w/rho_j)L_(A,rho_j)g_(rho_j)(v)],              (JSC4)

with n_j=rho_j^(-(1+sigma)). KJN's fixed small multiplier epsilon is inserted when forming k_N.

Choose fixed numbers q_0=2/3 and q_1=3/4. On the radius band

    q_0 rho_j <= R <= q_1 rho_j,                               (JSC5)

the core includes ALL of A_j and NONE of B_j. Every smaller annular pair is wholly included, and every larger pair is wholly excluded, by the original lacunarity rho_(j+1)<rho_j/4.

The exact segment tensor of a wholly included pair is zero by JSF13: its scalar second derivative is the zero forward action and its velocity support is compact. Thus ONLY the jth partial pair contributes to the perturbation of J_(N,R) on JSC5. There is no small-annulus covariance tail to estimate.

## 3. Compute the actual segment tensor on the intermediate band

Set rho=rho_j. The contribution of JSC4 to the unnormalized tensor is

    J_R^(H_j)(x,v)
      =chi_x(x)cos(n_jx)rho^sigma/C_*
        int A(w/rho)w^2 nu(dw)
          int_0^1(1-theta)
             [L_(B,rho)g_rho](v-theta w)dtheta.                (JSC6)

This formula comes directly from JSF2; no incoming-state covariance is substituted.

Uniformly in v,

    rho^sigma L_(B,rho)g_rho(v)
         =-psi_B chi_v(v)cos(v/rho)+O(rho)1_compact(v).

Replacing chi_v(v-theta w) by chi_v(v) costs another O(rho), because |w|<=rho and chi_v is Lipschitz. Pairing w and -w removes the sine part. The elementary identity

    int_0^1(1-theta)cos(theta u)dtheta=(1-cos u)/u^2

then gives the exact leading term

    J_R^(H_j)(x,v)
      =-[psi_A psi_B/C_*]rho^(2-sigma)
             chi_x(x)chi_v(v)cos(n_jx)cos(v/rho)
            +O(rho^(3-sigma))1_compact(x,v).                 (JSC7)

On the interior where all cutoffs are one, the leading formula is exact. Globally the stated error is uniform; the supports lie in one fixed compact. The amplitude psi_A psi_B is strictly positive for every fixed sigma. No difference of two nearly equal second moments is involved.

If R=q rho, q in [q_0,q_1], the normalized perturbation in JSC1 is therefore

    -[epsilon psi_A psi_B/C_*] q^(sigma-2)
        chi(x,v)cos(n_jx)cos(v/rho)+O(epsilon rho)1_compact.   (JSC8)

## 4. Gaussian amplitude loss on every intermediate band

Put u=h/rho^sigma=q^sigma and qK=2/sigma-1, reserving q for R/rho. The two mode frequencies are xi_pm=(n_j, +/-rho^-1), and the exact Gaussian exponents are KJN's

    E_pm(u)=int_0^u r^(qK)(r mp 1)^2 dr.                       (JSC9)

On u in [q_0^sigma,q_1^sigma], both E_pm are bounded above and strictly bounded away from zero. Consequently

    exp(-2theta_0 E_pm)-exp(-2theta_1 E_pm)>c>0

uniformly on that interval.

The Gaussian observation of chi times each oscillatory mode differs from chi times its exact Gaussian multiplier by O(rho) in the same weighted norm used by KJN. The proof is unchanged: compact cutoff Lipschitz error, Gaussian tails, and the uniform polynomial lower bound for mu_t and P pay the remainder. The new leading coefficient q^(sigma-2) is bounded above and below on this compact band.

The normalized BASELINE tensor satisfies

    R^(sigma-2) J_R^(a0) = b0 mu_t+O(R)
       on fixed compact sets,      b0=1/(2-sigma),             (JSC10)

with uniform derivative bounds there. This follows either from JSF2 and the smooth mu_t or by the probability convolution representation of its baseline segment kernel. Its coefficient potential has nonnegative amplitude loss by convexity, for each fixed R.

After squaring JSC8 and averaging its oscillations as in KJN7, the leading perturbation potential is

    [epsilon^2 psi_A^2 psi_B^2/(8C_*^2)]
       q^(2sigma-4) W_t
         [exp(-2theta E_+(q^sigma))
                       +exp(-2theta E_-(q^sigma))]+o(1),      (JSC11)

where W_t=int chi^2 mu_t^(p-2) is uniformly positive and finite. Cross terms with the baseline tend to zero by integration by parts in the fixed high-frequency modes, using the compact derivative and lower bounds. All errors are uniform in t,q,theta in their stated compact sets.

Choose rho_1 sufficiently small, and then its fixed geometric descendants, so that the errors are less than half the positive leading amplitude difference. This gives

    V_(N,t)^seg(h,theta_0)-V_(N,t)^seg(h,theta_1)>=c0>0        (JSC12)

for every j<=N and
h in [(q_0 rho_j)^sigma,(q_1 rho_j)^sigma].
These bands are disjoint and each has logarithmic length
sigma log(q_1/q_0)>0.
Taking h_N=(q_0 rho_N)^sigma and h_*=(q_1 rho_1)^sigma proves JSC3.

The inherited KJN construction permits choosing the radii this small before N. Its ellipticity, actual density and moment constants remain fixed. No infinite-N feedback law is required.

## 5. The exact omitted forward cancellation

The full jth perturbation satisfies

    (L_(H_j))^*mu_t=0.

On JSC5, the core has only the A term of JSC4, and hence

    (L_(H_j,core))^*mu_t
      =chi_x cos(n_jx)rho^sigma/C_* L_(A,rho)L_(B,rho)g_rho,
    (L_(H_j,tail))^*mu_t=-(L_(H_j,core))^*mu_t.                (JSC13)

In the central velocity region the first expression is
+[chi_x cos(n_jx)/C_*]rho^(-sigma)psi_A psi_B cos(v/rho);
it is the second derivative of the negative tensor in JSC7. Its tail partner has exactly the opposite sign. The actual full density evolution is still the unchanged smooth baseline.

JSC therefore pinpoints the missing object: the exact tensor and its complementary original large-mark forward term must be treated together. The latter is not a negligible error merely because the tensor is positive or its observed perspective is bounded by entropy.

A full-flux alternative at sigma>1 avoids this core/tail split in scalar velocity, but JSF6--8 explicitly retain its nonuniform, potentially degenerate effective coefficient. Neither alternative currently supplies a uniform occupation estimate. The target remains open.
