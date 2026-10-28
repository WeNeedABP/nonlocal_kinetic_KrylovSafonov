# Independent paired-frequency probe: exact equations and suppressed second mode

Date: 28 October 2026. Author:
`/root/entropy_approximation/square_dini_audit`, an actual separate worker.
Requested by `/root/entropy_approximation` after the root-priority TFS audit.

Status: explicit necessary/formal stationary perturbation equations and a
proved asymptotic for their bounded Fourier solutions. The Ornstein--Uhlenbeck
drift below is an added diagnostic confinement and is NOT an admissible term
in the repository target. No differentiable family of stationary densities,
actual target counterexample, or Riesz-product construction is claimed.

The parent derived the same exact mode equations and a complementary global
transport-tail obstruction. The fixed-spatial-frequency asymptotic below was
derived independently. The final free-baseline calculation also independently
checks the parent's stated formula and constants.

## PM1. A free even stable velocity law has no stationary probability marginal

This obstruction does not require a velocity first moment. Suppose a law with
zero velocity drift, no continuous velocity martingale, and an even jump
density between lambda and Lambda times the stable density had the same
probability velocity marginal at every physical time. For the bounded test
cos(xi v), its actual generator is

    L_t cos(xi v)=-|xi|^sigma a_t(xi) cos(xi v),
    c_sigma lambda<=a_t(xi)<=c_sigma Lambda.

Evenness cancels the sine term. Choose R with velocity tail probability
delta sufficiently small, then choose nonzero xi so small that cos(xi v)>=1/2
on |v|<=R. Uniformly at every time,

    E[a_t(xi)cos(xi V_t)]
      >=(c_sigma lambda/2)(1-delta)-c_sigma Lambda delta>0.

The martingale identity contradicts constancy of E cos(xi V_t). Bounded
smooth velocity cutoffs justify this test if the martingale problem is
initially stated only on compact tests: their generators are uniformly
bounded by the stable upper estimate and converge pointwise, so dominated
convergence applies. The same argument works after averaging any retained
history or spatial variable. Thus a stationary probability cannot simply be
assumed for unconstrained even stable velocity dynamics.

## PM2. Explicit diagnostic model and Fourier conventions

Now add a confining velocity drift -gamma v, gamma>0, and put x on the
2pi-periodic torus with normalized Haar measure dx/(2pi), and v on R.
All densities and spatial marginal amplitudes below use that Haar measure.
Define

    L_0 f(v)=(1/2) integral delta_w f(v)|w|^(-1-sigma)dw,
    L_m f(v)=(1/2) integral_(1/m<=|w|<2/m)
                                      delta_w f(v)|w|^(-1-sigma)dw.

Use the coefficient

    k(x,v,w)=a_0+epsilon[cos(nx+mv)+cos(nx-mv)]
                                      1_(1/m<=|w|<2/m),

with n a positive integer and m>0. Since the bracket has absolute value
at most two, fixed sufficiently small epsilon keeps k between fixed positive
bounds. Write a=a_0 c_sigma, where L_0 has Fourier multiplier
`-c_sigma|eta|^sigma`, under

    fhat(eta)=integral_R exp(-i eta v)f(v)dv.

The baseline stationary velocity density has Fourier transform

    phi(eta)=exp(-b|eta|^sigma),       b=a/(gamma sigma).

It is the law of a stable stochastic integral with the exponentially decaying
OU kernel; its Fourier transform is integrable with every polynomial weight,
so its density is smooth. Its use here expressly changes the original
unconfined problem.

Set

    Q(u)=integral_(1<=|y|<2)(1-cos(uy))|y|^(-1-sigma)dy,
    Q_m(eta)=m^sigma Q(eta/m),
    kappa_sigma=integral_1^2 y^(1-sigma)dy
                =(2^(2-sigma)-1)/(2-sigma).

