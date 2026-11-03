# A quantitative Gaussian occupation bound above the maximal-jump scale

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: complete auxiliary theorem; independent audit requested.
This is a fixed-order small-jump extension of the finite-matrix Gaussian
power argument. It gives a structural Lp bound at copied time h>=C epsilon^2.
It does not give an unsmoothed density bound for a fixed epsilon, an arbitrary-
Borel-set hitting theorem, or a uniform spatial label trace.

## CGL1. Actual normalized small-jump class and theorem

Fix d>=1, 0<sigma<2 and 0<lambda<=Lambda. Let 0<epsilon<=1. Assume an
EXISTING conservative adapted kinetic law with X'=V, no continuous velocity
martingale, zero symmetric-truncation drift, and predictable even velocity
jump density

    K_t^epsilon(w)=epsilon^(sigma-2) 1_(|w|<=epsilon)
                         k_t(w)|w|^(-d-sigma),
    lambda<=k_t(w)<=Lambda.                              (CGL1.1)

The initial phase probability is arbitrary. The coefficient may depend on
the whole retained past. No Markov property, state density, uniqueness, or
initial phase moment is assumed.

Put

    lambda_bar=lambda |S^(d-1)|/[2d(2-sigma)],
    Lambda_bar=Lambda |S^(d-1)|/[2d(2-sigma)],
    a0=lambda_bar/4, a1=lambda_bar/2,
    Sigma_h=[[h^3 I/3,-h^2 I/2],[-h^2 I/2,h I]].

Let g_C denote the density of N(0,2C). There exist structural constants
p in (1,1+1/(2d)), C_*>=1 and C<infinity such that, for every T>h>0
with h>=C_* epsilon^2,

    integral_0^(T-h) integral_(a0)^(a1)
       ||Law(X_t,V_t)*g_(a Sigma_h)||_Lp(R^(2d))^p da dt
                   <=C T^(1-2d(p-1)).                    (CGL1.2)

In particular the same bound, with a changed structural constant, holds
at the single amplitude a=a1. The time coordinate of this observation
is retained. The Gaussian is an independent reflected kinetic copy of
duration h; the actual jump process is never replaced by a diffusion.

The normalized second covariance is structural while the fourth jump
moment is order epsilon^2. The proof exploits the latter at the actual
Gaussian scale; no central-limit rate is assumed.

## CGL2. Free coordinates and the exact local part of the equation

Set Y_t=X_t-tV_t, Z_t=(Y_t,V_t), and

    L_t=(-tI,I)^T, D_t=L_t^T grad_z,
    A_t=(1/2) integral w tensor w K_t^epsilon(w)dw,
    mu_t=Law(Z_t), Q_t(dz)=E[A_t delta_(Z_t)(dz)].

Evenness and polar integration give

    lambda_bar I<=A_t<=Lambda_bar I,
    integral |w|^4 K_t^epsilon(w)dw
                       <=Lambda |S^(d-1)| epsilon^2/(4-sigma).
                                                               (CGL2.1)

Changing truncation introduces no drift, because each bounded annular
first-moment integral is odd. The kinetic identity dY=-t dV is exact.
For smooth bounded tests, the original compensated generator can therefore
be split into its local quadratic part and a centered fourth-order error.
In distribution notation,

    partial_t mu_t=D_t^2:Q_t+R_t.                       (CGL2.2)

No coefficient has been frozen or differentiated. In particular Q_t is
the actual matrix-valued state measure, even for history-dependent rows.

For 0<=s<t let

    Sigma_(s,t)=integral_s^t L_r L_r^T dr,
    p_(s,t)^a=mu_s*g_(a Sigma_(s,t)),
    q_(s,t)^a=Q_s*g_(a Sigma_(s,t)),
    Abar_(s,t)^a=q_(s,t)^a/p_(s,t)^a.

The Gaussian is strictly positive and lambda_bar I<=Abar<=Lambda_bar I.
Its exact precision identity is

    L_s^T Sigma_(s,t)^(-1)L_s=4/(t-s) I.               (CGL2.3)

Writing r=t-s and differentiating at FIXED terminal t gives

    partial_s p_(s,t)^a
      =D_s^2:[(Abar_(s,t)^a-a I)p_(s,t)^a]+E_(s,t)^a,
    E_(s,t)^a=R_s*g_(a Sigma_(s,t)).                  (CGL2.4)

This retains the precise same-time matrix posterior required by the
Gaussian power argument. There is a finite d-by-d matrix, rather than
an unbounded family of independent mark coefficients.

## CGL3. A widened Gaussian pays the entire centered remainder

Let G=g_(a Sigma_(s,t)) and e=L_s w. Exact Taylor expansion gives

    G(z+e)+G(z-e)-2G(z)-D_e^2G(z)
      =(1/6) integral_0^1 (1-theta)^3
           [D_e^4G(z+theta e)+D_e^4G(z-theta e)]dtheta.
                                                               (CGL3.1)

