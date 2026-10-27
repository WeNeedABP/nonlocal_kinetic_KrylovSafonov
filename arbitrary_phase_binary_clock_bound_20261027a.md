# A full-clock binary bound for arbitrary phase separation

Date: 2026-10-27. Author: /root/viscosity_approximation.
Status: complete auxiliary theorem, author checked; independent review
requested. This does not prove a general-prior entropy estimate or the
unrestricted kinetic Holder target.

This extends binary_passive_full_rectangle_bound_20261026b.md (BFR,
51b0539d739d9c618ee05f22a0b23b69b049e026) from two equal-velocity spatial
atoms to any two phase atoms. The new ingredient is a critical moment
of a ratio of stable covariance integrals. A crude condition-number
moment is insufficient; the affine zero in the denominator must be
integrated before taking the stable ratio moment.

The theorem also permits any dimension under the explicitly specified
isotropic copied covariance and odd Lipschitz Gaussian jump maps.
It does not assert that every multidimensional kernel has one such
joint map representation. Scalar directional maps are included.

## APB1. Precise statement

Let 0<alpha<1, sigma=2alpha, and
nu(dq)=c_alpha q^(-1-alpha)dq.
Let S be a positive alpha-stable subordinator. At each h>0 use the
copied covariance with marginal law

    C_h=integral_0^h [[u^2,-u],[-u,1]] dS_u,

and in d spatial/velocity dimensions use C_h tensor I_d.
Fix 0<a_0<a_1<infinity and probabilities 1-pi,pi with 0<pi<1.

The hidden prestate has TWO atoms Z_0,Z_1 in R^{2d}, with attached
real colors l_0,l_1. At current size q the atom Z_i receives a
velocity displacement

    J_i=T_(q,i)(B_q),

where B_q is a centered d-dimensional Gaussian with covariance q I_d,
and each map T_(q,i):R^d->R^d is odd and L-Lipschitz. All maps are
jointly measurable in the parameters used below. No positive lower
Lipschitz bound is needed for this auxiliary assertion.

At fixed copied covariance and a, add an independent Gaussian with
covariance Sigma=2a(C_h tensor I_d). Let p,q_col be the pre-observation
density and colored density, m=q_col/p, and let p_1,q_1 be the densities
after the passive velocity displacement. Define the FIRST VARIATION

    T_pass=integral [2m(q_1-q_col)-m^2(p_1-p)].

Then

    E_copy integral_0^infinity dh integral_0^infinity nu(dq)
           integral_(a_0)^(a_1) |T_pass| da/a
                 <= C |l_1-l_0|^2.                         (APB1.1)

C depends only on d,alpha,clock normalization,pi,L,a_0,a_1.
It is independent of the two phase atoms, all q/h cutoffs, and the maps.
Any restricted rectangle or measurable subset inherits the bound.

A common color shift cancels and color multiplication squares T_pass.
We therefore prove the result for l_0=0,l_1=1. If Z_0=Z_1, the
pre-posterior is the constant pi and T_pass=0, even in a latent-label
interpretation with two different maps.

## APB2. Binary classification at a fixed copied covariance

Translate the atom midpoint to zero and put delta=Z_1-Z_0.
For any positive Sigma,

    beta=Sigma^(-1)delta,      D=delta^T Sigma^(-1)delta,
    m(o)=logistic(ell+beta dot o),   ell=log(pi/(1-pi)).

Write beta_v for the velocity component. With
psi_i(o)=2i m(o)-m(o)^2=i^2-(i-m(o))^2, the first variation is

    T_pass=E[psi_L(Z_L+G+J_L)-psi_L(Z_L+G)].

All displacements in this formula are in velocity. Logistic
differentiation and E J_i=0 give

    |T_pass|<=C q |beta_v|^2,       |T_pass|<=2.              (APB2.1)

For completeness, oddness gives a centered displacement and
E|J_i|^2<=d L^2 q. Moreover, for any vector xi and real t,

    E exp(t xi dot J_i)
      <=E exp(|t| L |xi| sum_j |(B_q)_j|)
      <=2^d exp(d L^2 q t^2 |xi|^2/2).                    (APB2.2)

