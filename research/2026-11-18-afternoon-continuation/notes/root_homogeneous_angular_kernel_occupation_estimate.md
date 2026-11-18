# HAO30 — A Gaussian amplitude cascade for homogeneous angular stable kernels

Date: 2026-11-18. **CHECKED restricted-class theorem.**
Version 3 makes the pure-jump, zero-drift convention explicit and records
the recovered AHE/AWH precedence. Version 2 (blob
`1ea2739e3064b519b0eebe5ff54d780806b3b267`) added the moment-free
weak-chain-rule details below. The mathematical estimates (2)--(18) are
unchanged in both revisions. Three separate agents reconstructed version
1 (blob `0cb62d1a2a6a0c079fcea5fadec94d11fc82d9a1`) and found no gap:
SC-HAO30-A1 `c68ea545825407fd904e2f0e9c8b33a9217c6c9b`,
FE-HAO30-A1 `a526d5f015ca033bc5e0982604ee6aec52f1a927`, and
the communication audit `d784e19ede76506a6a8596913c6940d22a74500a`.
These are mathematical reviews, not formal verification.
This is a restricted-class occupation theorem. It is NOT the repository's
unrestricted target: the coefficient below is independent of jump radius.

The proof was developed by /root after checking the local conditional-
matrix/amplitude argument of Hao–Zhang, arXiv:2609.15534v1, Section 2.1.
That paper does not supply the nonlocal theorem here. The nonlocal
comparable-density estimate, finite Gaussian bridge, and discrete
amplitude cascade below are proved explicitly.

The repository already contained AHE, `research/2026-10-28-continuation/
row_angular_hilbert_remainder_entropy.md`, blob
`bb5dd8a68045c68edd1230d1c2add19aca887eea`, with audit
`3cb462fbc1216085e84b1124bf59507840214851`. It proves an angular/Hilbert
occupation estimate in L log L with a finite initial fractional moment,
and also permits a weighted-square radial remainder. AWH, blob
`0b64fc679584db026487d014aca8e9a77b1a8181`, with whole-chain audit
`594d54a21e0ccaf56b9eae7f1e95897979a083b9`, supplies the associated
proper-class Holder theorem. The new quantitative conclusion here is
L^gamma occupation for some gamma>1 without ANY initial moment. This
is not a first angular-occupation or first angular-Holder claim.

## 1. Statement and conventions

Fix d>=1, 0<sigma<2 and 0<lambda<=Lambda. Let (X_t,V_t) be a kinetic
martingale solution, with X_t=X_0+integral_0^t V_s ds, whose velocity
jump compensator is

  a_t(omega) |w|^(-d-sigma) dw dt,    omega=w/|w|,

where a_t(omega) is predictable, even in omega and satisfies
lambda<=a_t(omega)<=Lambda. There is no continuous velocity martingale
part and no velocity drift, in the usual symmetric principal-value/
truncation convention. Dependence on the
entire preceding history is allowed. In particular this includes
arbitrary Borel a(t,x,v,omega) with these bounds. Initial law is any
probability law.

Then there exist gamma>1 and C<infinity, depending only on
(d,sigma,lambda,Lambda), such that the phase occupation measure has a
density and

  integral_0^T integral rho_t(z)^gamma dz dt
      <= C T^[1-D(gamma-1)],
  D=d(1+2/sigma),    D(gamma-1)<1.                     (1)

