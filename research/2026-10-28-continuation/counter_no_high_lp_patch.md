# Actual kinetic laws with no high-Lp spatial density patch

Date: 2026-10-28. Author: /root/counterprobe.
Status: new quantitative auxiliary theorem; independent audit requested.
Scope: d=1, arbitrary fixed 0<sigma<2 and 0<lambda<Lambda.
This is NOT a counterexample to the saved classical Holder target, nor an
immutable-label construction. It addresses arbitrary actual predictable
stable kinetic laws. In particular the critical local-L2 premise of
rank_local_density_exclusion.md is NOT disproved here.

## HLP1. Precise conclusion and explicit finite threshold

There is a finite p_*=p_*(sigma,lambda,Lambda)>2 with the following property.
There exists one conservative actual law (X,V), on 0<=t<=1, such that:

* X_t=X_0+integral_0^t V_r dr; V is cadlag, purely discontinuous,
  has no continuous martingale part, and has zero symmetric-truncation drift.
* Its actual velocity jump compensator in a specified filtration is
  k_t(w)|w|^(-1-sigma)dw dt, with k predictable, even in w, and
  lambda<=k_t(w)<=Lambda.
* The initial phase point lies in one fixed compact set.
* The spatial occupation has a density rho(t,x), and
  rho belongs to L^q((0,1) times R) for every 1<=q<2.
* For every finite p>p_* and EVERY nonempty open rectangle
  O contained in (0,1) times (-1,1), integral_O rho^p=+infinity.

The law is chosen ONCE for all p>p_*. HLP6 selects a common spatial
cell subsequence by mass, so the construction does not depend on p.

Define
    a=(lambda+Lambda)/2, e=(Lambda-lambda)/2, r=e/a,
    c_sigma=integral_R (1-cos w)|w|^(-1-sigma)dw,
    Q(z)=integral_(1<|w|<2) (1-cos(zw))|w|^(-1-sigma)dw,
    C_0=2 integral_(1<|w|<2)|w|^(-1-sigma)dw,
    C_2=(1/2) integral_(1<|w|<2)w^2|w|^(-1-sigma)dw.

Choose an integer M>=3 large enough that
    D_M=C_0 M^(-sigma)/(1-M^(-sigma))
       +C_2 M^(-(2-sigma))/(1-M^(-(2-sigma)))
          <= Q(1)(1-r)/4.
Set
    m=e Q(1)(1-r)/(4 a c_sigma),
    theta=m/(2-m), gamma=m^2/64,
    p_*=1+log(M)/gamma.                              (HLP1.1)
All constants are positive and finite. Since 0<m<=1/16, this explicit
threshold is large. No conclusion is obtained for p close to 2.

The assertions remain valid in the natural filtration by predictable
projection of the compensator. We do not claim a state-Markov
coefficient, a shared initial law for two branches, an immutable tag,
or realization by a sharp sequence of classical PDE solutions.

## HLP2. Geometric shells give uniform stationary Fourier bias

Put n_j=M^j. On the circle of period 2pi, use real increments and
    k_N(y,w)=a+e sum_(j=1)^N
                  cos(n_j y) 1_(1/n_j<|w|<2/n_j).

The shells are disjoint, so k_N is even and lies between lambda and
Lambda. Each finite generator has an actual conservative Feller process:
take a state-independent Levy baseline whose multiplier is a outside
the finite union of active shells and lambda inside that union. Add
on shell j the nonnegative multiplier e[1+cos(n_j y)]. This correction
has finite total jump rate and is continuous in y, so ordinary marked
Poisson interlacing constructs the required Feller process.
On the compact circle an invariant probability exists by time averaging.
Reflection y -> -y commutes with the generator; averaging an invariant
probability with its reflection gives an invariant mu_N with real
Fourier coefficients m_N(k)=integral cos(ky)dmu_N.

Stationarity on exp(iky), and evenness in the jump increment, give
    a c_sigma |k|^sigma m_N(k)
      +(e/2) sum_(j=1)^N Q_(n_j)(k)
                 [m_N(k+n_j)+m_N(k-n_j)]=0,          (HLP2.1)
