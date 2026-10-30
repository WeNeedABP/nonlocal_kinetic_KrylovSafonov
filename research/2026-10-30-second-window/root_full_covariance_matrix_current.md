# Exact full-covariance moment transport and its degenerate ordered face

Date: 2026-10-30. Author: `/root`.
Status: exact Gaussian observation identities and a checked covariance-geometry
calculation. The source payment below is a conditional interface, with its
pointwise Schur estimate stated explicitly. No raw spatial trace is concluded.

This extends the coherent Gaussian moment calculation in
`geometry_coherent_gaussian_rank_rectangle.md`. It explains what keeping the
signed mixed derivative gains, and why the ordered spatial face still differs
from the usual kinetic cone.

## FCM1. Raw moments under a general scalar-block Gaussian covariance

Let mu_t be a finite actual kinetic law, and let

    S = [[e,b],[b,v]] tensor I_d,    e>0, v>0, ev-b^2>0.

Here S is the covariance, not half the covariance. Write y,a for the observed
position and velocity, x,w for the latent ones, and h(w)=(1,w). Define

    M_S(t,y,a)=integral h(w)h(w)^T G_S(y-x,a-w) mu_t(dx,dw),
    F_S,i=integral w_i h(w)h(w)^T G_S(y-x,a-w) mu_t(dx,dw).

Every velocity moment in these integrals is finite at a fixed observation point.
To integrate globally, the entropy used below is controlled through its scalar
00-entry and conditional covariance, not through an unassumed raw second moment.

The Gaussian score identity gives EXACTLY

    F_S,i=a_i M_S+b partial_(y_i)M_S+v partial_(a_i)M_S.   (FCM1)

The observed kinetic moment equation is therefore

    partial_t M_S+a.grad_y M_S
       +b Delta_y M_S+v sum_i partial_(y_i)partial_(a_i)M_S
          = C_S,                                        (FCM2)

where C_S is the actual collision applied to the entire test
`h(w)h(w)^T G_S(y-x,a-w)`. The raw feature itself is part of that test;
it is not held constant through a jump.

The covariance heat equations are

    partial_e M_S=(1/2)Delta_y M_S,
    partial_b M_S=sum_i partial_(y_i)partial_(a_i)M_S,
    partial_v M_S=(1/2)Delta_a M_S.

Thus FCM2 is equivalently

    (partial_t+a.grad_y+2b partial_e+v partial_b)M_S=C_S. (FCM3)

This is an exact identity for the unchanged actual law. It does not replace
the kinetic transport by operational-clock transport.

## FCM2. Entropy: retaining the signed mixed direction removes a debit

Put D=d+1, m=M_00, and, for `0<alpha<=1/D`, define

    f_alpha(M)=m^(1-D alpha) det(M)^alpha.

It is concave and homogeneous of degree one. On a positive definite matrix,
it equals `m det(Cov_M(w))^alpha`. The continuous positive-semidefinite extension
is used only after the differentiated identities have been justified by a
positive regularization with its equation retained.

For a fixed v let

    E_alpha(t,S)=v^(-d alpha) integral f_alpha(M_S) dy da,
    R_alpha(t,S)=mass(mu_t)-E_alpha(t,S).

Conditional covariance and the estimator a for w give

    integral m Cov(w | y,a) dy da <= v mass(mu_t) I_d.

This inequality follows by conditioning the error w-a, whose second moment is
the velocity-noise covariance v I_d, and subtracting the squared conditional
mean error. It does not require an original velocity second moment. AM--GM
and Jensen, with d alpha<=1, imply

    0<=E_alpha<=mass(mu_t),       0<=R_alpha<=mass(mu_t).   (FCM4)

At fixed v, applying the chain rule to FCM3 and integrating the free spatial
current yields

    (partial_t+2b partial_e+v partial_b)E_alpha
         =v^(-d alpha) integral Df_alpha(M_S):C_S.        (FCM5)