Then L_m has multiplier -Q_m, Q(1)>0, and

    Q(u)=kappa_sigma u^2+O(u^4),
    Q_m(eta)<=C m^(sigma-2)eta^2,
    Q_m(eta)<=c_sigma|eta|^sigma.

The first upper bound is global, from 1-cos y<=y^2/2; the last follows
by retaining only part of the full stable increment integral.

## PM3. Necessary first- and second-order mode equations

The forward perturbation is `L_m(c rho)`, where

    c(x,v)=2 cos(nx)cos(mv).

The order matters: it is not `c L_m rho`. Expanding a hypothetical normalized
stationary family, or simply its formal hierarchy, with x-Fourier coefficient
r_1 at order epsilon and frequency n, and r_2 at order epsilon^2 and frequency
2n, gives

    A_n r_1=L_m[cos(mv)rho_0],
    A_(2n) r_2=L_m[cos(mv)r_1],
    A_l=i l v-gamma partial_v(v dot)-a_0 L_0.

Indeed the coefficient at each of the spatial frequencies plus/minus n is
cos(mv), with no additional factor two. In velocity Fourier variables,

    A_l=(gamma eta-l)partial_eta+a|eta|^sigma,
    f_(1,m)(eta)=-(Q_m(eta)/2)[phi(eta-m)+phi(eta+m)],
    f_(2,m)(eta)=-(Q_m(eta)/2)
                            [rhat_(1,m)(eta-m)+rhat_(1,m)(eta+m)].

The physical real spatial marginal has first-mode contribution
`2epsilon rhat_(1,m)(0) cos(nx)` and second-mode contribution
`2epsilon^2 rhat_(2,m)(0) cos(2nx)`. A separate zero spatial mode occurs
at order epsilon^2; its normalization is not the 2n equation and must not
be silently replaced by pointwise division by a product factor.

For l>0 define

    eta_s=l/gamma+(eta-l/gamma)exp(-gamma s),
    E_l(s;eta)=exp[-a integral_0^s |eta_u|^sigma du].

Every bounded Fourier solution of A_l u=f is necessarily

    u(eta)=integral_0^infinity E_l(s;eta) f(eta_s)ds.          (PM3.1)

To verify the sign, eta_s'=l-gamma eta_s is the negative of the differential
operator's characteristic vector. Differentiating E_l(s;eta)u(eta_s) gives
`-E_l(s;eta)f(eta_s)`. Its terminal term vanishes because eta_s tends to
l/gamma!=0, so the integrated killing diverges. This also proves uniqueness
in the bounded Fourier class. In particular f_(1,m)<=0, so rhat_(1,m)<=0;
then f_(2,m)>=0 and rhat_(2,m)>=0.

The bound `|f_(1,m)(eta)|<=c_sigma|eta|^sigma` and
`integral E_l a|eta_s|^sigma ds=1` give the useful global estimate

    sup_(m,eta)|rhat_(1,m)(eta)|<=c_sigma/a=1/a_0.           (PM3.2)

These are necessary bounded Fourier responses, not a proof that the formal
stationary expansion sums to a nonnegative probability density.

## PM4. Fixed n and 1<sigma<2: the high-frequency sidebands have a local limit

Fix n,gamma,a and a compact interval of u values. Then

    rhat_(1,m)(plus/minus m+u)
       =-[Q(1)/(2a)]phi(u)+O(m^(1-sigma))                    (PM4.1)

uniformly on that interval as m tends to infinity.

Proof. Apply (PM3.1) with l=n and initial eta=plus/minus m+u, and change
time to s=tau/m^sigma. On each bounded tau interval,

    eta_(tau/m^sigma)=plus/minus m+u+O(tau m^(1-sigma)),
    |eta_(tau/m^sigma)|^sigma/m^sigma ->1,
    f_(1,m)(eta_(tau/m^sigma))/m^sigma
                           ->-[Q(1)/2]phi(u).

