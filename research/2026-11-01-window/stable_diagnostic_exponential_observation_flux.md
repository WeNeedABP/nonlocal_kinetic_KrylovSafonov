# Exponential velocity observation: entropy control of the relative noise flux

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: auxiliary estimates proved below; independent audit requested.
These estimates apply to the actual pair with a common independent observation.
They do not close the physical-current derivative pairing or the two-time loss difference.

## EXF1. Observation, pair, and relative flux

Let mu,nu be finite positive measures on phase space, of masses M,N>0.
They may be singular. Assume nu<=K mu when a finite ratio cap is used.
Set

    p_R(u)=R^(-d) Z_d^(-1) exp[-sqrt(1+|u|^2/R^2)],
    Z_d=integral exp[-sqrt(1+|z|^2)] dz.

Observe the latent state by adding any common independent noise, and then
an independent CURRENT-velocity noise U with density p_R. Write m,n for
the resulting densities and r=n/m. If densities exist only on fixed
spatial fibers, use disintegration. All additional labels are held fixed
and must be independent of the new observation noises.

Let J_m,J_n be the velocity-noise first-moment fluxes. In posterior notation,

    J_m(y)=m(y) E_old[U|Y=y],
    J_n(y)=n(y) E_new[U|Y=y],
    j=J_n-r J_m.

These J symbols denote NOISE fluxes, not the physical spatial fluxes.
The latter are v m-J_m and v n-J_n, so the PWT physical relative
current is -j and its entropy pairing is -integral j.grad_x log(1+r).
Normalize the observed pair and put

    D=KL(n/N || m/M), B=K M/N>=1.

When a cap is available, 0<=D<=log B. Other than finiteness of D, the
first-moment result below does not require a cap.

## EXF2. Relative flux controlled by observed entropy

Under P use latent law mu/M and the independent observation noises.
Define Q by giving Y law n/N and, given Y, retaining the OLD conditional
law of all latent variables and noises. Then

    dQ/dP=(n(Y)/N)/(m(Y)/M), KL(Q||P)=D.

This lift is not the joint law built from nu/N. Distinguishing the two
joint laws is essential. If T=|U|/R, then under P the law of T is fixed
and E exp(T/2)<infinity. The entropy variational inequality gives

    E_Q T <=2[D+log E_P exp(T/2)].

The new joint law still has independent U with density p_R. Conditional
Jensen and the triangle inequality therefore give the exact bound

    integral |j(y)| dy
       <= R N [E_p T+2D+2log E_p exp(T/2)]
       <= C_d R N(1+D).                              (EXF1)

Thus no latent entropy, latent moments, density regularity, or
translation coupling of actual trajectories is used. A common full
Gaussian phase observation is harmless: it may be included among the
additional independent noises.

## EXF3. Cap-dependent moments and a signed-current bound

For every p>=1 there is C_(d,p) such that

    E_Q T^p <= C_(d,p)+2^(p+1)(log B)^(p-1) D.        (EXF2)

For p=1 the factor (log B)^0 means 1, including B=1.
For p>1 and B=1 the entropy term is zero.

Proof: write f=dQ/dP<=B, L=log B, and
g(f)=f log f-f+1>=0. On T<=4, the Q integral is at most 4^p.
On T>4 and f<=exp(T/2), the P integral of f T^p is bounded
by E_P[T^p exp(T/2)]<infinity. In the remaining region,
log f>T/2>2, T<=2L, and g(f)>=f log f/2. Hence

    f T^p <=2^p L^(p-1) f log f
           <=2^(p+1) L^(p-1) g(f).

Integrating and using E_P g(f)=D proves EXF2.

Conditional Jensen now implies

    integral |j|^p/n^(p-1)
       <= C_(d,p) R^p N[1+D(log B)^(p-1)].           (EXF3)

For the following signed-current statement suppose the common observation
also includes a nondegenerate independent phase Gaussian of covariance
Sigma. Its covariance may be fixed after conditioning on an independent
future-clock label. Let A_x=trace((Sigma^(-1))_xx). The Gaussian posterior
score argument in root_gaussian_relative_fisher.md gives

    integral n |grad_x log r|^2 <=8 N A_x(1+D).

