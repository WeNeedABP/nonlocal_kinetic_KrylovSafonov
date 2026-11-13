# Rotating thinnings preserve a usable fine face at the critical short age

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: **ROT**, version 1.
Status: proved auxiliary moving-prior fine estimate; independent audit requested.
The source and scale derivative current remains an open obligation.

The common Poisson coupling can be chosen more efficiently than nested
uniform thinning. Each fixed scale keeps EXACTLY the same actual SAC
channel, but one physical mark then affects a uniformly bounded length
of logarithmic scales. This permits

h_z=exp(-z)/(1+z),

one logarithmic factor shorter than the critical age, with a fine budget
of order log Z/loglog Z. That growth is still smaller than the reciprocal
amplification available at the coefficient-one GAC endpoint.

## 1. Same physical law and new joint coupling only

Use MCS v1 97c7fe17997ca77370752b28ca7d6184cc2b39a2 and its unchanged
full natural baseline, original observed first birth S, immutable I,
common deterministic Poisson core k0(w)dw, and independent uniform
auxiliary mark u in (0,1). The physical process does not use u.

Keep the SAC scales and their exact thinning probabilities

l_z=exp(-z/sigma), kappa_z=c_* exp(z),
p_z(w)=kappa_z Gamma_(l_z)(w)/k0(w), z>=0.             (ROT1)

MCS proves, with a=(d+sigma)/sigma>1 and b(w)>=0,

0<=p_z(w)<=P exp[-a|z-b(w)|], 0<P<=1.                (ROT2)

All large receiving marks remain. Now label a core mark as belonging
to scale z when

m_z(w,u)=1_{ {z+u} <= p_z(w)},                        (ROT3)

where {r}=r-floor(r) is the fractional part. This is a jointly Borel
overlapping marking.

For each FIXED z, {z+u} is uniform on (0,1), so the retained physical
jump density is exactly kappa_z Gamma_(l_z)(w)dw. Its joint law with
the physical path and tag is the SAME individual-scale law as SAC:
only the dependence between labels at different scales has changed.
Consequently all individual-scale native bounds, including LCT,
remain available. When an original-even completion is needed, its
companion branch is assigned for that individual scale as in MCS's
audited interface. Scale rates are never added into the generator.

## 2. A uniform bound for the scale length of each mark

For fixed w,u and each integer k>=0, the map z -> {z+u} traverses
the unit circle once on [k,k+1]. Hence

int_k^(k+1) m_z(w,u)dz <=sup_(k<=z<=k+1) p_z(w).

The exponential envelope ROT2 therefore gives

int_0^infinity m_z(w,u)dz
 <=P sum_(k>=0) exp[-a dist(b(w),[k,k+1])]
 <=B0,                                                  (ROT4)

where, for example, B0=P[1+2/(1-exp(-a))] is sufficient.
This bound holds for EVERY w,u, not merely on average in u.
It is the advantage of ROT3 over the nested marking u<=p_z.

## 3. Actual short-age weights and their Poisson jump bound

Choose

tau_z=exp(-z), h_z=exp(-z)/(1+z),
kappa_z h_z=c_* /(1+z).                                (ROT5)

Let L_z(c) be the actual seeded recent weight formed from ROT3's
retained events after the genuine first birth S:

L_z(c)=exp(-c/h_z)
 +(kappa_z h_z)^(-1)
     sum_(S<R<=S+c, scale-z marked)
                exp[-(S+c-R)/h_z].                    (ROT6)

Every event retains its true future under the unchanged full law.
The later source timestamp is not revealed.

For fixed z and c, Poisson calculation gives

E[L_z(c)|first-source data]=1,
Var L_z(c)
 =[1-exp(-2c/h_z)]/(2 kappa_z h_z)
 <=C(1+z).                                            (ROT7)

Define A_Z(c)=int_0^Z L_z(c)dz. Its deterministic seed is at most Z,
and its Poisson integrand for one past core mark of age r is

W_Z(r,w,u)
 =c_*^(-1)int_0^Z
      (1+z) exp[-r exp(z)(1+z)] m_z(w,u)dz.             (ROT8)

