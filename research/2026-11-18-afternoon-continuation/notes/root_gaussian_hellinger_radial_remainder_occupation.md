# GHR30 — A Gaussian Hellinger payment for radial remainder coefficients

Date: 2026-11-18. Author: /root.
**Complete auxiliary occupation theorem; independent audit requested.**

This gives a stronger integrability conclusion under an additional
coefficient-envelope hypothesis. It does not resolve the unrestricted
target. AHE/AWH already give an L log L occupation theorem and a Holder
theorem under logarithmic-square approximation hypotheses, respectively.
The improvement here is a structural L^gamma occupation estimate without
initial moments when a slightly stronger radial square norm is finite.
In particular, a positive power of radial approach gives some gamma>1.
No first radial-regularity or first Hilbert-structure claim is made.

Sources: HAO v2 `1ea2739e3064b519b0eebe5ff54d780806b3b267`;
HBP v2 `57031d3a3b7f1aea83aec39792d3c71b42963e1f`;
AHE `bb5dd8a68045c68edd1230d1c2add19aca887eea` and its independent
audit `3cb462fbc1216085e84b1124bf59507840214851`;
AWH `0b64fc679584db026487d014aca8e9a77b1a8181` and its independent
audit `594d54a21e0ccaf56b9eae7f1e95897979a083b9`.
The Hellinger calculation below is proved directly and does not assume
a uniform Gaussian posterior-gradient estimate for arbitrary labels.

## 1. Actual-law theorem

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, and a separable real Hilbert
space H. Let the original predictable even row of an existing
conservative kinetic law be

  q_t(r omega)=q_0(t,r,omega)
                 + <b(t,r,omega),a_t(omega)> + e_t(r omega),       (1)

with lambda<=q_t<=Lambda. The deterministic profiles q_0 and b are
measurable and even, ||b||<=B, and the actual predictable angular
feature satisfies ||a_t(omega)||<=R. The feature and the error may
depend on the whole original history. Assume a bounded deterministic
measurable even envelope epsilon(w)>=0 such that

  |e_t(w)|<=epsilon(w).                                           (2)

No separate summand of (1) is required to be elliptic. The law has
X'=V, no continuous velocity martingale part, and zero drift in the
original symmetric truncation convention. Its initial law may be
ANY probability measure.

Suppose that, for some kappa_0 in (0,1),

  R_{kappa_0}
    := integral epsilon(w)^2 min(1,|w|^[sigma(1-kappa_0)])
                                  |w|^(-d-sigma)dw < infinity.    (3)

Then there are gamma>1 and C<infinity, with

  D=d(1+2/sigma),   kappa=D(gamma-1)<=min(kappa_0,1/2),

where gamma and C depend only on d,sigma,lambda,Lambda,(BR)^2 and
kappa_0, such that the actual phase occupation has a density and,
for 0<T<=1,

  integral_0^T integral rho_t(z)^gamma dz dt
       <= C T^(1-kappa) + C R_{kappa_0} T
       <= C(1+R_{kappa_0}) T^(1-kappa).                            (4)

In particular this supplies a quantitative actual occupation modulus.
The restriction T<=1 is explicit; larger horizons can be split into
unit intervals, or the envelope norm can be rescaled. A scale-invariant
large-horizon version with the same unrescaled norm is not asserted.

For a pure angular reference a_0(t,z,omega), take the scalar Hilbert
feature a_t=a_0 and b=1, with deterministic q_0=0. More general bounded
angular and Hilbert references fit the same direction-indexed feature
by a finite direct sum.

## 2. An exact Gaussian posterior displacement estimate

Let mu be any probability measure on a latent space, let m(z) be its
measurable observation center in R^n, and let Q be positive definite.
The Gaussian G_Q has covariance 2Q. For a bounded real latent label f,
|f|<=epsilon, set

  p(y)=integral G_Q(y-m(z))mu(dz),
  A(y)=integral f(z)G_Q(y-m(z))mu(dz)/p(y).

For every displacement delta in R^n,

  integral min(p(y),p(y+delta)) |A(y)-A(y+delta)|^2 dy
       <= C epsilon^2 min(1,delta^T Q^(-1)delta).                 (5)