If r>=4 epsilon^2/a0, then (CGL2.3) implies
|e|_(a Sigma)^2<=1 for every |w|<=epsilon and a in [a0,a1].
Whiten the Gaussian. Its fourth derivative is a degree-four polynomial
times its density, and a shift of whitened length at most one is absorbed
by doubling its covariance. Thus, uniformly in theta in [-1,1],

    |D_e^4 g_(a Sigma)(z+theta e)|
       <=C_d (e^T(a Sigma)^(-1)e)^2 g_(2a Sigma)(z)
       <=C_d |w|^4/(a0^2 r^2) g_(2a Sigma)(z).       (CGL3.2)

The first assertion follows directly from
(1+|u|^4)exp(-|u-delta|^2/4)<=C exp(-|u|^2/8)
for |delta|<=1; all determinant factors are fixed dimensional constants.

Use the original even pairing in (CGL2.2), then the original upper row
and (CGL2.1). Correlation of the row with the incoming phase causes no
loss because the upper bound is pointwise. One obtains

    |E_(s,t)^a(z)|
          <=C_R epsilon^2 r^(-2) p_(s,t)^(2a)(z),   (CGL3.3)

with structural C_R independent of the prior, epsilon,s,t and a.
Here p^(2a) denotes the same prior convolved with the doubled covariance;
it is not a power of p. In particular the L1 remainder is bounded by
C_R epsilon^2/r^2.

For every 1<p<2, Holder and Gaussian Lp contraction give the stronger
power-compatible estimate

    integral (p_(s,t)^a)^(p-1)|E_(s,t)^a|
       <=C_R epsilon^2 r^(-2) ||p_(s,t)^a||_p^p.      (CGL3.4)

Indeed ||p^(2a)||_p<=||p^a||_p, since the larger Gaussian is the
convolution of the smaller one with another probability Gaussian.
No global bound on the posterior score or moment of the prior is used.

## CGL4. The finite-matrix power calculation with its remainder retained

For fixed s,t,a abbreviate p_(s,t)^a by f and Abar_(s,t)^a by B. The
integration-by-parts identity for the local part of (CGL2.4) is

    partial_s integral f^p
      =-p(p-1) integral f^p
          [(D_s log f)^T(B-a I)(D_s log f)
                  +(D_(s,j) B^ij)D_(s,i)log f]
        +p integral f^(p-1) E_(s,t)^a.                (CGL4.1)

The positive ellipticity margin lambda_bar-a controls the first square.
Young's inequality therefore bounds its local part above by

    [d p(p-1)/(4(lambda_bar-a))]
           sum_(i,j) integral f^p |D_(s,j) B^ij|^2.  (CGL4.2)

For a frozen incoming pair of measures mu_s,Q_s define

    V_s^p(C)=sum_(i,j) integral
                 |Q_s^ij*g_C|^2/(mu_s*g_C)^(2-p).

Two exact Gaussian identities are used:

    V_s^p(C2)<=V_s^p(C1) if C2>=C1>0,
    0<=V_s^p(C)<=d Lambda_bar^2 ||mu_s*g_C||_p^p,     (CGL4.3)

and

    -partial_a V_s^p(a Sigma)
      >=[2(2-p)/p] sum_(i,j) integral f^p
                           grad B^ij dot Sigma grad B^ij. (CGL4.4)

These are the finite-matrix monotonicity and de Bruijn identities in
Hao--Zhang, Lemmas 2.4--2.5. They only concern convolution of ONE fixed
prior and its bounded matrix measure, so they remain exact for the present
jump law. The identities can also be checked by differentiating the
perspective q^2/f^(2-p); its Hessian completion has the positive factor
2(2-p)/p. They do not identify an evolving prior with a frozen Gaussian.

Combining (CGL2.3), (CGL3.4), and (CGL4.1)--(CGL4.4) gives

    partial_s ||p_(s,t)^a||_p^p
      <=-[d p^2(p-1)/(2(2-p)(lambda_bar-a)r)]
                                partial_a V_s^p(a Sigma_(s,t))
        +C epsilon^2 r^(-2)||p_(s,t)^a||_p^p.        (CGL4.5)

The constant C is uniform for p in a fixed compact subinterval of [1,2).
For each positive lower r cutoff these quantities are integrable.
Gaussian conditional-score estimates justify the integrations by parts
without prior moments: their squared Gaussian score is bounded after
averaging by the corresponding noise score. Multiplication by f^(p-1)
costs only its finite Gaussian L-infinity bound. Spatial cutoffs then
remove the boundary terms. The time derivative has the direct L1 bound
from the bounded second and fourth jump moments at positive r.

## CGL5. Triangular integration absorbs the new error at h>=C epsilon^2

Integrate (CGL4.5) over a in [a0,a1]. Since lambda_bar-a>=lambda_bar/2,
the local term is bounded by

    [d p^2(p-1)/((2-p)lambda_bar)]
       [V_s^p(a0 Sigma_(s,t))-V_s^p(a1 Sigma_(s,t))]/r.