Consequently, with gamma'=gamma/(gamma-1),

  E integral_0^T |f(t,X_t,V_t)| dt
      <= C^[1/gamma] T^[1/gamma-D(1-1/gamma)] ||f||_{L^{gamma'}}.

The same statement holds for probability-valued weak forward solutions
with the displayed homogeneous angular rows, whenever their kinetic
weak equation is defined. The proof uses that weak equation only.
The scalar-rate case a_t(omega)=a_t is the simplest instance.

Write L_sigma for the translation-invariant full stable generator

  L_sigma f(v)=(1/2) integral delta_w^2 f(v) |w|^(-d-sigma) dw.

Every mark is retained. Constants denoted C may change but depend only
on the displayed fixed structural data, and are uniform for
1<gamma<=gamma_max:=3/2 until gamma is chosen near one.

For a positive density p define

  E_gamma(p)=integral p^gamma,
  I_sigma,D(p)=-gamma integral p^(gamma-1) L_sigma,D p,
  I_2,D(p)=gamma(gamma-1) integral p^(gamma-2)|D^T grad p|^2.

Here L_sigma,D uses shifts D w and P_u^D=exp(u D D^T:nabla^2)
is the Gaussian semigroup in those directions. The scalar and directional
stable operators have their standard positive heat-subordination
representations. Their normalization constants are absorbed into C.

## 2. Native energy: only comparable density endpoints need a row debit

For u,v>0 and A,B in [lambda,Lambda], put

  D_gamma(u,v)=(u^(gamma-1)-v^(gamma-1))(u-v).

There is a structural C such that

  (u^(gamma-1)-v^(gamma-1))(Au-Bv)
   >= (lambda/2)D_gamma(u,v)
        -C(gamma-1) min(u,v)^gamma (A-B)^2.             (2)

Proof. If u/v or v/u exceeds R=2Lambda/lambda, the two weighted
density differences have the same sign, and the first term on the
right is already a lower bound. Otherwise u and v are comparable
by R. Set m=(u+v)/2 and write

  Au-Bv=((A+B)/2)(u-v)+m(A-B).

The divided difference of x^(gamma-1) is
(gamma-1) integral_0^1 (tu+(1-t)v)^(gamma-2) dt.
Young's inequality absorbs half the first positive square. On the
comparable region, the remaining coefficient times m^2 is bounded by
C min(u,v)^gamma, uniformly in gamma. This proves (2).

After symmetric integration, (2) gives a scalar-row native entropy
bound of the form

  gamma integral p^(gamma-1) L_sigma(Ap)
    <= -(lambda/2) I_sigma(p)+C(gamma-1) J_gamma(p,A),  (3)

where

  J_gamma(p,A)=integral dz integral nu(dw)
        min(p(z),p(z+w))^gamma |A(z+w)-A(z)|^2.

For angular rows, apply exactly the same inequality separately on
each ray and then integrate over the sphere. The coercive part remains
lambda/2 times the full isotropic stable energy. No receiver density
ratio outside the comparable region is charged to J_gamma.

## 3. A bounded-row perspective and an exact Gaussian bridge

Set

  V_gamma(p,q)=q^2/p^(2-gamma),    q=Ap,
  mathcal V_gamma(p,q)=integral V_gamma(p,q).

This is jointly convex for 1<gamma<2. Its Bregman divergence, based at
(v,Bv) and evaluated at (u,Au), satisfies

  B_V((u,Au),(v,Bv)) >= c u^gamma (A-B)^2,             (4)

with c>0 uniform for gamma in (1,3/2] and A,B in [lambda,Lambda].

Here is a direct global verification. Put t=v/u and r=A/B. Division
of the Bregman divergence by u^gamma B^2 gives

  r^2-(2r+gamma-2)t^(gamma-1)+(gamma-1)t^gamma.

Its infimum over t>0 is

  r^2-[(2r+gamma-2)/gamma]_+^gamma.                   (5)

For positive bracket, concavity of z^(gamma/2) and its tangent at one
show that (5) is positive except at r=1. Its quotient by (r-1)^2
has the positive limit (2-gamma)/gamma at r=1. On the compact ratio
interval [lambda/Lambda,Lambda/lambda] this quotient has a positive
lower bound, uniform up to gamma=1 by the displayed limiting formula.
If the bracket is nonpositive, (5)=r^2 and the same compactness bound
applies. This proves (4).

Let P_u be Gaussian convolution in one or more fixed directions.
For p>0, q=Ap, define p_u=P_u p, q_u=P_u q, A_u=q_u/p_u.
The ratio A_u stays in [lambda,Lambda]. Jensen's identity and (4) give

  mathcal V(p,q)-mathcal V(p_u,q_u)
   >= c integral dy integral G_u(y-x) p(x)^gamma
                           |A(x)-A_u(y)|^2 dx.        (6)

All these integrals are on each fixed perpendicular fiber when the
Gaussian has lower rank. They can then be integrated over the remaining
coordinates.

Use the EXACT bridge identity
G_{2u}(x-x')=integral G_u(y-x)G_u(y-x')dy and

  |A(x)-A(x')|^2
    <=2|A(x)-A_u(y)|^2+2|A(x')-A_u(y)|^2.

Bounding min(p(x),p(x'))^gamma by the corresponding endpoint p^gamma
in each term, the other Gaussian integrates to one. Therefore

  integral dx dx' G_{2u}(x-x') min(p(x),p(x'))^gamma
                         |A(x)-A(x')|^2
    <= C[mathcal V(p,q)-mathcal V(P_u p,P_u q)].        (7)

This is valid for every u>0. There is no Gaussian likelihood-ratio
estimate, no rare-receiver loss, and no missing large-mark term.

Heat subordination now turns (7) into

  J_gamma(p,A)
   <= C integral_0^infinity u^(-1-sigma/2)
       [mathcal V(p,q)-mathcal V(P_u p,P_u q)] du.     (8)

In the angular case use one-dimensional Gaussian convolution along
the same ray as the corresponding row A_omega. That row is fixed
throughout its radius integral. This is the exact place where
homogeneity in the jump radius is required.

## 4. A smaller Gaussian amplitude pays the actual Gaussian copy

For 1<gamma<=2, the function (p,b)->p^(gamma-2)|b|^2 is jointly convex.
Consequently I_2,D decreases under any Gaussian convolution commuting
with the derivatives. Convexity of E_gamma and heat subordination give

  I_sigma,D(f)
   >= c_sigma integral_0^infinity u^(-1-sigma/2)
                      [E_gamma(f)-E_gamma(P_u^D f)]du.

For any t>0 the entropy difference in brackets is at least
min(u,t) I_2,D(P_t^D f), by this Fisher monotonicity. The explicit
integral of u^(-1-sigma/2)min(u,t) is a positive constant times
t^(1-sigma/2). Hence

  I_2,D(P_t^D f) <= C_sigma t^(sigma/2-1) I_sigma,D(f). (9)

Let a=2/sigma>1, D_r=(rI,I)^T, M_r(x,v)=(x+rv,v), and

  Gamma_r=integral_0^r u^(a-1)D_u D_u^T du.

Use G_{theta Gamma_r} with covariance 2theta Gamma_r. Direct inversion
gives

  D_r^T Gamma_r^(-1)D_r=2(a+1)r^(-a) I.

Thus theta Gamma_r can be decomposed into theta Gamma_r/2, a positive
multiple t D_rD_r^T with t=c_sigma theta r^a, and a positive remainder.
Apply (9) to the half-amplitude convolution and then contract I_2,D
under the remainder. Since a sigma/2=1, the result is

  theta r^(a-1) I_2,D_r(mu*G_{theta Gamma_r})
       <= C_copy theta^(sigma/2)
                     I_sigma,D_r(mu*G_{theta Gamma_r/2}). (10)

This compares different actual Gaussian amplitudes. A same-amplitude
Bernstein inequality is not being asserted.

## 5. Actual kinetic current and a summable amplitude cascade

At physical time t and observation age r define the probability density

  p_{t,r}^theta(y)=integral G_{theta Gamma_r}(y-M_r z)mu_t(dz).

For each angular row let q_{t,r,omega}^theta be the same convolution
of the conditional coefficient measure E[a_t(omega)1_{Z_t in dz}].
Its ratio to p lies in [lambda,Lambda]. Along a fixed terminal horizon
S=t+r, free transport cancels EXACTLY. The native shift is D_r w and
the Gaussian covariance derivative is -theta r^(a-1)D_rD_r^T.
Equations (3), (8) and the entropy chain rule therefore give

  d_t E_gamma(p_{t,S-t}^theta)
   <= -(lambda/2) I_sigma,D_r(p^theta)
        +theta r^(a-1) I_2,D_r(p^theta)
        +C(gamma-1) times the angular/radial perspective debit. (11)

Choose theta_0>0 structurally small, theta_n=2^(-n)theta_0, and

  w_0=1,    w_{n+1}=B theta_n^(sigma/2) w_n,
  B=4C_copy/lambda.

Take B theta_0^(sigma/2)<=1/2. Explicitly

  w_n=(B theta_0^(sigma/2))^n
                      2^[-sigma n(n-1)/4].

The weights decrease faster than every fixed exponential in n. By
(10), all positive copy terms in the weighted sum of (11) are absorbed
by at most lambda/4 of the next amplitude's native energy. Thus

  d_t sum_n w_n E_gamma(p^theta_n)
       <= C(gamma-1) sum_n w_n times its perspective debit. (12)

At every fixed positive fine age these sums and their differentiated
terms converge absolutely. For example Gaussian L-infinity bounds and
the L1 bounds on its second and stable derivatives give only fixed
polynomial growth in theta_n^(-1); the displayed weights dominate it.
Equivalently one may first regularize the initial law and use finite
sums, retaining the last native term before passing to the absolutely
convergent infinite cascade. No positive copy at the last amplitude is
silently discarded.

## 6. The entire perspective debit telescopes in observation age

At FIXED physical time transform observations back by M_r. This has
determinant one. The native pair of measures is now fixed, and its
Gaussian covariance is theta Sigma_r, where

  Sigma_r=M_r^(-1)Gamma_r M_r^(-T)
   =[[2r^(a+2)/(a(a+1)(a+2)), -r^(a+1)/(a(a+1))],
     [-r^(a+1)/(a(a+1)), r^a/a]] tensor I_d.           (13)

For a>1, Sigma'_r is positive definite. More strongly there is
c_a>0 such that r Sigma'_r >= c_a Sigma_r for all r>0. This follows
by conjugating both sides with diag(rI,I) and checking the fixed
positive two-by-two matrices. Their derivative determinant is
positive exactly when a>1. Hence

  Sigma_{Lr} >= L^(c_a) Sigma_r,    L>=1.              (14)

The actual ray direction in these coordinates is (0,omega), and its
Gaussian leverage is bounded by C_sigma/(theta r^a). Gaussian
monotonicity of the jointly convex perspective in (8) therefore bounds
each ray's debit by

  C theta^(-sigma/2) r^(-1)
    integral_0^infinity u^(-1-sigma/2)
       [V_{t,omega}(theta Sigma_r)
         -V_{t,omega}((1+u)theta Sigma_r)]du.          (15)

Here V_{t,omega} is the integrated perspective of the SAME fixed
coefficient measure at physical time t, for every age and every u.

Put L(u)=(1+u)^(1/c_a). By (14), the bracket in (15) is at most
V_{t,omega}(theta Sigma_r)-V_{t,omega}(theta Sigma_{L(u)r}).
For epsilon<R, its integral dr/r is consequently at most

  log L(u) V_{t,omega}(theta Sigma_epsilon).

Tonelli applies to these nonnegative quantities. Also

  integral_0^infinity u^(-1-sigma/2)log L(u)du<infinity,

since the logarithm is O(u) at zero and O(log u) at infinity. It follows
that the COMPLETE angular and radius debit, integrated over any age
interval [epsilon,R], is at most

  C theta^(-sigma/2) Lambda^2
                 E_gamma(mu_t*G_{theta Sigma_epsilon}). (16)

The sphere has finite measure, so integration of the angular potentials
costs only a structural constant. Arbitrary radius-dependent rows would
give different coefficient measures inside the radius integral in (8),
and would not permit this telescope.

## 7. Fine-face absorption and the density limit

Integrate (12) from physical time 0 to S-epsilon, and then over
S in [epsilon,T]. Fubini and r=S-t give

  F_epsilon <= C_epsilon
    +C(gamma-1) integral_0^(T-epsilon)
       sum_n w_n theta_n^(-sigma/2)
           E_gamma(mu_t*G_{theta_n Sigma_epsilon}) dt, (17)

where

  F_epsilon=integral_0^(T-epsilon)
       sum_n w_n E_gamma(mu_t*G_{theta_n Sigma_epsilon})dt,

and C_epsilon is the analogous coarse-initial-face integral with
mu_0 and age S in [epsilon,T].

Gaussian pointwise domination in phase dimension 2d gives

  mu_t*G_{theta_n Sigma_epsilon}
        <=2^(nd) mu_t*G_{theta_0 Sigma_epsilon}.

The super-exponential weights imply, uniformly for 1<gamma<=3/2,

  sum_n w_n theta_n^(-sigma/2)2^(nd gamma) <= C_*<infinity.

Since w_0=1, the last integral in (17) is bounded by C_*F_epsilon.
Choose gamma>1 sufficiently close to one so that
C C_*(gamma-1)<=1/2 and D(gamma-1)<1.

For ANY initial probability law, the Gaussian maximum and its unit
mass imply

  E_gamma(mu_0*G_{theta_n Sigma_S})
       <= C theta_n^[-d(gamma-1)] S^[-D(gamma-1)].

Its weighted sum is finite, and the S integral is finite down to zero.
Thus (17) proves the uniform estimate

  F_epsilon <= C T^[1-D(gamma-1)].                   (18)

In particular the theta_0 term is uniformly bounded. The covariances
theta_0 Sigma_epsilon tend to zero. Testing against compact continuous
functions in (t,z), applying Holder to that one term, and passing to
the approximate-identity limit shows that dt mu_t(dz) defines a bounded
functional on L^{gamma'}. Its density belongs to L^gamma with (1).
Disintegration then gives the asserted phase density for almost every
physical time. This proves the restricted theorem.

## 8. Scope and remaining target obligation

The proof uses no phase regularity of the coefficients and no uniqueness
of the martingale problem. It keeps the original radius-homogeneous
rows and works with their actual conditional coefficient measures.
Every small and large stable mark is included through exact subordination.

The unrestricted target permits independent radial oscillations of
the row. The same coefficient feature is then unavailable in (8)--(16).
Inherited full-phase occupation counterexamples also prohibit simply
claiming (1) for that full class. The separate HMC30 proof, blob
`184e39a61669320a86be09b4da6d97b60743d16f`, supplies the local
exit/hitting, class-preserving selector, and nonlocal exterior-tail
steps for the proper-class classical Holder deduction. They are not
silently included in the occupation calculation itself.

The independent audits specifically reconstructed (4)--(8), the true
Gaussian-copy coefficient in (10), the infinite-cascade limit in
(12), the covariance direction/order in (13)--(15), and the identical
fine-face measures on both sides of (17).

## 9. Weak chain rule and convergence without initial moments

Here are the analytic details used above. They also specify what is meant
by applying the argument to a probability-valued weak forward solution.
Fix a finite horizon T, a fine age epsilon>0, and an amplitude theta>0.
All constants in this section may depend on epsilon and T; they grow at
most as fixed powers of theta^(-1), uniformly for 1<gamma<=3/2.

Along a terminal horizon S, test the weak equation with

  phi_{t,y}(z)=G_{theta Gamma_{S-t}}(y-M_{S-t}z).

The derivative of M_{S-t} cancels v dot grad_x BEFORE taking any
expectation or absolute value. Thus no integral of |v| against the
initial law is needed. To justify this test from compactly supported
weak tests, multiply by a smooth cutoff chi_R(M_{S-t}z). Its material
derivative has the same exact cancellation. As R increases, the
cutoff tests and their remaining Gaussian and paired jump derivatives
converge uniformly on each positive-fine-age horizon. Gaussian tails,
the stable upper bound, and splitting marks into |w|<=1 and |w|>1
give domination. Ordinary stochastic localization gives the same
identity for a martingale solution. The argument therefore uses only
the conservative kinetic weak equation with its actual bounded
coefficient measures.

The native contribution to the horizon derivative of p is a sphere
integral of directional stable derivatives of q_omega; the other
contribution is the Gaussian-copy second derivative. Since
lambda mu_t<=q_{t,omega}<=Lambda mu_t before convolution, the L1
norms of these derivatives are bounded by the corresponding L1
derivative norms of the Gaussian. They are finite, uniform in the
probability law, and polynomial in theta^(-1). Hence the horizon
density is absolutely continuous with values in L1 on t<=S-epsilon.
Its L-infinity norm is bounded by the Gaussian maximum. The map
u -> u^gamma has bounded first derivative on that common bounded
interval, so the L1 chain rule justifies the entropy derivative in
(11), including its integration in physical time.

The nonnegative copy energy is finite independently of that chain rule.
For a Gaussian mixture, conditional Jensen for its actual score gives

  integral p |D^T grad log p|^2
       <= Gaussian score second moment in direction D.

Consequently

  integral p^(gamma-2)|D^T grad p|^2
       <= ||p||_infinity^(gamma-1)
                           integral p |D^T grad log p|^2.

No latent phase moments occur. Likewise

  I_sigma,D(p)
       <= gamma ||p||_infinity^(gamma-1) ||L_sigma,D p||_1.

These bounds justify the absolutely convergent weighted derivative,
native-energy, and copy sums at positive fine age. Nonnegative
perspective debits may be passed through all sums by Tonelli; their
age-integrated finiteness follows from (16). More explicitly, perform
the entropy calculation with the first N+1 amplitudes, retain the
last copy, and let N tend to infinity. Its integrated magnitude is
bounded by a fixed exponential in N times w_N, and therefore tends
to zero. The whole positive native remainder may then be discarded.
This proves (12) without a hidden boundary term at infinite amplitude.

Finally, the functionals against compact continuous time-phase tests
converge to dt mu_t because the covariance theta_0 Sigma_epsilon
tends to zero and the omitted time interval has length epsilon.
The uniform bound (18) gives a bounded positive functional on
L^{gamma'} by density. Its representing L^gamma function is the
occupation density. This establishes the limiting assertion for
arbitrary initial probability laws, including singular laws with no
finite moments.