There is NO absolute mixed-current term in FCM5. Such a term appears only
after discarding the signed b derivative. At fixed finite center, spatial
cutoffs justify the free current, and the scalar/matrix entropy integrability
must be retained when subsequently removing the center cutoff. For laws with
the already justified global moments this is immediate; the general finite-mass
version requires that localization step, not a formal use of infinite raw
matrix mass.

If v is also varied, its extra derivative is

    partial_v E_alpha=(1/2)v^(-d alpha) integral
             sum_i B_f(partial_(a_i)M,partial_(a_i)M)
                           -(d alpha/v)E_alpha,          (FCM6)

where B_f=-D^2 f_alpha. This identifies the exact velocity backward-heat cost.

## FCM3. The collision sees the conditional velocity variance

Factor the joint observation kernel as

    G_S(y-x,a-w)
      =g_e(y-x) g_R2(w-a+(b/e)(y-x)),
    R2=v-b^2/e,
    a_tilde=a-(b/e)(y-x).                                (FCM7)

For each frozen latent x, its velocity Gaussian has variance R2 and center
a_tilde. A Gaussian projective test with feature (1,z), z=(w-a_tilde)/sqrt(R2),
has a positive full-rank gain after adding C0 R2^(-sigma/2) times the test.
One can prove this by retaining receiving velocities in a fixed unit ball,
using the stable lower kernel bound, and bounding the squared generator of
each Gaussian-linear feature by its carre du champ. Gaussian derivatives and
polynomial tails give the upper bound. This is the Gaussian counterpart of
CMR1; a full independent proof is recorded with the coherent Gaussian family.

In raw features this gain has a matrix metric centered at a_tilde. Summing
over latent x does not make that center constant. What survives is:

* the gain's 00-entry is comparable with its positive scalar weight;
* its conditional velocity covariance is at least c R2 I_d;
* its scalar weight dominates the observed Gaussian mass.

The second assertion follows by the covariance decomposition for a mixture:
average the within-component covariances and add the nonnegative covariance
of component means. It is R2, not v, that appears here.

The same observation pays the velocity Hessian. For each latent observation
term, the score derivative is `(w_i-a_tilde_i)/R2`. Matrix Cauchy--Schwarz
(or the Schur complement of its positive block moment matrix) gives

    sum_i (partial_(a_i)M) M^(-1)(partial_(a_i)M)
       <= integral |w-a_tilde|^2/R2^2 h(w)h(w)^T G_S mu.

The Gaussian polynomial in the integrand is dominated by the gain's stable
tail matrix. Consequently, if B denotes that unscaled positive gain,

    sum_i (partial_(a_i)M) M^(-1)(partial_(a_i)M)
                         <=C R2^(-1) B.                  (FCM8)

For H symmetric, q=H_00/m, K=M^(-1/2)H M^(-1/2), homogeneity gives

    B_f(H,H)=alpha f_alpha
       [tr((K-qI)^2)-alpha(tr(K-qI))^2]
       <=C_D alpha f_alpha [tr(K^2)+q^2].                (FCM9)

Moreover `q^2<=tr(M^(-1)H M^(-1)H)`, by the unit-vector quadratic form
after conjugating with M^(1/2). Combining FCM8--9 bounds the velocity heat
cost by `C alpha f_alpha R2^(-1) tr(M^(-1)B)`. The negative source term
contains `alpha f_alpha R2^(-sigma/2) tr(M^(-1)B)`. A decreasing v can thus
be paid at the level of this term provided

    |v'|<=c R2^(1-sigma/2).                               (FCM10)

This is a source-term payment interface, not by itself a complete entropy
inequality: the gain's 00-entry, the normalization derivative, scalar loss,
physical endpoints and the exact source coercivity must still be included.

## FCM4. The kinetic covariance cone satisfies the source geometry

Write k=2/sigma and h=T-t. The backward covariance curve

    v=A h^k,
    b=-A h^(k+1)/(k+1),
    e=2A h^(k+2)/((k+1)(k+2))                             (FCM11)

