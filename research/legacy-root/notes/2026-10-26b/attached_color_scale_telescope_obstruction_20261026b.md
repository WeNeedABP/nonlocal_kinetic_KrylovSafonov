# A fixed prestate color still defeats a current-location scale telescope

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: auxiliary written proof, self-checked; separate review requested.

HCF pays true-solution-color replacement in the Hessian and diffusion
currents. It does not make the CURRENT location prior fixed across q.
The following calculation shows that this distinction remains substantive
even for a binary color fixed at the prestate, linear Gaussian tail maps,
and scalar-amplitude stable kernels. A scale-diagonal frozen-prestate
current grows like log(1/d), while the copied Gaussian insertion has a
uniform fixed-prior bound. Actual physical-time evolution remains essential.

Read sources: FCE `finite_clock_colored_entropy_balance_20261026.md`
(87305722832578d82b6424218b79195bf85bb924), AVI
`amplitude_averaged_vertical_injection_20261026.md`
(700c1ccc00840737c4e2656852ab6e8de2bd6772), HCF
`full_clock_hessian_color_freezing_20261026b.md`
(c46df761cc32250de463f1af658eb5b6fb5b251c), and CJV
`current_jump_variance_scale_obstruction_20261026.md`
(a426105d5c2071d284d06d7a4bd8ff769e96628a).
Unlike CJV's current coefficient label, the label below is fixed at the
prestate and is the literal instantaneous solution-observable color.

## ACS1. One fixed label/prior at each spatial separation

Fix 0<sigma<2, alpha=sigma/2, 0<pi<1, and 0<c_0<c_1. For d>0,
put mass 1-pi at z_0=(-d,0) with label L=0 and mass pi at z_1=(d,0)
with label L=1. Choose one smooth [0,1]-valued function g, constant
outside a compact interval, with g(-1)=0 and g(1)=1. Set

    f_d(y,v)=g(y/d),
    c_d(y)=c_0+(c_1-c_0)g(y/d),
    T_(y,v,q)(b)=c_d(y)b.

The full Gaussian-clock mixture is the actual kernel
k_sigma c_d(y)^sigma |w|^(-1-sigma), with fixed ellipticity constants
independent of d. The prestate label is exactly f_d(z_i). During every
frozen current interpolation its TRUE terminal-martingale color equals
this attached label, since physical y is fixed and f_d has no velocity
dependence. Thus every SCB/HCF color-replacement error is ZERO here.

Let C_h be the independent copied stable covariance from FCE2, and
fix 0<a_0<a_1<c_0^2/2. All posterior second moments below include the
same binary prior, current independent Brownian mark, and independent
Gaussian observation. Write

    R_start(d;q,h,a)
       =E[(E[L | (Y,0)+N_(2a(C_h+qE_v))])^2],

    R_end(d;q,h,a)
       =E[(E[L | (Y,c_L B_q)+N_(2a C_h)])^2],

    I(d;q,h,a)=R_end-R_start.                                (ACS1.1)

Here c_L=c_0 or c_1, and Y=-d or d. By SIC3's exact identity, I is
precisely the s-integral of the combined PASSIVE current

    -2 integral p E[kappa-a|O]|partial_v E[L|O]|^2
       +2 integral p Cov(kappa,L|O) partial_vv E[L|O],          (ACS1.2)

where kappa=c_L^2/2 and the current location is
(Y,c_L B_s). The martingale-color current and disclosure color changes
are zero. Thus the issue is not an unpaid color replacement.

## ACS2. A positive normalized current at unresolved spatial separation

For u in [1,2] consider the normalized current q=1, h=u, spatial
separation r>=0, and average I(r;1,u,a) over u, da/a and the copied
clock. Denote the result by J(r).

The r=0 object is a limiting latent mixture used only in this continuity
argument: it is not asserted to be one admissible deterministic-coefficient
state with two different kernel values. Every constructed d>0 prior has
distinct phase points and an ordinary single-valued smooth coefficient.

At r=0, the starting observation is independent of L, so its posterior
second moment is pi^2. At the endpoint the two conditional observation
laws are centered Gaussians with covariances

    2a C_u+c_0^2 E_v,       2a C_u+c_1^2 E_v.

They differ for every positive copied covariance and every a. For an
explicit detector take psi(O)=cos(O_v). Its two conditional means are

    exp(-a (C_u)_vv-c_i^2/2),   i=0,1,

which are unequal. Conditional Cauchy--Schwarz implies

    Var(E[L|O]) >= Cov(L,psi(O))^2/Var(psi(O)) >0.

The denominator is positive; alternatively the bound with denominator
one already proves strict positivity because |psi|<=1. Therefore

    J(0)>0.                                                   (ACS2.1)

