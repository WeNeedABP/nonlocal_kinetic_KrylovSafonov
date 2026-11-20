# Physical-time regularisation of an original completed-clock current

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **CST34**, version 2.
Status: complete auxiliary clock-current estimate, author reconstructed;
independent review requested. No unrestricted Aleksandrov or Hölder theorem.

This is a singular-clock extension of the source-current part of kinetic
regularisation. It applies directly to the original arithmetic-height bridge
current. Its L2 density output hides the future clock and uses one common
terminal-time test. Section 8 gives a separate integrated total-variation
estimate for bounded tests which MAY retain all source and clock labels.

## 1. Original clock, actual source measure, and reference observation

Let `a=sigma/2 in (0,1)` and let S be the original exogenous isotropic stable
variance subordinator, with Lévy measure

    nu_a(dQ)=c_a Q^(-1-a)dQ.

A physical clock atom `(s,Q)` is completed by its original continuous Stein
bridge, parameterized by variance amount `eta in [0,Q]`. Physical transport
time is constant on that bridge. Its original matrix is uniformly bounded
and elliptic; it is not replaced by the Gaussian reference below.

At every source bridge point let `mu_(s,Q,eta)` be the actual source-parent
measure on the current phase z and any latent history, and let j be its
vector current per unit variance amount. More precisely, first disintegrate
the actual law over its original Poisson clock; mu is the conditional
positive source measure given that clock and the indicated current bridge
point. Its expectation below is still over the ORIGINAL clock law.
Require its conditional mass, including any declared source-side weight,
to be at most M for every fixed clock, source atom and eta. Assume

    E_J=E sum_(s,Q in S; s<T) integral_0^Q
                        integral |j|^2 dmu_(s,Q,eta) deta < infinity. (C1)

The source is the original incoming/current source. For the native application
its current target height is measurable from that incoming/current bridge;
no future-conditioned source compensator is asserted. The source identity
and the positive budget paying (C1) must be established on the original law
before invoking this analytic theorem. True source-box exits use their actual
receiving values.

Set `D_r=(r I,I)^T`, `Theta_r(x,v)=(x+rv,v)`, and use the strictly future
clock after s to define the ACTUAL covariance matrix

    Gamma_(s,r)=integral_(s,s+r] D_(s+r-u)D_(s+r-u)^T dS_u.         (C2)

The atom at s is excluded. At a source point eta in its current bridge, the
remaining reference variance is `zeta=Q-eta`. For a fixed b>0 use the common
Gaussian reference observation with actual covariance

    Sigma_(s,Q,eta,r)=b[Gamma_(s,r)+zeta D_rD_r^T].                (C3)

Thus b here multiplies ACTUAL covariance. If the repository's heat-matrix
convention uses actual covariance 2b times the bracket, replace b here by 2b.
All statements retain this explicit normalization.

Let gamma_Sigma be the centred Gaussian probability density of covariance
Sigma. Define the ANNEALED signed density candidate

    C_b(t,y)=-E sum_(s,Q in S; s<t) integral_0^Q integral
          j dot grad_(D_(t-s))
            gamma_(Sigma_(s,Q,eta,t-s))(y-Theta_(t-s)z)
          dmu_(s,Q,eta)(z) deta.                                (C4)

The minus sign corresponds to a source `-div_v(j mu)`; it has no effect on
the estimates. Begin with finite clock annuli and a positive lag buffer.
The proof below gives convergence in the asserted norms.

The source carrier in (C1) is **operational diffusion amount** `deta`, summed
over original clock atoms. The output carrier in (C4) is ordinary **physical
time** `dt`. Confusing those two measures would invalidate the theorem.

## 2. Deterministic-clock functional and exact Gaussian leverage

For a fixed clock path and r>0 with Gamma>0, put

    ell_(s,r)=||D_r^T Gamma_(s,r)^(-1)D_r||.

The isotropic scalar clock makes `D_r^T Gamma^(-1)D_r=ell I`.
Woodbury therefore gives the exact source-direction leverage

    ||D_r^T Sigma^(-1)D_r||
                    = b^(-1) ell/(1+zeta ell).                   (C5)

Consequently the Gaussian source derivative has L1 norm at most

    C_d b^(-1/2) sqrt(ell/(1+zeta ell)).                          (C6)

For a deterministic time test f(t)>=0 define

    B_(S,b)(f)=sum_(s,Q;s<T) integral_0^Q
       [integral_0^(T-s) b^(-1/2)
          sqrt(ell_(s,r)/(1+(Q-eta)ell_(s,r))) f(s+r)dr]^2 deta.  (C7)

This is the precise fixed-clock functional that a dual current estimate
requires. It can be infinite on a general deterministic singular clock.
Two-window controllability makes individual Gramians invertible but does
not by itself give a uniform bound on (C7). We prove an averaged bound for
the genuine stable clock, not an unqualified deterministic-clock estimate.