where
    Q_n(k)=n^sigma Q(k/n)
      <=min(C_0 n^sigma,C_2 k^2 n^(sigma-2)).

For nonzero integer k, disjointness of the shells gives
sum_j Q_(n_j)(k)<=c_sigma |k|^sigma. Since |m_N(l)|<=1,
    |m_N(k)|<=r.                                    (HLP2.2)
For j<=N set k=n_j. The same-index summand is
    (e/2)n_j^sigma Q(1)[1+m_N(2n_j)].
The sum of the absolute values of all OTHER summands is at most
    e sum_(i!=j) Q_(n_i)(n_j) <= e n_j^sigma D_M.
Because m_N(2n_j)>=-r, (HLP2.1) implies
    m_N(n_j)<=-e Q(1)(1-r)/(4a c_sigma)=-m.          (HLP2.3)

Choose a weakly convergent subsequence mu_N -> mu. Then
    integral -cos(n_j y)dmu >=m for every j.         (HLP2.4)

This mu is the stationary circle marginal of an ACTUAL real-increment
process with coefficient
    k_infinity(y,w)=a+e sum_(j>=1)
                     cos(n_j y)1_(1/n_j<|w|<2/n_j). (HLP2.5)
Here no same-Haar reset or carrier gluing is needed. For completeness,
start the finite real-line lifts at representatives of mu_N in [-pi,pi].
Their real jump marks have the uniform stable bound. Large-jump counts
and compensated small-jump second moments give compact containment and
Aldous tightness on every fixed horizon. The smooth-test estimate
    ||(L_infinity-L_N)phi||_infinity
       <=C ||phi''||_infinity sum_(j>N)n_j^(sigma-2) ->0
holds for smooth compactly supported real phi. The finite generators
of such phi are continuous, and the limit is continuous by this uniform
convergence. Martingale identities pass to a path-law subsequence.
The small-jump second-moment bound tends to zero as the cutoff tends to
zero, excluding an extra Brownian part; symmetry gives zero drift.
No fixed-time jumps occur by the same stable characteristic bounds.
Projection modulo 2pi therefore preserves its stationary marginal mu
at every deterministic time. Initial real positions remain bounded.
This is the same actual-lift argument as KES2 in
../2026-10-28-window/entropy_approximation_kinetic_endpoint_segregation.md,
here with the explicit geometric sequence and without its reset step.

## HLP3. Positive stationary mass on exponentially small neighborhoods

Let H be normalized Haar measure on the circle, and put
    psi_j(y)=-cos(n_j y),
    S_N(y)=N^(-1)sum_(j=1)^N psi_j(y),
    E_N={S_N>=m/2}.
Since -1<=S_N<=1 and integral S_N dmu>=m,
    mu(E_N)>=theta=m/(2-m).                         (HLP3.1)

The frequencies n_j=M^j are dissociated for coefficients in {-1,0,1}.
Indeed a largest term strictly exceeds the sum of all smaller terms
when M>=3. Hence
    integral product_(j=1)^N(1+b psi_j)dH=1
for every real b: in the finite exponential expansion only the constant
choice contributes to the integral.

For |z|<=1 and 0<=u<=1/2, the Taylor remainder gives
    exp(uz)<=1+uz+u^2
           =(1+u^2)(1+[u/(1+u^2)]z).
All factors on the right are positive. Multiplying, integrating, and
using dissociation shows
    integral exp(u sum_j psi_j)dH <=exp(u^2 N).
Markov's inequality at u=m/8 yields
    H{S_N>=m/4}<=exp(-m^2 N/64)=exp(-gamma N).        (HLP3.2)

Since sum_(j<=N)n_j<=2n_N,
    Lip(S_N)<=2n_N/N.
Set ell_N=m/(8n_N). The circle ell_N-neighborhood E_N^(ell_N)
is contained in {S_N>=m/4}, because the possible variation is at most
m/(4N). Consequently
    |E_N^(ell_N)|<=2pi exp(-gamma N)                 (HLP3.3)