By ROT4,

0<=W_Z(r,w,u)<=B(1+Z), B=B0/c_*.                       (ROT9)

Moreover E A_Z(c)=Z exactly. In particular the integral of W_Z against
the core's time/mark intensity is at most Z. This first-moment identity
also proves that all these nonnegative Poisson integrals are finite
almost surely for every fixed Z,c.

## 4. All-parameter exponential bound and Poisson upper tail

For every theta>=0, convexity on [0,B] gives

exp(theta x)-1<=x [exp(theta B)-1]/B.

The exact Poisson exponential formula and ROT9 thus imply

log E exp[theta A_Z(c)/(1+Z)]
 <=theta+[exp(theta B)-1]/B.                            (ROT10)

The estimate holds for EVERY theta>=0, uniformly in Z,c and conditionally
on first-source data. Finite truncations followed by monotone convergence
justify it on the infinite-activity core. No independence between scale
counts is used.

Optimizing Chernoff in theta (take theta of order log r for large r)
gives structural constants c,C>0 such that

P(A_Z(c)/(1+Z)>r | first-source data)
 <=C exp[-c r log(e+r)], r>=0.                         (ROT11)

For example, theta=B^{-1}log(r/2) at large r produces this bound after
adjusting constants on the bounded r range. The stronger-than-exponential
tail here is a consequence of the bounded single-mark scale length.

## 5. A finite-range pathwise envelope, including correlated thresholds

Fix M>=2. Let n_j=2^j, 0<=j<=J=ceil(log_2 M), and put

R_(c,M,K)=max_(0<=j<=J) (A_(n_j)(c)-K n_j)_+.

For 1<=Z<=M choose the next dyadic n_j. Monotonicity of A_Z gives

A_Z(c)<=2K Z+R_(c,M,K).                               (ROT12)

For n>=1, A_n/n<=2A_n/(1+n). Integrating ROT11 therefore yields,
for K above a structural constant,

E(A_n-Kn)_+ <=C n exp[-c1 K log(e+K)].

Since sum_j n_j<=4M,

E R_(c,M,K)<=C M exp[-c1 K log(e+K)].                   (ROT13)

Choose, with sufficiently large fixed structural constants,

K_M=K0+C0 log(e+M)/log(e+log(e+M)).                     (ROT14)

Then c1 K_M log(e+K_M)>=2 log(e+M), after increasing K0 on a bounded
range. Consequently

A_Z(c)<=2K_M Z+R_(c,M),  1<=Z<=M,
sup_c E R_(c,M)<=C.                                   (ROT15)

The envelope is PATHWISE simultaneously in Z on the displayed range.
The finite dyadic maximum is jointly measurable in c. A random Z
correlated with the bit, velocity, decoder error, or source counts may
therefore be substituted directly. This is not an optional-stopping
claim for the scale parameter.

The coefficient has asymptotic order
K_M=O(log M/loglog M). A uniform constant K independent of M has not
been proved or used at this short age.

## 6. Moving immutable fine budget

Use the original deterministic spatial decoder theta_alpha and exactly
the MCS ordinary cohort. On the fixed physical strip let

D(c)=|theta_alpha(S+c,X_(S+c))-I|,
E int D(c)dc<=C(alpha+e_j).                             (ROT16)

Observe at c=L-tau_z, with L in [L0,2L0],

O_(L,z)=X_(S+c)+tau_z V_(S+c)+W_(tau_z)^copy,

and condition on (S,O). The prior is the ACTUAL moving population
L_z(c)mu_c, with the new short h_z. Choose fixed z0>=1 large enough
that tau_z<=L0/2. For z<=c_f/alpha, c_f<1+sigma, the same separated
level-set classifier as LFB/MCS gives

B^I_(L,z)
 <=C E L_z(c)1_{D(c)>b0 alpha z}
   +C E L_z(c)1_{|tau_z V+W_(tau_z)|>c1 exp(-z/4)}.      (ROT17)