Choose a fixed s_0>0 small enough that |eta_s|>=m/2 on 0<=s<=s_0 for all
large m and all the chosen u. The scaled killing factor is at most
exp(-c tau) on this interval. Q is bounded, so this supplies an integrable
dominating function. The remainder after s_0 is exactly
`E_n(s_0;eta) rhat_(1,m)(eta_(s_0))`, bounded by C exp(-c m^sigma) using
(PM3.2). Dominated convergence gives the limit
`-(Q(1)/2)phi(u) integral_0^infinity exp(-a tau)dtau`.

For the stated remainder, phi is globally Lipschitz when sigma>1, Q is
globally Lipschitz, and uniformly up to s_0 m^sigma,

    |eta_(tau/m^sigma)-(plus/minus m+u)|<=C tau m^(1-sigma),
    |a integral_0^tau |eta_(r/m^sigma)/m|^sigma dr-a tau|
                                      <=C(tau/m+tau^2/m^sigma).

Combining these bounds with exp(-c tau), and bounding the opposite sideband
by exp(-c m^sigma), gives an integrated error O(m^(1-sigma)). This also
justifies uniformity in u on each fixed compact interval.

The OU drift moves the sideband by order m per unit time, while its killing
rate is order m^sigma. Their ratio is the crucial m^(1-sigma) tending to
zero here. This particular local limit is not asserted for sigma<=1.

## PM5. The second spatial marginal is positive but tends to zero

Let

    xi_s=(2n/gamma)(1-exp(-gamma s)),
    E(s)=exp[-a integral_0^s xi_u^sigma du].

For fixed n and 1<sigma<2,

    rhat_(2,m)(0)=C_n m^(sigma-2)+O(m^(-1)),                 (PM5.1)

where

    C_n=[kappa_sigma Q(1)/(2a)]
          integral_0^infinity E(s) xi_s^2 phi(xi_s)ds>0.     (PM5.2)

The coefficient is finite because xi_s tends to the strictly positive
constant 2n/gamma, making E eventually exponentially decaying. It is positive
because every factor is positive for s>0.

To prove (PM5.1), the entire second-mode characteristic stays in the fixed
compact interval [0,2n/gamma]. On that interval, (PM4.1) gives

    rhat_(1,m)(eta-m)+rhat_(1,m)(eta+m)
         =-[Q(1)/a]phi(eta)+O(m^(1-sigma)).

Also `Q_m(eta)=m^(sigma-2)kappa_sigma eta^2+O(m^(sigma-4))` uniformly
there. Substitution into f_(2,m) gives the limiting integrand in (PM5.2).
Its main error is `m^(sigma-2)O(m^(1-sigma))=O(m^(-1))`.
Integrating against the fixed E proves the assertion. The crude bound
`|f_(2,m)|/m^(sigma-2)<=C eta^2` from (PM3.2) independently supplies
domination.

For comparison, the first spatial marginal is exponentially small:

    |rhat_(1,m)(0)|
       <=C_n' m^(sigma-2) exp[-b(m-n/gamma)^sigma]            (PM5.3)

for m>n/gamma+1. Along its characteristic 0<=eta_s<=n/gamma, both shifted
baseline factors have the displayed exponential bound and Q_m is bounded
by C m^(sigma-2)eta_s^2. The remaining time integral is finite.

Thus pairing really produces a larger second spatial response than the
first, but its physical amplitude is
`2epsilon^2 C_n m^(sigma-2)+O(epsilon^2/m)`, not a nonvanishing order-epsilon^2
contrast as m tends to infinity with n fixed. The statement concerns the
second formal coefficient only, not an estimate uniform in the order of
the full epsilon expansion.

## PM6. The sequential large-n coefficient is of order 1/n

Put D=kappa_sigma Q(1)/(2a). Changing variable from s to xi in (PM5.2) gives

    C_n=D integral_0^(2n/gamma)
       [xi^2 phi(xi)/(2n-gamma xi)]
       exp[-a integral_0^xi z^sigma/(2n-gamma z)dz] dxi.