Also J is continuous at zero. For fixed copied covariance, the two
joint label/observation Gaussian densities are continuous in total
variation under their translated means. For nonnegative subdensities
a,b the map b^2/(a+b) has both partial derivatives bounded in absolute
value by one. Hence its integral, the binary posterior second moment,
is Lipschitz in the sum of the two L1 density distances. This proves
pointwise continuity, and 0<=R<=1 permits bounded convergence over
u,a and the copied covariance. Choose fixed r_*>0 and j_*>0 such that

    J(r)>=j_* for 0<=r<=r_*.                                  (ACS2.2)

All constants in this paragraph are independent of d and q.

## ACS3. Exact kinetic scaling gives the logarithmic lower bound

The copied covariance has the single-h scaling law

    C_(q^alpha u) =_law q D_(q^alpha) C_u D_(q^alpha),
    D_b=diag(b,1).

Rescale the observation by the invertible diagonal matrix

    diag(q^(-(alpha+1/2)),q^(-1/2)).

Conditional expectations and their second moments are unchanged by an
invertible observation map. Brownian scaling then gives

    E_copy I(d;q,q^alpha u,a)
         =E_copy I(d/q^(alpha+1/2);1,u,a).                    (ACS3.1)

Only one-h marginal laws are used; no false joint self-similarity in h
is asserted. Put p=alpha+1/2=(1+sigma)/2 and
q_d=(d/r_*)^(1/p). For 0<d<r_* and q_d<=q<=1, (ACS2.2) applies.
Since dh=q^alpha du, the full stable current measure satisfies

    nu(dq) dh = c_alpha (dq/q) du

on the scale-diagonal band q^alpha<=h<=2q^alpha. Consequently

    E_copy integral_(q_d)^1 nu(dq)
       integral_(q^alpha)^(2q^alpha) dh
       integral_(a_0)^(a_1) I(d;q,h,a) da/a
       >= c_alpha j_* log(1/q_d)
       = (c_alpha j_*/p) log(r_*/d).                         (ACS3.2)

This band lies in 0<q<=1, 0<h<=2. Thus an arbitrarily large current
charge arises solely from microscopic current sizes as d decreases.
It uses one fixed prestate label and one fixed pre-prior for every d;
only the current location changes across q,s.

## ACS4. Compensating Gaussian insertion does not pay this frozen band

Let

    D(d;q,h,a)
      =R(P_d,L;a C_h)-R(P_d,L;a(C_h+qE_v))>=0

be the ordinary copied vertical-insertion loss at the unchanged pre-prior.
AVI1 applies to this SAME fixed pre-prior and label and gives

    E_copy integral_0^infinity nu(dq) integral_0^infinity dh
       integral_(a_0)^(a_1) D(d;q,h,a)da/a
                          <=C Var(L)=C pi(1-pi),             (ACS4.1)

uniformly in d. Since D>=0, subtracting its restriction to the band in
(ACS3.2) leaves the lower bound

    band integral of [I-D] >=c log(r_*/d)-C.                  (ACS4.2)

But I-D is exactly

    R_end(d;q,h,a)-R(P_d,L;a C_h),

the coarse posterior change across the actual frozen velocity jump,
with the unchanged prestate color attached. Thus ordinary compensated
Gaussian insertion cannot give a uniform nonnegative/absolute frozen-
prestate bound for these bands. The same conclusion holds for the
positive part, because its integral dominates the signed band integral.

## ACS5. Scope: the physical-time cancellation is still available

This is a frozen-prestate scale calculation, not a complete actual-time
counterexample and not a bound on the signed full (q,h) rectangle.
There may be negative contributions outside the selected band, and the
actual pre-prior evolves with physical time. Neither is discarded in a
full FCE balance. The mathematical conclusion is specifically that a
uniform per-preprior estimate of these positive scale-band currents by
only bounded label variance, copied insertion, and the HCF color error
is false.

The instantaneous observable f_d has Gamma=0 but the stationary source
would be -v g'(y/d)/d, which is not uniformly bounded as d decreases.
It is nevertheless the r=0 slice of the actual transported color
F_d(r,y,v)=g((y-rv)/d), whose full stable source and energy satisfy
|h|+Gamma<=C(r/d)^sigma. This observation supplies no uniform persistence
interval: precisely the physical duration and entropy edges are missing.
The scalar-amplitude family is already in a proper subclass with positive
regularity results, so this calculation cannot refute the target.

HCF remains valid and useful: it removes the current-color error from
the actual Hessian and diffusion terms. ACS shows that a fixed prestate
color alone does not restore FPV's fixed CURRENT-prior telescope. A
successful next step must exploit actual physical-time evolution or a
cancellation of signed scale bands while retaining their current priors.
