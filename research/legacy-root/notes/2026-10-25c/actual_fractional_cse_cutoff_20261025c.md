# An actual BCK high-density cutoff estimate with fractional pressure

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: new auxiliary candidate; independent audit requested. This proves
a scale-dependent high-density estimate and a smoothed negative-regularity
bound in scalar kinetic dimension. It does not prove projected uniform
integrability or the exact target.

Dependencies: CFP5's regularized density-cutoff algebra; CSE1–2; the actual
LTB construction and its uniform full stable bounds; BCK; FDC3 and SVB3.
The same-law identification and changed exponent choices are proved here.

## AFC1. One actual law carries both estimates

Fix one LTB baseline parameter a in (0,1), and start its actual scalar
process from bounded position and velocity. Kill at the first common-clock
event q>1, before applying that mark. Let mu_t^a be its unconditional
surviving one-coordinate law, the BCK marginal used by CSE. Restrict
physical time to 0<=t<=1.

CSE2 supplies its original-marginal positive spread collision source,
uniformly in a, because every retained frozen tail map has the same
bi-Lipschitz constants. The killing rate Q_* is a fixed constant.

For the fractional pressure, use two INDEPENDENT full LTB copies with
independent clocks, and stop at the minimum of their first q>1 times and
the terminal time. LTB2 gives their full marginal kernels the stable bounds
lambda_tilde and 2Lambda, uniformly in a. FDC3/SVB3 therefore apply before
that stop and yield some structural

    p_0<beta<min(1,sigma),       p=1+beta,

and the uniform surviving-law pressure

    integral_0^1 integral dx m_l^2
                     E_(pi_l^2)|V-W|^p<=C_P.           (AFC1.1)

Here m_l,pi_l are the positive spatial smoothing of the SAME mu_t^a.
Indeed choose FDC's pair spatial kernel eta_l*eta_l, with the smooth even
eta_l from CFP1. Fubini identifies its pair integral exactly with AFC1.1.

FDC retains the stopping mark only in its auxiliary endpoint identity; its
beta-moment is uniformly paid because beta<sigma and the full LTB upper
stable bound is uniform. Its time integral before killing is precisely
the product of the two independent surviving BCK marginals. This does not
assert a full stable lower bound for the retained q<=1 kernel, does not
identify q-clock killing with physical-increment killing, and does not use
conditional common-clock pressure in place of the unconditional pressure.

The retained q<=1 Gaussian marks have uniformly bounded moments of every
order greater than sigma. The centered second/fourth-moment generator
estimates therefore give uniform velocity fourth moments on [0,1];
X_t=X_0+integral_0^t V_s ds also gives fourth position moments. Cauchy–Schwarz
pays the mixed moment E[(1+X_t^2)(1+V_t^2)]. These are the endpoint moment
hypotheses in CSE1, uniformly in a and l<=1.

## AFC2. Compatible exponents at every 0<sigma<2

Choose

    beta/(beta+2)<kappa<min{sigma/(beta+2), beta, 2/3}.  (AFC2.1)

The interval is nonempty: beta<sigma, beta/(beta+2)<beta, and beta<1 makes
its lower endpoint less than 1/3. In particular kappa<min(sigma,1), so the
CSE collision concavity and tail estimates apply; kappa<2/3 pays endpoints.

The former CSE restriction kappa<sigma/3 was its QUADRATIC-pressure density
coercivity condition. It is not used in the collision calculation or the
endpoint interpolation and is replaced below by the fractional-pressure
condition in AFC2.1. Choose N large enough for CSE2 with this kappa.

Define

    u=(1+kappa)/p<1,
    zeta=kappa+u,
    q=[p(1-kappa)+2(sigma-kappa)]/[p+sigma-kappa].

The two strict inequalities needed below are exactly

    zeta-1=[kappa(beta+2)-beta]/(1+beta)>0,
    q-1=[sigma-kappa(beta+2)]/[p+sigma-kappa]>0.   (AFC2.2)

All exponents and constants are structural, depending on the kernel
parameters through the available FDC beta and the chosen kappa,N.

## AFC3. Uniform regularized cutoff entropy and its transport cost

Fix l in (0,1], H>=1 and epsilon>0. Let

    F_H(m)=m^(1-kappa)chi(m/H),
    J_epsilon=E_(pi_l^N)[R_epsilon^kappa-epsilon^kappa],

with chi as in CFP5. Positive smoothing gives |partial_x f_l|<=l^(-1)f_l,
interpreted as a bound of velocity measures if necessary. CFP5.1 is an
exact regularized transport identity, so its absolute time integral is
bounded by

    (C/l) integral_(m_l>=H)
                  m_l^(1-kappa)E|V-W|^(1+kappa)dx dt.

Let D_p=E|V-W|^p. Jensen gives E|V-W|^(1+kappa)<=D_p^u. Thus the integrand
is (m_l^2D_p)^u m_l^(1-kappa-2u). Its mass exponent is negative, since
p<2 implies 2u>1+kappa. On m_l>=H, Holder and the space-time measure bound
|{m_l>=H}|<=1/H yield

    integral_(m_l>=H) m_l^(1-kappa)D_p^u
       <=H^(1-kappa-2u) C_P^u (1/H)^(1-u)
        =C_P^u H^(-zeta).