On xi<=n/gamma, dominated convergence after multiplication by n applies,
since n/(2n-gamma xi)<=1 and xi^2 phi(xi) is integrable. On the remaining
interval, factor out `exp[-b(n/gamma)^sigma]`. If E_n(xi) is the displayed
killing exponential, then

    E_n'(xi)=-a xi^sigma E_n(xi)/(2n-gamma xi).

Therefore the tail after multiplication by n is bounded by
`C n^(3-sigma) exp[-b(n/gamma)^sigma]`, which tends to zero. It follows that

    n C_n -> [kappa_sigma Q(1)/(4a)]
                      integral_0^infinity xi^2 exp(-b xi^sigma)dxi
            = kappa_sigma Q(1) Gamma(3/sigma)
                                     /(4a sigma b^(3/sigma)). (PM6.1)

This is a SEQUENTIAL asymptotic: first m tends to infinity with fixed n in
PM5, then n tends to infinity in its coefficient. The error constants in
PM5 have not been made uniform in n. Nothing here permits interchanging
the limits or substituting n of order m^(sigma+1) into PM5.

## PM7. Independent check of the free constant-baseline diagnostic

For gamma=0 and the nonintegrable baseline rho_0(v)=1, its Fourier transform
is 2pi delta_0. The first response is exactly

    rhat_(1,m)(eta)=-(pi m^sigma Q(1)/n)
      sum_(e=plus/minus 1) 1_(eta<=e m)
            exp[-(a/n) integral_eta^(e m) |z|^sigma dz].      (PM7.1)

Indeed solve `-n u'+a|eta|^sigma u=f` by integration toward positive eta,
with `f=-pi m^sigma Q(1)[delta_m+delta_(-m)]`.
For eta>0 in the second source only the term rhat_1(eta-m) propagating
toward +m survives; the other three delta branches lie behind that
one-sided characteristic. Hence

    rhat_(2,m)(0)=pi m^sigma Q(1)/(4n^2)
       integral_0^(2m) Q_m(eta)
        exp[-a eta^(sigma+1)/(2n(sigma+1))
             -(a/n) integral_(eta-m)^m |z|^sigma dz]deta.    (PM7.2)

This agrees with the parent's formula, including its factor 1/4 and sign.
Set eta=m u and h=m^(sigma+1)/n. Then it is

    [pi Q(1)/(4m)] h^2 integral_0^2 Q(u) exp[-a h H_sigma(u)]du,
    H_sigma(u)=u^(sigma+1)/(2(sigma+1))
                                      +integral_(u-1)^1 |z|^sigma dz.

H_sigma is continuous and strictly positive on [0,2], so its minimum is
positive. The function h^2 exp(-a h min H_sigma) is uniformly bounded.
Consequently `0<=rhat_(2,m)(0)<=C/m` uniformly in n>0, for every fixed
0<sigma<2. This is a distributional zero-velocity-frequency diagnostic
with a sigma-finite baseline, not the spatial marginal of a stationary
probability density. In particular it cannot replace the OU asymptotic
PM5, which is slower than 1/m when 1<sigma<2.

## PM8. Exact outcome and continuation point

The paired cosine algebra does not automatically survive the stationary
kinetic adjoint equation with its apparent order-epsilon^2 spatial contrast.
The shell multiplier vanishes quadratically at low velocity frequency,
and the transport resolvent must be paid. The fixed-n OU calculation gives
an explicit positive but vanishing response; the free diagnostic gives a
separate uniform 1/m bound without a probability baseline.

Remaining possibilities require a proved joint n,m limit, control of all
orders and positivity/normalization of an actual density, and removal of
the artificial confinement if a target-relevant construction is intended.
The parent's kinetic-resonance and global-tail probes address separate
parts of these obligations. None is discharged merely by multiplying two
oscillatory factors or by the formal presence of cos(2nx).