Here epsilon is the pointwise label envelope. It is NOT replaced by
an arbitrary second moment of f.

**Proof.** Define two joint probability measures with the same latent
prior by the densities G_Q(y-m(z)) and G_Q(y+delta-m(z)), respectively.
Write their output marginals as p,p_delta and their conditional latent
posteriors as pi_y,pi_delta,y. With the convention

  H^2(P,Q)=integral (sqrt(dP)-sqrt(dQ))^2,

disintegration gives the EXACT chain identity

  H^2(J,J_delta)
   =H^2(p,p_delta)
      +integral sqrt(p p_delta) H^2(pi_y,pi_delta,y)dy.             (6)

The bounded-label expectation difference is at most twice epsilon
times posterior total variation. Total variation squared is at most
H^2 with this convention. Since min(p,p_delta)<=sqrt(p p_delta),
the left side of (5) is at most 4 epsilon^2 H^2(J,J_delta).

For each latent z the two Gaussian means differ by the same delta.
Their Hellinger affinity is exp[-delta^T Q^(-1)delta/16]. Therefore

  H^2(J,J_delta)=2[1-exp(-delta^T Q^(-1)delta/16)],

which proves (5). This includes singular priors, arbitrarily rare
labels, and arbitrary dependence of the label on the latent center.
No posterior independence, density lower bound, or finite moment of
the prior is needed.

For gamma>1, pointwise min(p,p_delta)^gamma is bounded by
||p||_infinity^(gamma-1) min(p,p_delta). Consequently

  integral min(p,p_delta)^gamma |A-A_delta|^2
   <= C epsilon^2 ||p||_infinity^(gamma-1)
                           min(1,delta^T Q^(-1)delta).             (7)

## 3. The actual native row and its three contributions

Use HAO's notation a=2/sigma, D_r=(rI,I)^T, M_r(x,v)=(x+rv,v),
Gamma_r=integral_0^r u^(a-1)D_uD_u^T du, and the actual observed law

  p_{t,r}^theta(y)=integral G_{theta Gamma_r}(y-M_rz)mu_t(dz).

At a fixed physical time and mark w=rho omega, conditional averaging
of the original history and the same Gaussian observation gives the
EXACT effective coefficient

  qbar_w(y)=q_0(t,rho,omega)
                  +<b(t,rho,omega),A_omega(y)>+E_w(y).

Here A_omega is the posterior of the one bounded actual Hilbert feature
at that direction, and E_w is the posterior of the actual error e_t(w).
Its pointwise bound is epsilon(w). The full qbar_w lies in the original
ellipticity interval because it is a conditional average of q_t(w).

At the native observation displacement delta=D_r w,

  |qbar_w(y+delta)-qbar_w(y)|^2
   <=2 B^2 ||A_omega(y+delta)-A_omega(y)||^2
            +2 |E_w(y+delta)-E_w(y)|^2.                           (8)

Apply HAO's comparable-density endpoint inequality to the FULL scalar
row before splitting its nonnegative debit. This retains lambda/2
times the full isotropic stable energy. The first term of (8) is the
HBP feature debit, paid by its anchored Bregman perspective. The second
term is bounded by (7), separately for each actual mark w. No single
error feature is assumed to remain fixed as w changes.

Since D_r^T Gamma_r^(-1)D_r=2(a+1)r^(-a)I, and a probability Gaussian
mixture is bounded by the Gaussian maximum,

  ||p_{t,r}^theta||_infinity^(gamma-1)
       <= C theta^[-d(gamma-1)] r^(-kappa).

Thus the remainder's native entropy debit, apart from its structural
factor C(gamma-1), is at most

  theta^[-d(gamma-1)] r^(-kappa)
     integral epsilon(w)^2 min(1,|w|^2/(theta r^a))nu_sigma(dw).   (9)

This is a pointwise actual-law estimate. Neither its prior nor its
current coefficient has been replaced by a reference process.

## 4. Complete age integration of the remainder

For 0<kappa<=1/2, 0<T<=1, 0<theta<=1, put

  r_w=(|w|^2/theta)^(1/a)=theta^(-sigma/2)|w|^sigma.