Consequently

    integral_0^1 |T integral F_H(m_l)J_epsilon dx|dt
                              <=C/[l H^zeta].          (AFC3.1)

No fractional pressure of the possibly inadmissible exponent 1+kappa is
assumed. This is the reason for the changed exponent interval AFC2.1.

## AFC4. Collision, approximation justification, and density coercivity

At fixed m_l the cutoff multiplier is nonnegative, so CSE2's concavity
transfer gives the original collision source

    c F_H(m_l) E R_epsilon^(kappa-sigma).

The omitted q>1 tail contributes at worst C F_H. Constant killing acts by
-Q_* m_lF_H'(m_l)J_epsilon, whose absolute value is bounded by
C m_l^(1-kappa)J_epsilon. CSE1 and AFC1 pay the endpoints and all these
errors, uniformly in l,H,epsilon,a. Combining with AFC3.1 gives

    integral F_H(m_l)E R_epsilon^(kappa-sigma)dx dt
                              <=C[1+1/(l H^zeta)].     (AFC4.1)

Here is the smooth/measure interface used in this assertion. For fixed
l,H,epsilon the cutoff vanishes at m_l<=H, so no singular division by a
small local mass occurs. Write the entropy as a deterministic factor
m_l^(1-kappa-N)chi(m_l/H) times an N-copy integral of P_epsilon against
the spatially smoothed marginal. The smoothed continuity equation makes
m_l absolutely continuous in physical time. Apply actual bounded-test
Dynkin, first with velocity and spatial localization, to the N-copy
numerator; use CSE's pointwise tangent comparison for its collision part.
The velocity-regularized kernel has bounded small-jump derivatives and
sublinear growth, and the retained moments pay the localization limits.
Spatial boundary fluxes vanish: on the cutoff support m_l>=1,
m_l^(1-kappa)<=m_l, and the flux is bounded by a global (1+kappa)-moment.
This proves the same identity/inequality for the actual smoothed measure
without assuming an a-uniform velocity-density derivative bound. One may
equivalently smooth velocity first and pass for each fixed epsilon; no
epsilon-dependent error is discarded before the displayed uniform bounds.

For each fixed l,H, let epsilon decrease to zero. Jensen and the finite-N
spread comparison give

    m_l^(1-kappa)E R^(kappa-sigma)
                 >=c_N m_l^(1-kappa)D_p^(-(sigma-kappa)/p).

Minimizing this positive term plus m_l^2D_p over D_p yields m_l^q with
the q in AFC2. On m_l>=2H, chi=1. Therefore

    integral_(m_l>=2H) m_l^q dx dt
                               <=C[1+1/(l H^zeta)].    (AFC4.2)

This holds uniformly for every actual LTB baseline parameter a. At
H=l^(-1/zeta), its high-density part has a uniform Lq bound. Since zeta>1,
this threshold grows strictly slower than the maximal mollification size
O(l^(-1)); the statement is nonvacuous.

## AFC5. Quantitative consequences and the unresolved true-density step

The low-density contribution is at most C H^(q-1) by total mass. Choosing
H=l^(-1/(q-1+zeta)) in AFC4.2 gives

    integral m_l^q dx dt<=C l^(-theta),
    theta=(q-1)/(q-1+zeta)<q-1.                  (AFC5.1)

In particular the actual projected spatial occupation of every interval
of radius l has the uniform bound

    integral_0^1 mu_t^a({|X-x_0|<l})dt<=C l^alpha,
    alpha=(q-1-theta)/q>0.                       (AFC5.2)

To verify it, eta_l>=c/l on |x|<=2l implies
m_l(t,x)>=c mu_t^a({|X-x_0|<l})/l for |x-x_0|<l. Integrate its qth power
in x and t, use AFC5.1, then Holder in time.

These are ball/Morrey and smoothed negative-regularity estimates. They do
not bound occupation of arbitrary small-Lebesgue-measure spatial sets:
large-dimension singular measures can obey such ball bounds. In particular
the growing cutoff in AFC4.2 cannot be sent to infinity and l to zero as
though it were a fixed-threshold uniform-integrability estimate. The exact
remaining step is an actual multiscale or persistence argument that upgrades
this cutoff control to the occupation modulus needed for the target.

## Source verification

The same-law check used these saved source blobs at the initial repository
commit d6bad21a0c0023af9102b8f5b9270936961c94df:

* linear_tail_baseline_bridge_20261025b.md:
  7aa3f460d998b45104addb522d2fe085391c19ee (LTB2 and LTB5–6).
* bounded_clock_killing_20261025b.md:
  8036772ec1bf841ae098536149058ddace8bae69 (BCK1 and BCK3).
* fractional_dispersion_core_transfer_20261025.md:
  4935fbb17dbd82daf7f7bf61d6c0ac31c3d2d4de (FDC3).
* sublinear_velocity_barrier_20261025.md:
  151c350cd656a8dbadee88bc50f1bc9d625b7c50 (SVB3).

Their complete contents were fetched and checked in this run. The present
actual cutoff argument and its weak density conclusion are new; their
independent audit must not be replaced by the older source audits.