## 3. Palm integration removes the current-atom endpoint singularity

For every nonnegative measurable F, Tonelli gives the exact identity

    integral nu_a(dQ) integral_0^Q F(Q-eta)deta
       = (c_a/a) integral_0^infinity zeta^(-a) F(zeta)dzeta.       (C8)

Indeed the tail of the original Lévy measure is
`integral_(Q>=zeta)nu_a(dQ)=(c_a/a)zeta^(-a)`. This includes all small
and large current atoms. No finite first moment of S_T is used.

For any ell>0,

    integral_0^infinity zeta^(-a) ell/(1+zeta ell)dzeta
       = B(1-a,a) ell^a.                                       (C9)

Both endpoints are integrable since 0<a<1. The inverse-current-amplitude
singularity has been integrated on its correct complete source carrier.

The future covariance has kinetic scaling. With

    A_r=diag(r^(1+1/sigma)I,r^(1/sigma)I),

its law is `Gamma_(s,r)=A_r Gamma_hat A_r^T`, where Gamma_hat has the
time-one future-clock law, and

    ell_(s,r)=r^(-2/sigma)L_hat=r^(-1/a)L_hat.                    (C10)

Every positive inverse-Gramian moment is finite. To check this, use two
separated physical-time intervals in (0,1). For every vector (xi,eta),
the sum of the infima of `|(1-u)xi+eta|^2` over those two intervals is
at least c(|xi|^2+|eta|^2). Thus Gamma_hat is bounded below by a fixed
multiple of the smaller of their two stable increments. If a positive
stable random variable Z has Laplace transform `exp(-c lambda^a)`, then

    E Z^(-q)=Gamma(q/a)/(a Gamma(q)c^(q/a)),  q>0.                (C11)

This follows from the Gamma integral. It pays all inverse moments used
below, including products with determinant powers.

In particular

    E ell_(s,r)^a = C/r.                                       (C12)

The expectation is over the STRICT future clock; its law is unchanged by
the Palm insertion of the current atom. Source features have not been
declared independent of that clock. Only the bare Gaussian bound after
the source Cauchy--Schwarz step uses (C8)--(C12).

## 4. Physical-time L2 estimate without an operational-time moment