Thus the post-observation logit has its usual mean
ell+(2i-1)D/2 and a centered fluctuation with Gaussian tail bounded
by a fixed constant times
exp[-r^2/(C(D+q|beta_v|^2))].
For large D, split classification loss at the correct-sign logit
D/8; for bounded D enlarge the constant. This yields

    |T_pass|<=C exp[-c D^2/(D+q|beta_v|^2)].                (APB2.3)

If beta_v=0, the first variation is identically zero. Otherwise
integrating (APB2.1) against q^(-1-alpha) gives

    integral nu(dq)|T_pass|<=C |beta_v|^(2alpha).

A complementary bound follows by splitting at q=D/|beta_v|^2.
Below that point combine the Taylor estimate with C exp(-cD),
and extend the resulting minimum integral to all positive q.
Above it use C exp[-cD^2/(q|beta_v|^2)]. Both pieces are bounded by
C(|beta_v|/D)^(2alpha): in the first piece use
D^(2alpha)exp[-c(1-alpha)D]<=C. Hence

    integral nu(dq)|T_pass|
       <= C min( |beta_v|^(2alpha),
                         (|beta_v|/D)^(2alpha) ).          (APB2.4)

This is a pointwise copied-covariance estimate. It retains the ratio
rather than replacing it by a potentially nonintegrable condition
number.

## APB3. A critical stable-ratio moment

Write, on the unit copied interval,

    M_j=integral_0^1 u^j dS_u,       C=[[M_2,-M_1],[-M_1,M_0]].

For vectors x,v with |x|^2+|v|^2=1, set

    A=M_2,
    B=integral_0^1 |x+uv|^2 dS_u.

Then

    sup_(|x|^2+|v|^2=1) E (A/B)^alpha <infinity.            (APB3.1)

Here B>0 almost surely. To prove the moment at the CRITICAL exponent
alpha, set

    G(r)=integral_0^1 (|x+uv|^2+r u^2)^alpha du.

The fractional-power and inverse-power Laplace formulas, followed by
Tonelli and s=rt, give the exact identity

    E(A/B)^alpha
      = [Gamma(alpha)Gamma(1-alpha)]^(-1)
            integral_0^infinity r^(-1-alpha)
                            log[G(r)/G(0)] dr.             (APB3.2)

Indeed the joint Laplace transform is
exp[-c integral(su^2+t|x+uv|^2)^alpha du], and
integral_0^infinity [exp(-c t^alpha G(0))
                    -exp(-c t^alpha G(r))]dt/t
equals alpha^(-1)log[G(r)/G(0)].
The normalizations cancel exactly.

Uniformly on the stated unit sphere, G(0)>=c_alpha>0:
the quadratic integral of x+uv is bounded below by a positive
constant times |x|^2+|v|^2, and |x+uv|^2<=2. For r>=1,
log[G(r)/G(0)]<=C+alpha log r, which is integrable in APB3.2.

For 0<r<=1, if |v| is small then |x+uv| is uniformly bounded below
and G(r)-G(0)<=Cr. Otherwise write
u_0=-(x dot v)/|v|^2. Orthogonal projection gives
|x+uv|^2>=c|u-u_0|^2, with uniform c>0. Concavity gives

    (z+r)^alpha-z^alpha
          <=min(r^alpha, alpha r z^(alpha-1)).

Splitting at |u-u_0|=sqrt(r) therefore yields, uniformly in x,v,

    G(r)-G(0) <=
       C r^(alpha+1/2),             alpha<1/2;
       C r log(e/r),                alpha=1/2;
       C r,                        alpha>1/2.             (APB3.3)

The same bounds cover a zero outside the integration interval and
the possible nonzero perpendicular part of x. Each bound, multiplied
by r^(-1-alpha), is integrable at zero. This proves APB3.1 in every
dimension. A possible single affine zero is harmless precisely
because its one-dimensional parameter measure is retained.

## APB4. Average the copied geometry

For Sigma=2a(C tensor I_d), delta=(delta_x,delta_v), direct inversion
gives

    D = W/(2a det C),
    beta_v = N/(2a det C),