in one period. In any fixed bounded real interval, its periodic lift
has measure at most a constant times exp(-gamma N).
In particular mu has a positive singular component, though full
singularity is not needed in the kinetic argument.

## HLP4. A focal lift with smooth spatial densities off the focus

Fix any T in (0,1). Let Y be the real process of HLP2 on operational
time [0,A_T], A_T=T^(1+sigma)/(1+sigma), independent of a random V_0
having one fixed smooth probability density g supported in [-1,1].
For t<T set
    c(t)=T-t, tau(t)=integral_0^t c(r)^sigma dr,
    V_t=V_0+integral_0^t c(r)^(-1)dY_(tau(r)),
    X_t=Y_(tau(t))-c(t)V_t.                          (HLP4.1)

The stochastic integral uses the standard symmetric truncation and
the actual real jump marks. Deterministic change of variables gives
    dX_t=V_t dt,
    k_t(w)=k_infinity(X_t+c(t)V_(t-),c(t)w),         (HLP4.2)
so its actual jump density retains lambda and Lambda. The drift
correction in changing the truncation is an integrable odd function,
hence zero. This covers sigma<=1 as well as sigma>1.

The stable upper bound gives, for every beta in (0,min(1,sigma)),
    E sup_(0<=t<T)|V_t|^beta <=C_beta.              (HLP4.3)
One proof splits jumps at radius R>=1: the expected number above R
is at most C R^(-sigma), and the probability that the compensated
jumps below R have supremum exceeding R is at most C R^(-sigma)
by their second moment. Integrate the resulting tail estimate.
The same estimates on terminal short intervals show that the martingale
has a finite cadlag extension V_T, using L2 convergence of jumps at most
one and the finite number of jumps larger than one. Hence
    X_T=Y_(A_T).
This is precisely the terminal-extension argument in KES3--4.
After T continue V by adding an independent constant-a stable process.
The initial phase support and the bound (HLP4.3) on the entire interval
[0,1] are uniform in T.

For t<T, write X_t=B_t-(T-t)V_0 with B_t independent of V_0.
For t>T, write X_t=B'_t+(t-T)V_0, again with B'_t independent of V_0.
Thus the spatial law has a jointly measurable density p_T(t,x) off T,
and
    ||p_T(t,.)||_infinity <=||g||_infinity/|t-T|.     (HLP4.4)
Defining the density arbitrarily at t=T gives the spatial occupation
density, because a single time has zero Lebesgue measure.

For 1<=q<2,
    integral_0^1 integral_R p_T(t,x)^q dx dt
      <= 2 ||g||_infinity^(q-1)/(2-q),              (HLP4.5)
uniformly in T. At q=1 the sharper value is 1.

## HLP5. High-p blowup in every left neighborhood of one focus

The initial X_0 is bounded uniformly in T and the velocity bound yields
a uniform beta moment for X_T. Choose a fixed R large enough that
    P(|X_T|>R)<=theta/4
for all T. Since X_T mod 2pi has marginal mu, (HLP3.1) holds at X_T.

By X_T-X_t=integral_t^T V_r dr and (HLP4.3),
    P(|X_T-X_t|>ell_N)
       <=C_beta ((T-t)/ell_N)^beta.
Choose kappa>0 small enough to make C_beta kappa^beta<=theta/4.
For t<T and 0<T-t<=kappa ell_N, the law of X_t gives mass at least
theta/2 to the deterministic set
    F_N=( [periodic lift of E_N] intersect [-R,R])^(ell_N).
For all N, F_N lies in K=[-R-1,R+1], after enlarging R if necessary,
and (HLP3.3) gives
    |F_N|<=C_R exp(-gamma N).                       (HLP5.1)

On the time slab
    J_N(T)=[T-kappa ell_N,T-kappa ell_N/2]
contained in (0,T) for large N, Holder's inequality yields, for p>1,
    integral_K p_T(t,x)^p dx
       >=(theta/2)^p |F_N|^(1-p)
       >=c_p exp(gamma(p-1)N).