Since |grad log(1+r)|<=|grad log r|, Cauchy--Schwarz with EXF3 at p=2 yields

    |integral j.grad_x log(1+r)|
       <= C_d R N sqrt(A_x)
                 sqrt[(1+D log B)(1+D)]
       <= C_d R N sqrt(A_x)(1+log B)^(3/2).          (EXF4)

This is a signed-current absolute bound for the SAME observed pair.
It does not replace the current by a latent or freely selected pair.
For a future stable kinetic Gram, the already established inverse
moment gives E sqrt(A_x)<=C lag^(-1-1/(2alpha)), with its covariance
scale factor included in C. Consequently EXF4 still has a
nonintegrable near-zero lag factor. There is no strict entropy
contraction in EXF4.

## EXF4. Moderation, score, and observation domains

For V_R(u)=sqrt(1+|u|^2/R^2),

    |grad V_R|<=1/R, 0<=Hess V_R<=R^(-2) I,
    p_R(u-w)/p_R(u)<=exp(|w|/R).

Therefore |grad log p_R|<=1/R and
||Hess log p_R||<=1/R^2. If the actual finite A mark laws have a
uniform bound E exp(|W_A|/R)<=C_A, convolution by their receiving
mark laws is moderated by C_A, uniformly in u. Bounded normalized
tilts of Gaussians with covariance bounded above have precisely this
property. For scalar directional Gaussian marks of variance at most Q,

    E exp(|W_A|/R)<=2 exp(Q/(2R^2))

before multiplication by the uniform tilt bound. Thus the receiving
source domination and the O(q) small-mark score/Hessian estimates
used in RDG/PWT can be rebuilt with this observation. This assertion
does not give moderation for untruncated stable large marks, whose
exponential moments need not exist.

The shift relative entropy obeys

    KL(p_R || p_R(.+w))
       <=min(|w|^2/(2R^2), |w|/R).                  (EXF5)

The quadratic bound follows from the Hessian bound and zero mean
score; the linear one follows pointwise from the Lipschitz potential.
This pays the fixed-positive-blur quadratic energy domain by the same
posterior Bernoulli argument as OFE. It is a weaker large-translation
bound than the rational noise's logarithmic bound. In particular the
direct pure-velocity logarithmic energy estimate based on EXF5 only
has an integrable full stable tail when alpha>1/2. The regularized
entropy's independent mass/ratio-cap tail estimate REG remains valid
for every alpha in (0,1); no full logarithmic tail uniformity is
asserted here for alpha<=1/2.

## EXF5. Why rational observation cannot give EXF1

Fix R=1 and let p(u)=c(1+|u|^2)^(-(d+3)/2). For L>=2 set

    mu_L=(1-epsilon_L)delta_0+epsilon_L delta_(L e_1),
    nu_L=delta_(L e_1), epsilon_L=L^(-d-4).

Here M=N=1 and nu_L<=epsilon_L^(-1) mu_L. The observed laws are
m_L=(1-epsilon_L)p(y)+epsilon_L p(y-L e_1) and
n_L=p(y-L e_1). Since m_L>=(1-epsilon_L)p,

    D_L<=KL(p(.−L e_1)||p)-log(1-epsilon_L)
        <=(d+3)log(1+L)+O(1).

The final inequality follows from
sqrt(1+|z+L e_1|^2)<=sqrt(1+|z|^2)+L.

Let pi_L(y)=epsilon_L p(y-L e_1)/m_L(y) be the old posterior
probability of the far atom. Directly,

    j_L(y)=−L e_1 n_L(y)[1-pi_L(y)].

On |y-L e_1|<=1, pi_L(y)<=C/L, while this set has fixed positive
n_L mass. Hence ||j_L||_1>=c L for all sufficiently large L.
Therefore no estimate ||j||_1<=C R N(1+D), uniform in the ratio cap,
is possible for the rational observation, even for two-point latent
priors. This is an observation-current calibration, not an actual
kinetic-law counterexample.

## EXF6. Sharpness: no cap-free superlinear flux or signed-current bound