has `b'=v`, `e'=2b`, as required by FCM5. Its Schur complement is

    R2=v k/[2(k+1)]=v/(2+sigma).                          (FCM12)

The covariance is strictly positive for h>0. Since

    |v'|/R2^(1-sigma/2)
      =k A^(sigma/2) (2+sigma)^(1-sigma/2),

one sufficiently small fixed A pays FCM10. This curve approaches the full
kinetic zero-covariance corner. It does not hold a positive velocity
observation fixed while removing only spatial observation.

## FCM5. The ordered spatial face degenerates in a different metric

Try instead to end at pure velocity observation: e=b=0, v=v0>0. Keeping
the same additional kinetic covariance gives

    v=v0+A h^k,
    b=-v0 h-A h^(k+1)/(k+1),
    e=v0 h^2+2A h^(k+2)/((k+1)(k+2)).                    (FCM13)

Again e'=2b and b'=v, and S is positive definite for h>0. Direct expansion
at h=0 gives

    R2=v-b^2/e
      =A h^k [k/(k+2)]+o(h^k).                          (FCM14)

Indeed the coefficient is `1-2/(k+1)+2/((k+1)(k+2))=k/(k+2)`.
Thus R2/v tends to zero. The source sees a vanishing conditional velocity
variance even though the entropy normalization and retained velocity
observation remain at v0.

A coercivity estimate that uses R2 comparable with v on FCM11 cannot be
reused uniformly on FCM13. Replacing R2 by v in the positive-gain covariance
would be the precise invalid step. Conversely, normalizing by R2 loses the
uniform entropy bound FCM4, since the simple estimator controls covariance
only by v. This is an actual covariance-geometric explanation of the remaining
ordered-face problem, beyond the sign of a Young inequality.

## FCM6. Correct sign in the scalar Young rectangle

For reference, the coherent scalar inequality has the schematic form

    cU<=C alpha B+B r^sigma
       +C r^(1+sigma) sqrt[(-U_e)(2d alpha E-r U_r)],
    U_e<=0,  2d alpha E-r U_r>=0.

Young's inequality yields

    eta r U_r + C_eta r^(2+2sigma) U_e+cU
                                      <=C_eta alpha B+B r^sigma.

The heat derivative has a PLUS sign. Characteristics increase e as r
increases; going backward from (r0,e0) requires a positive heat margin
comparable with r0^(2+2sigma). An initially proposed minus-sign shortcut
was caught independently by `/root/clock_replica_regularization` before any
resolution claim and is withdrawn. The valid cone estimate does not pay
the zero-spatial-heat face at fixed r0.

## Remaining obligation

### Full-stable integration without an original velocity moment

For the full stable law, project only position onto a fixed flat torus and
replace the joint Gaussian by its periodization in the position variable:
`G_S^per(z,u)=sum_(n in Z^d) G_S(z+Ln,u)`. Keep the actual velocity, its full
jump law and its own history unchanged. This is a projection of the existing
law, not a Markovian replacement or suppression of large jumps. Each summand
satisfies FCM1 and all covariance heat identities. Thus the periodized
kernel does too. The mixture covariance formula retains the lower Schur
variance R2 in FCM7--8. Its velocity marginal remains the Gaussian of
variance v, so the estimator and integrated entropy bound FCM4 are unchanged.
At fixed velocity center, the free spatial current integrates to zero on
the torus. The remaining center passage uses the scalar entropy and
Gaussian error moment bounds from CGR, rather than a finite raw velocity
second moment. This provides the full-stable setting for the displayed
identities; the finite-moment construction obtained by suppressing large
jumps must not be combined with a full-stable lower gain without this repair.

Use the exact mixed-covariance direction, the actual gain and the matrix
posterior compatibility to control the degenerating ratio R2/v on FCM13,
or produce another estimate that reaches fixed positive velocity observation
with zero spatial blur. The exact current alone and the scalar coherent
heat inequality do not establish that passage.