Consequently
    integral_(J_N(T) times K) p_T^p
       >=c'_p exp((gamma(p-1)-log M)N).             (HLP5.2)
For every p>p_* this tends to infinity. In particular the p-energy is
infinite on (T-delta,T) times K for every delta>0.

## HLP6. Localizing the blowup without choosing p

To place blowup in any prescribed nonempty spatial interval U inside
(-1,1), partition K into finitely many disjoint intervals K_1,...,K_L
of length less than half the length of U. Put
    m_(N,l)(t)=integral_(F_N intersect K_l) p_T(t,x)dx.
For t in J_N(T), sum_l m_(N,l)(t)>=theta/2.
After integration in time, at least one index l=l_N satisfies
    integral_(J_N(T)) m_(N,l)(t)dt
           >=theta |J_N(T)|/(2L).
An infinite subsequence N_k has the SAME l=l_*.

On that subsequence, spacetime Holder on
J_N(T) times (F_N intersect K_l*) gives
    integral_(J_N(T) times K_l*) p_T^p
      >= [theta |J_N(T)|/(2L)]^p
             [|J_N(T)| |F_N intersect K_l*|]^(1-p)
      >=c_(p,L) |J_N(T)| exp(gamma(p-1)N).           (HLP6.1)
This tends to infinity simultaneously for every p>p_*.
The selected cell and subsequence depend only on the mass inequality,
not on p.

Translate the whole kinetic law in space so that K_l* lies in U.
This preserves the coefficient bounds and every density estimate.
Since K is fixed and U is inside (-1,1), the translations can all be
chosen uniformly bounded. Therefore the family of initial phase
supports remains in one compact set. For every open time interval I
containing T, the translated density has infinite p-energy on I times U
for every p>p_*.

## HLP7. A single actual law with no open high-p patch

Enumerate all rational open rectangles I_j times U_j with closure
inside (0,1) times (-1,1). Choose a T_j in I_j and the translated
component law from HLP6. Choose a random initial index J with positive
probabilities w_j=2^(-j), and, conditional on J=j, run that component.
Use the filtration including J and the component construction.

This is one actual kinetic law. Conditional on J, its compensator
is k^(J)_t(w)|w|^(-1-sigma)dw dt. The multiplier is predictable in this
filtration, even, and lies between lambda and Lambda. Mixture neither
creates a continuous martingale component nor changes the zero
symmetric-truncation drift. Initial phase support is uniformly compact.
Predictable projection gives the same conclusions if the initial hidden
index is removed from the observed filtration; no state-only dependence
is asserted.

Its spatial occupation density is
    rho(t,x)=sum_j w_j p_j(t,x).
Convexity and (HLP4.5) give the asserted global L^q bound for every q<2.
For p>p_*,
    rho^p>=w_j^p p_j^p,
so its p-energy is infinite on each rational rectangle I_j times U_j.
Every nonempty open rectangle in the stated region contains one of
these, proving HLP1 simultaneously for all p>p_*.

## HLP8. What this does and does not obstruct

The example excludes a universal argument that every actual predictable
stable kinetic law has some spatial occupation patch with arbitrarily
high Lp integrability, or that global subcritical Lq bounds automatically
bootstrap to such a patch. It is already one-dimensional, with compact
initial support and exact stable bounds at every time.

The proof DOES NOT exclude an L2 patch, a dual-density patch, or a patch
with a fixed exponent 2+epsilon when 2+epsilon<=p_*. It therefore leaves
the precise RLD bottleneck open. Nor does it furnish a common coefficient
and two immutable tags, an original classical failure sequence, or the
sharp spatial profile and temporal martingale identities required by the
saved target. Its countable mixture has many chosen endpoint foci; these
are not a label that can be read from X at almost every time.

The geometric shell list is deliberately different from the superlacunary
fixed-mask setting of counter_sparse_focal_refinement_limit.md. Here
r_j/r_(j+1)=M is fixed, so that theorem's eventual one-shell-per-annulus
estimate for every annulus fails. No contradiction with SDF is involved.