The cap dependence in EXF3 cannot be removed merely by knowing D.
First work in one velocity dimension, with no spatial variable. For
L tending to infinity, let

    b_L=R L, eta_L=exp(-2L), delta_L=1/L,
    mu_L=(1-eta_L)delta_0+eta_L delta_(b_L),
    nu_L=(1-delta_L)delta_0+delta_L delta_(b_L).

Let k_0=p_R and k_1=p_R(.−b_L). Then
m=(1-eta_L)k_0+eta_L k_1 and
n=(1-delta_L)k_0+delta_L k_1. Convexity and EXF5 give

    D=KL(n||m)
       <=delta_L KL(k_1||k_0)-log(1-eta_L)
       <=1+o(1).                                    (EXF6)

On |v-b_L|<=R, k_1/k_0=exp(L+O(1)). If pi_mu,pi_nu denote the
posterior probabilities of the far atom, then pi_mu tends to zero,
pi_nu tends to one, and this set has n mass at least c/L.
The exact relative noise flux is

    j=b_L n(pi_mu-pi_nu).

Consequently, for every convex nonnegative function Phi with
Phi(t)/t tending to infinity,

    integral n Phi(|j|/(R n))
         >=(c/L) Phi(L/2) ->infinity,                (EXF7)

while D stays bounded. In particular the pth moment grows at least
c L^(p-1), and log B=2L-log L. Thus the log-cap power p-1 in
EXF3 is sharp in order at bounded D. This does not contradict EXF1.

There is also a SAME-PAIR signed-current obstruction at FIXED spatial
Gaussian width. Work in one position and one velocity dimension with
observation kernel gamma_epsilon(x)p_R(v), epsilon>0 fixed. Set

    a_L=sqrt(epsilon L), b_L=R L,
    eta_L=exp(-3L), delta_L=1/L,
    mu_L=(1-eta_L)delta_(0,0)+eta_L delta_(a_L,b_L),
    nu_L=(1-delta_L)delta_(0,0)+delta_L delta_(a_L,b_L).

Use k_0 for the product observation centered at (0,0), k_1 for the
one centered at (a_L,b_L), and the same mixture notation m,n.
The product shift cost is at most L/2+L, so

    D<=3/2+o(1), log B=3L-log L.                    (EXF8)

On E_L={|x-a_L|<=sqrt(epsilon), |v-b_L|<=R},

    log(k_1/k_0)=3L/2+O(sqrt(L)+1).

Thus pi_mu tends uniformly to zero, pi_nu uniformly to one,
r/(1+r) uniformly to one, and n(E_L)>=c/L. Quotient
differentiation in x and the noise first moment give the exact formulas

    partial_x log r=(a_L/epsilon)(pi_nu-pi_mu),
    j=-b_L n(pi_nu-pi_mu).

Therefore the physical REG current is nonnegative everywhere:

    P_psi=-integral j partial_x log(1+r)
      =(a_L b_L/epsilon)
          integral n(pi_nu-pi_mu)^2 r/(1+r)
      >=c (R/sqrt(epsilon)) sqrt(L).                (EXF9)

It diverges although D remains bounded and the spatial Gaussian
width is fixed. This realizes the order sqrt(log B) in EXF4 when D
is bounded. There is no bound on this signed current by masses,
R, epsilon and observed entropy alone, uniform in the ratio cap.

The fixed-width example has unbounded spatial support as L increases.
For a compact-position version, instead fix a_L=1 and take
epsilon_L=1/L, keeping b_L=R L and the same mixture weights.
Then the identical argument gives D<=3/2+o(1) and P_psi>=c R L,
with raw positions confined to {0,1}. This obstructs a bound uniform
in the removable spatial blur. It does not exclude a fixed-blur
bound that also depends on a spatial-support diameter.

These examples are arbitrary observed latent pairs, not a pair
generated by the actual source/cohort kinetic dynamics. They do
not refute a bound that uses those dynamics. They specify exactly
why an entropy-only observation argument cannot supply that bound.

## Next obligation

The exponential observation changes a power-like cap cost in noise
moments into logarithmic cap costs and gives EXF1 without any cap cost.
To use it for the target route, one still needs a signed temporal
mechanism that pays the spatial derivative/current pairing at the
actual near-diagonal scale. EXF4 by itself does not provide that
mechanism and does not alter the coefficient-one cancellation in PWT.