Fix z0<=Z_*<=c_f/alpha before the classical/exit passage and take
M=max(2,Z_*). After changing L to c and enlarging to one common
physical strip, the first term is bounded pathwise by

int_(z0)^(Z_*) L_z(c)1_{z<D(c)/(b0 alpha)}dz
 <=A_(min(Z_*,D(c)/(b0 alpha)))(c)
       1_{min(Z_*,D(c)/(b0 alpha))>=z0}
 <=2K_M D(c)/(b0 alpha)+R_(c,M).                       (ROT18)

Integrate and use ROT15--16. The resulting bad-level bound is

C K_M[1+e_j/alpha]+C.                                 (ROT19)

For displacement, ROT7 gives E L_z^2<=C(1+z). Choose a fixed beta>0
with an available ordinary velocity 2beta moment and beta<sigma.
Cauchy--Schwarz then yields

E L_z |tau_z V+W_(tau_z)|^beta
 <=C(1+z)^(1/2) tau_z^beta.

The true independent tempered copy and full physical velocity law
are used. Markov against exp(-z/4) gives
C(1+z)^(1/2)exp(-3beta z/4), which is summable in z.

Therefore, after removing the fixed-alpha approximation/exit errors,

int_(z0)^(Z_*) int_(L0)^(2L0) B^I_(L,z)dL dz
 <=C K_(max(2,Z_*))
 <=C[1+log(e+Z_*)/log(e+log(e+Z_*))].                  (ROT20)

This is a weaker numerical bound than MCS's constant budget at h_z=tau_z,
but it is established for the genuinely shorter h_z=tau_z/(1+z).

## 7. Same-field transfer and compatibility with the endpoint comparison

The marginal marking at each z is unchanged, so LCT10 gives, before
reward support, for the SAME F or U,

E L_z(c)(|F-I|+|U-I|)<=C d_j(1+z).                    (ROT21)

The difference between true conditional-variance risk of either field
and binary Brier risk is at most twice this error. Thus its integrated
fine-budget correction through Z_* is at most

C d_j(1+Z_*)^2.                                       (ROT22)

For Z_*=alpha^(-r1), any fixed r1<1/2 makes this correction vanish
after the prescribed native passage. At c=0 every L_z(0)=1, so the
original product-birth coarse population is unchanged.

Take 0<r0<r1<1/2 and the same deterministic scale interval

Z_-=alpha^(-r0), Z_+=alpha^(-r1).

The coefficient-one GAC/LFB comparison uses reciprocal amplification
integral log(Z_+/Z_-). ROT20 has exactly the sufficient relative size:

K_(Z_+)/log(Z_+/Z_-)=O(1/loglog Z_+)->0.               (ROT23)

Accordingly, IF the actual moving-prior current has the required
coefficient-one logarithmic clock and its full location-weighted errors
vanish, the fine-face part of that comparison still closes. ROT does
not prove that current premise.

The primitive scale mixture A_Z/Z at this endpoint has uniformly
bounded moments by ROT10. The present argument does not give QSM's
vanishing C/Z chi-squared comparison: ROT7's individual variance grows
with z, and the available second-cumulant bound is of order Z^2.
No near-product or near-ordinary current comparison is inferred.

Every moving h and l derivative, literal birth/death term, companion
mark, and full physical square remains in a subsequent current ledger.
The new result is the rotating joint coupling, its all-parameter
Poisson bound, and the correlated-threshold fine estimate ROT20.

## Exact dependencies and audit boundary

- MCS v1: 97c7fe17997ca77370752b28ca7d6184cc2b39a2.
- Corrected MCS/QSM independent audit:
  d3c220d413af93cc306d7173d95b151e03e6f9a5.
- SAC v1: 8cb7aba2f85ab5f2476d59afb802e22eeabde1df.
- LCT v1: 78fe9efaf48416da618348d26535321e1beffd5a.
- NLA v2: a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.
- LFB v2: c70dd6a3dca90da8b3718f11048982872a779bbe.
- GAC: 369338011ea2f0a62edd4920776cbb9245f73264.

The exact original target remains unresolved.