Splitting the age integral at r_w, or integrating to infinity when
useful, gives

  integral_0^T r^(-kappa) min(1,(r_w/r)^a)dr
   <= C min(T^(1-kappa),r_w^(1-kappa))
   <= C theta^[-sigma(1-kappa)/2]
                           min(1,|w|^[sigma(1-kappa)]).          (10)

The constants are finite because kappa<1 and a+kappa>1. The latter
inequality uses sigma<2. Tonelli now bounds the entire age integral
of (9), uniformly in its lower cutoff, by

  C theta^[-d(gamma-1)-sigma(1-kappa)/2] R_kappa
   <= C theta^[-d(gamma-1)-sigma(1-kappa)/2] R_{kappa_0}.           (11)

The last inequality follows from kappa<=kappa_0 on small marks and
the identical unit cap on large marks. Every mark radius is included.

## 5. True-copy cascade, fine-face absorption, and density limit

For each positive fine age epsilon_age, apply the actual horizon
entropy identity to the original full row. Use (8) to split only the
row debit. HAO's stable coercive energy pays the Gaussian copy at the
next smaller amplitude. Use the same super-exponentially summable
weights w_n and amplitudes theta_n=2^(-n)theta_0 as in HAO.

The feature part retains HBP's same fixed-time covariance telescope.
Its terminal debit is C(gamma-1)(BR)^2 times the identical weighted
fine-face entropy, with the convergent amplitude factors already
accounted for. Choose gamma>1 close enough to one to absorb it, and
also require D(gamma-1)<=min(kappa_0,1/2). This choice is independent
of the value of R_{kappa_0}.

The remainder is instead paid by the ADDITIVE estimate (11). Its
complete weighted amplitude sum is finite because

  sum_n w_n theta_n^[-d(gamma-1)-sigma(1-kappa)/2]<infinity.

Horizon integration ranges over a triangle of physical time and age;
integrating the fixed-time bound (11) over physical time contributes
at most T R_{kappa_0} times a structural constant. No bound is taken
over an independently copied receiver or an unrelated law.

The initial Gaussian face is bounded by C T^(1-kappa) for every
initial probability law. After feature absorption, the actual weighted
fine entropy is therefore bounded by

  C T^(1-kappa)+C T R_{kappa_0},

uniformly in epsilon_age. HAO v2's moment-free chain rule, absolute
infinite-cascade passage, and approximate-identity duality apply to
the bounded FULL row without alteration. They yield (4).

## 6. Positive-power radial approach and the exact scope gain

Suppose, for example, an actual angular field a_0(t,z,omega) in
[lambda,Lambda] satisfies

  |q(t,z,r omega)-a_0(t,z,omega)|<=L r^beta,   0<r<=1,
  beta>0,

while the original full row remains elliptic and arbitrary on larger
marks. Use epsilon(w)=L|w|^beta for |w|<=1 and a structural bound on
larger marks. For any 0<kappa_0<min(1,2beta/sigma),

  R_{kappa_0}
   <= |S^(d-1)| L^2/(2beta-sigma kappa_0)+C_{d,sigma,lambda,Lambda}.
                                                                    (12)

Thus (4) supplies L^gamma occupation for SOME gamma>1 for every
positive beta, without an initial moment. No regularity in the phase
or direction, and no continuity of the error as a function of radius,
is needed beyond the displayed pointwise approach envelope.

The full Levy quadratic error action can be infinite when 2beta<=sigma.
Equation (12) therefore proves more than a finite-action likelihood
transfer. It does not improve the already inherited qualitative Holder
scope of AWH for positive-power radial approach; its supported gain is
the stronger actual occupation integrability and the moment-free proof.

For an arbitrary bounded radius-dependent error with no decay,
R_kappa diverges at zero for every kappa>0. The original folded selector
has no established envelope satisfying (3) uniformly in its classical
sequence. It cannot be inserted into this theorem by citing ellipticity
or pointwise smoothness of individual classical test functions. The
unrestricted target and its actual moderate-risk/graph gate remain open.