where

    W=integral_0^1 |delta_x+u delta_v|^2 dS_u,
    N=integral_0^1 u(delta_x+u delta_v) dS_u.

Cauchy--Schwarz for the positive measure dS gives
|N|^2<=M_2 W. Consequently APB3.1 implies

    E (|beta_v|/D)^(2alpha) <= C |delta|^(-2alpha).          (APB4.1)

For the other term, all negative moments of lambda_min(C) are finite.
One direct proof bounds C below by a constant times the minimum of
the clock masses on [0,1/4] and [3/4,1], times the identity.
The two parameter intervals are separated, so their two rank-one
directions span uniformly. Each positive stable clock mass has all
negative moments by its Laplace transform. Therefore

    E |beta_v|^(2alpha) <= C |delta|^(2alpha).              (APB4.2)

Combining the two separate expectation bounds with APB2.4 proves

    E_copy integral nu(dq)|T_pass(delta;q,1,a)|
            <=C min(|delta|^(2alpha),|delta|^(-2alpha)),    (APB4.3)

uniformly for a in its fixed compact interval. No positive moment of
the total clock or its condition number has been assumed.

## APB5. Integrate every copied horizon

The copied covariance has the marginal scaling

    C_h law=h^(1/alpha) D_h C_1 D_h,   D_h=diag(h,1).

Invertibly normalize observations at each h. The atom separation becomes

    delta_h=(h^(-1-1/(2alpha)) delta_x,
                              h^(-1/(2alpha)) delta_v),

and q becomes k=q h^(-1/alpha). The rescaled maps remain odd and
L-Lipschitz; their allowed dependence on h,k causes no issue.
The integration measure is exactly

    dh nu(dq)=c_alpha (dh/h) k^(-1-alpha)dk.

For delta!=0 put r(h)=|delta_h|. It decreases continuously from
infinity to zero, and

    1/(2alpha) <= -d log r/d log h <=1+1/(2alpha).

Apply APB4.3 and change variables from h to r. Then

    integral_0^infinity (dh/h)
                  min(r(h)^(2alpha),r(h)^(-2alpha))
       <=2alpha integral_0^infinity
                  min(r^(2alpha),r^(-2alpha)) dr/r
       =2.

The finite log-amplitude integral completes APB1.1.
Only one-h marginal scaling has been used, not a false simultaneous
scaling of a whole copied-clock trajectory.

## APB6. Mixture normalization and the exact surviving current

This two-atom theorem does NOT imply an arbitrary-prior bound.
For a common mixture of records theta, let p_theta,q_theta be
the pre-observation densities, b_theta=q_theta/p_theta, and
Delta p_theta,Delta q_theta their passive endpoint changes.
Let p,q,b be the mixed pre-observation densities and posterior.
The exact discrepancy between the mixed first variation and the
average of the recordwise first variations is

    T_mix - integral T_theta dmu(theta)
      = integral dmu(theta) integral do
         {2(b-b_theta) Delta q_theta
                         -(b^2-b_theta^2) Delta p_theta}.  (APB6.1)

The nonnegative static perspective gap does not give a sign to this
tangent current. It must be retained.

This reconciles APB with the earlier obstruction
many_scale_passive_first_variation_obstruction_20261026b.md
(MPF, 4cab933eb68a21f0ceec1ff1ccd7b6b34a850c75) and its all-h extension
many_scale_full_horizon_passive_obstruction_20261026b.md
(FHP, 653720384456ed3692ba3bc63b8c25e5154eb595), both read for this
comparison. Their many-atom priors already have equal velocities;
the selected current bands produce unbounded signed positive mass,
so no uniform absolute or positive-part pair-mixture extension can
be correct. FHP separately retains the omitted additive baseline
when discussing the FULL SIGNED current quadrant.

APB adds a genuinely uniform geometric statement for each arbitrary
phase pair, and APB3 supplies a reusable stable-covariance moment.
It supplies neither a prior-uniform bound for APB6.1 nor a new
cancellation of the complete physical colored entropy balance.