Now integrate s from 0 to t-h and t from h to T, and define

    J_h=integral_0^(T-h) integral_(a0)^(a1)
                       ||p_(s,s+h)^a||_p^p da ds.

The initial face is at most C T^(1-2d(p-1)), because
||mu_0*g_(a Sigma_(0,t))||_infinity<=C t^(-2d) and its mass is one.

For the finite-matrix term, the elementary covariance inequality

    a0 Sigma_(s,s+r)<=a1 Sigma_(s,s+r)
                                  <=a0 Sigma_(s,s+8r)

and (CGL4.3) yield a telescoping dr/r integral bounded by
log(8) V_s^p(a0 Sigma_(s,s+h)). Pointwise Gaussian comparison
g_(a0 Sigma)<=2^d g_(a Sigma), a in [a0,a1], then gives an upper bound
C_HZ(p) J_h, where one may take

    C_HZ(p)=4 d^2 Lambda_bar^2 p^2(p-1) 2^(dp) log(8)
                         /[(2-p)lambda_bar^2].        (CGL5.1)

This is the finite-matrix part of the original proof, with all its
coefficient constants retained. Choose p>1 sufficiently close to one
that 2d(p-1)<1 and C_HZ(p)<=1/4.

The NEW error has a separate, favorable estimate. For fixed s and a,
Sigma_(s,s+r) increases in the Loewner order as r increases. Hence
Gaussian convolution contraction gives

    ||p_(s,s+r)^a||_p^p<=||p_(s,s+h)^a||_p^p, r>=h.

Consequently the complete triangular Taylor error is at most

    C epsilon^2 integral_0^(T-h) integral_h^(T-s) r^(-2)
                    integral_(a0)^(a1)||p_(s,s+r)^a||_p^p da dr ds
                          <=C epsilon^2 h^(-1) J_h.  (CGL5.2)

Choose C_* at least 4/a0 and large enough that C/C_*<=1/4. For
h>=C_* epsilon^2, the two error coefficients total at most one half.
Thus

    J_h<=C T^(1-2d(p-1))+(1/2)J_h,

which proves the bound for J_h. All terms are finite before absorption,
since h>0 fixes a Gaussian L-infinity bound.

Finally the shear (y,v)->(y+sv,v) has determinant one and changes
Sigma_(s,s+h) into Sigma_h. This turns J_h into the physical-coordinate
expression in (CGL1.2). Monotonicity in a also proves the single-amplitude
version at a1 by dividing by a1-a0.

## CGL6. The precise improvement and its limits

The earlier SD1--SD2 compactness theorem only supplied an unspecified
bounded-Lipschitz approximation rate at each fixed geometric resolution.
CGL gives a structural coarse Gaussian Lp bound all the way to the
natural velocity jump scale sqrt(h) comparable to epsilon; its spatial
copy scale is h^(3/2), comparable to epsilon^3. It retains the original
adapted incoming law, actual covariance matrix and all centered jump
remainders throughout.

For a Gaussian-observed phase-time set E, Holder now yields the direct
occupation upper bound C |E|^(1-1/p), with the copied h above this floor.
An arbitrary UNSMOOTHED receiving set is a different object. Nothing in
the proof controls how a binary label behaves after Gaussian observation
at that scale. A family of fine segregated sets may have excellent coarse
densities. No total-variation approximation of actual terminal laws is
claimed, and no passage h->0 is allowed while epsilon remains fixed.

For an original fixed-order law with physical small-jump cutoff a and
physical horizon tau, SD3 has normalized maximal jump

    epsilon=a/[sqrt(tau) a^(1-sigma/2)],
    tau a^(-sigma)=epsilon^(-2).

Suppressing larger marks still costs the genuine factor exp(-C epsilon^-2).
CGL does not remove that probability cost. The original-profile lower-copy
trace must still be paid at h>=C epsilon^2 before this quantitative bound
can imply a communication or oscillation gain for the exact target.

## Sources and verification

* The original fixed-order normalization and compactness source is
  `../../fixed_order_small_jump_diffusion_occupation_20261027a.md`,
  594586eb126f0f7e219687fdefefd6939fffda12, read completely and recovered
  locally with its exact blob.
* Primary source inspected directly on 3 November 2026: Zimo Hao and
  Xicheng Zhang, *Harnack estimates for nondivergence kinetic equations*,
  arXiv:2609.15534v1, Section 2.1, Lemmas 2.1--2.5 and Theorem 2.7,
  https://arxiv.org/html/2609.15534v1 . In particular equations (2.13)--(2.24)
  are the finite-matrix power, amplitude and triangular integration steps
  reconstructed in CGL4--5. Its local-density conclusion is not applied
  directly to the jump law.
* The new statements are the pointwise widened-Gaussian remainder
  (CGL3.3), its power-compatible estimate (CGL3.4), and its SAME-lower-face
  absorption (CGL5.2). These additions give the quantitative coarse bound
  (CGL1.2); they are not assertions already contained in the local theorem.