For two physical lags r,r'>0, apply Cauchy--Schwarz to the joint measure
of the same future clock and zeta. Equations (C9)--(C12) give

    E integral_0^infinity zeta^(-a)
       sqrt(ell_r/(1+zeta ell_r))
       sqrt(ell_r'/(1+zeta ell_r')) dzeta
             <= C/(sqrt(r r')).                                (C13)

The two future Gramians are correlated; no independence between them is
needed. Campbell/Palm for the original clock and (C8) now prove

    E B_(S,b)(f)
       <= C b^(-1) integral_0^T
                  [integral_0^(T-s) r^(-1/2)f(s+r)dr]^2 ds
       <= C b^(-1) T ||f||_(L2(0,T))^2.                         (C14)

The last step is ordinary Young convolution with the reversed physical
age kernel `1_(0<r<T)r^(-1/2)`, whose L1 norm is 2sqrt(T).

To use (C14), pair (C4) with one deterministic common-terminal test Phi(t,y)
and put f(t)=||Phi(t,.)||_infinity. Cauchy--Schwarz on the FULL original
source measure first gives the factors sqrt(E_J) and the square root of
the source-parent-weighted version of (C7). The latter is at most
`sqrt(M E B_(S,b)(f))`, because the Gaussian derivative norm is uniform
in the original source position and the conditional parent mass is <=M.
Thus

    ||C_b||_(L2(0,T;L1(phase)))
                    <= C b^(-1/2) sqrt(M E_J T).                 (C15)

This derivation never factors a posterior-weighted source compensator
through a future-clock conditional expectation. All such dependence
remains in the first Cauchy--Schwarz factor. The second factor has only
the bare clock after a genuine pointwise mass bound.

Energy tails in (C1) give convergence as clock annuli enlarge. For the
removed lag interval (0,epsilon), replace T by epsilon in the convolution
norm in (C14), obtaining a factor sqrt(epsilon). This proves the stated
L2_t L1 density limit, not merely a bounded distribution.

## 5. Spatial and velocity translation gains

Let `K_x=||E_x^T Gamma^(-1)E_x||`. The mixed Gaussian derivative estimate is

    ||Delta_h^x grad_(D_r) gamma_Sigma||_1
       <= C b^(-1/2) sqrt(ell/(1+zeta ell))
                        min(1, |h|b^(-1/2)sqrt(K_x)).           (C16)

Indeed the first-derivative norm gives the bound without h, and the
mixed derivative is at most the product of the two inverse-covariance
lengths. Since Sigma>=b Gamma, its spatial inverse length is at most
b^(-1/2)sqrt(K_x). This proves the displayed minimum, without dropping
the current remaining variance in the FIRST leverage factor.

Scaling gives `K_x=r^(-2-2/sigma)X_hat`, and (C11) gives
`E[L_hat^a X_hat]<infinity`. After (C8)--(C9), the squared derivative
bound therefore satisfies

    <= C b^(-1) r^(-1)
                       min(1, |h|^2 b^(-1)r^(-2-2/sigma)).      (C17)

The cross-lag Cauchy--Schwarz step replaces the age kernel in (C14) by

    b^(-1/2) r^(-1/2)
                   min(1,|h|b^(-1/2)r^(-1-1/sigma)).

Its L1 norm proves

    ||Delta_h^x C_b||_(L2_t L1_phase)
      <= C b^(-1/2) sqrt(M E_J)
          min(T^(1/2), (|h|/sqrt(b))^[sigma/(2(1+sigma))]).       (C18)

Similarly `K_v=r^(-2/sigma)V_hat` gives

    ||Delta_h^v C_b||_(L2_t L1_phase)
      <= C b^(-1/2) sqrt(M E_J)
                         min(T^(1/2),(|h|/sqrt(b))^(sigma/2)).   (C19)

These are again the weak kinetic exponents s/(1+2s) and s. The b
dependence remains explicit; a small Gaussian amplitude is not free.

## 6. Integrability and spatial projection

For `beta_p=1-1/p` and phase dimension m=2d, Gaussian derivative norms give

    ||grad_(D_r) gamma_Sigma||_p
      <= C_p b^(-m beta_p/2-1/2)
             (det Gamma)^(-beta_p/2)
                         sqrt(ell/(1+zeta ell)).                (C20)

We used det Sigma>=b^m det Gamma; retaining its favourable determinant
update would only improve the bound. The future-clock square moment of
(C20), integrated by (C8), has order

    C_p b^(-m beta_p-1) r^(-2Q beta_p-1),
    Q=d(1+2/sigma).                                             (C21)

All determinant/inverse-Gramian moments are paid by (C11). The same
physical-time dual convolution now proves, for `1<=p<2Q/(2Q-1)`,

    ||C_b||_(L2_t Lp_phase)
      <= C_p b^(-d(1-1/p)-1/2) sqrt(M E_J)
                            T^(1/2-Q(1-1/p)).                  (C22)

For projected spatial output, use the scalar covariance
`J_(s,r)=integral_(s,s+r](s+r-u)^2dS_u` times I and source direction
rI. Its inverse source leverage is `r^2/J_(s,r)`; (C8)--(C13) apply
unchanged. Replace Q by `Q_X=d(1+1/sigma)` and m by d in (C20)--(C22).
The spatial translation estimate (C18) remains valid.

## 7. Exact arithmetic-height source payment

For the original current-height bridge let `U>=1`, `F(U)=U^(-p0)`, p0>0,
and let A be its original uniformly elliptic matrix. The actual bounded
arithmetic-height martingale need not be Markov or differentiable.
Per unit variance amount, write its continuous cross bracket with the
original velocity bridge V as

    d<U,V>^c=A h deta,       d<V>^c=A deta.

Kunita--Watanabe projection gives
`d<U>^c >= |h|_A^2 deta`. The weak product rule therefore gives the
continuous current and a nonnegative convexity-birth measure with

    J_lat=p_lat F'(U) A h,
    B_lat >= (1/2)p_lat F''(U)|h|_A^2.

Here p_lat denotes the actual latent measure; it need not be a Lebesgue
density. Equality holds for the displayed birth in the smooth Markov
case h=grad U. Orthogonal continuous bracket and revelation jumps add
nonnegative scalar convexity birth. They do not increase this current.

Choose the actual source-parent measure `dmu=F(U)p_lat dz` and vector
`j=(F'/F)A h` (read `p_lat dz` as the latent measure when singular).
Its mass is bounded by the original unweighted mass, also conditionally
on the fixed clock, because 0<F(U)<=1.
Using `A^2<=Lambda A` and `F'^2/(F F'')=p0/(p0+1)`,

    integral |j|^2 dmu
       <= 2 Lambda [p0/(p0+1)] integral B_lat.                  (C23)

Thus the ORIGINAL unweighted transformed-height birth pays E_J, including
the complete current bridge and all original variance marks. The native
finite entrance and physical signed generator/source cancellation remain
their own exact identities; (C23) does not replace them.

A bounded source-side weight can be included in both mu and (C23), provided
the conditional mass bound M remains true. An unbounded output-posterior
weight is not automatically a source-side weight. One may instead use the
unweighted original source to apply this theorem to bounded terminal tests;
the finite-k overlap's first variations are bounded, whereas Hellinger's
unbounded tests need a separate truncation/tail argument.

More generally a nonnegative PASSIVE weight W on the original source
and an extra label y0 can be included if
`integral W dmu dy0 <= M_W` conditionally on each complete clock/current
bridge point. Replace E_J by
`E sum integral W |j|^2 dmu dy0 deta`. The output keeps y0 as an
unchanged label and the Gaussian derivative acts on a separate receiving
coordinate y. This is a genuine source disintegration. A posterior
weight T(y) inside the SAME receiving Gaussian cannot be reclassified
as that passive y0-weight merely because its output integral is finite.

## 8. Bounded tagged-rectangle tests may retain the entire clock

The restrictions needed for the L2_t density conclusion must not be
overstated. There is a separate useful total-variation estimate which
retains every source, history and future-clock tag.

For finite source annuli and a positive lag buffer define the signed
measure mathcal C on `(clock,s,Q,eta,source history,r,y)` by the integrand
in (C4), retaining those labels and putting `t=s+r`. Thus its y-density
before integrating the labels is

    -j dot grad_(D_r) gamma_Sigma(y-Theta_r z),

with the original positive measure `dP dmu deta dr` and original clock
atom sum. Tests may depend measurably on ALL the displayed labels.
For any such test Psi with the deterministic bound

    |Psi(clock,s,Q,eta,history,r,y)| <= F(s,r),

where F>=0, source Cauchy--Schwarz and the proof of (C13) give

    |<mathcal C,Psi>|
      <= C b^(-1/2) sqrt(M E_J)
          {integral_0^T [integral_0^(T-s)
                         r^(-1/2)F(s,r)dr]^2 ds}^(1/2).       (C27)

This uses no independence of Psi and the future clock: the deterministic
pointwise envelope is taken BEFORE the bare-clock expectation. It also
does not factor a weighted source budget. All dependence of j, its
source-side weight and the original source law remains in E_J.

In particular F=1 proves the fully tagged estimate

    ||mathcal C||_TV <= C b^(-1/2) T sqrt(M E_J).                (C28)

If source times occupy an interval of length L and allowed lags are at
most H, the right side is `C b^(-1/2)sqrt(M E_J L H)`.
The finite-annulus measures converge in total variation by energy tails.
Hence arbitrary bounded, clock-revealed, source-specific first variations
may be paired with this COMPLETE integrated current. This is stronger
than an annealed scalar pairing, but is only L1 in the full rectangle;
it is not a uniform fibrewise clock estimate or a revealed-clock L2_t
density estimate.

The mixed Gaussian proof also retains all tags. Translating only y gives

    ||Delta_h^x mathcal C||_TV
      <= C b^(-1/2) sqrt(M E_J T)
          min(T^(1/2),(|h|/sqrt(b))^[sigma/(2(1+sigma))]),       (C29)

and similarly in v with exponent sigma/2. The translation does not move
the source clock, atom, variance location or history. Thus (C29) does
not identify different source laws or replace a signed current by an
absolute coefficient difference.

The exact age weight matters. For example F(s,r)=r^(-1/2) makes
the displayed inner integral logarithmically divergent at r=0.
Neither (C27) nor this calculation claims that such a singularly weighted
rectangle is controlled. A source/lag-dependent test of unbounded height
also requires an actual envelope or separate integrability argument;
the Hellinger first variations cannot be treated as bounded.

## 9. What this regularises, and what it does not

1. The source current is paid on the original current-height law; its
   Gaussian future is an explicitly declared observation/reference, not a
   replacement physical coefficient. All original current marks and their
   remaining-variance endpoints occur in (C8).
2. The L2_t Lp output norm is ANNEALED: clocks are averaged before the Lp
   norm and before selecting Phi(t,y). No fibrewise clock L2 estimate is
   inferred. Bounded revealed-clock tests ARE covered separately by the
   integrated total-variation estimate (C27)--(C29).
3. One common terminal physical time t=s+r labels the test. Sources s are
   summed with their signs before testing in the L2 density theorem.
   Independently varying rectangle posteriors T_i(s,r,y) cannot be
   substituted for Phi(t,y) there; bounded versions can use (C27).
4. The estimate concerns the precise signed divergence current. The
   original matrix-density action, incoming heat/frame, true physical and
   exterior faces, and a strict common-component comparison remain.
5. Generic full phase-adjoint density cannot be inferred from operational
   ellipticity and a two-window Gramian alone; the preserved phase-singular
   examples are consistent with every estimate here.

The concrete continuation is a common-terminal, clock-hidden dual overlap
functional whose actual height-current term is (C4). Its bounded test could
then use (C18), while its original matrix/source/physical faces must be
derived afresh. CST34 supplies a new exact analytic input to that task; it
does not assert that the existing clock-revealed rectangle already has it.
