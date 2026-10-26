# Independent audit of the two-phase-atom passive rectangle

Date: 2026-10-26. Reviewer: `/root/entropy_flux`.
Frozen source: `two_phase_atom_passive_rectangle_20261026b.md`, blob
`f3a915c0ceb6a9ef3b01e841da7ea5dbfffa336f`.
Outcome: NO_GAP_FOUND in TPA1--5, including all 0<alpha<1 and the stated
vector-valued extension. This is an independent reconstruction of this
source, not a coauthor review. Its abstract copied-covariance premise and
its two-state-prior scope are essential and retained.

## Gaussian binary estimate

For two Gaussian translates with common positive covariance Sigma and
midpoint zero, the log odds is ell+beta dot o, with
beta=Sigma^(-1)delta and D=delta^T Sigma^(-1)delta. Along a velocity
increment j the second derivative of psi_i=2i m-m^2 is bounded by
C|beta_v dot j|^2, since the scalar logistic derivatives involved are
bounded. Oddness of the Lipschitz jump map gives zero mean, so centered
Taylor expansion gives Cq|beta_v|^2. No derivative of the map is used.

The classification-loss argument is valid: under the correct label,
the Gaussian part of the signed logit has mean D/2 plus the fixed
log-prior term, and variance D. The added signed scalar jump has a
Gaussian radial tail because |T(B_q)|<=L_*|B_q|. Splitting at a fixed
fraction of D bounds both pre- and post-jump losses by
C exp[-cD^2/(D+q|beta_v|^2)]. Bounded D is covered by increasing C;
V=|beta_v|^2=0 gives exactly zero first variation.

For V>0 the small-q integral is bounded by integrating
min(CqV,C exp(-cD/2)) over the whole positive half-line, giving
CV^alpha exp[-c(1-alpha)D/2]. On q>=D/V the remaining exponential is
at most exp[-cD^2/(2qV)], whose full q^(-1-alpha) integral is
C(V/D^2)^alpha. This verifies TPA2.5 for every D>0 and arbitrary
measurable dependence of the permitted map on q.

## Exact stable-clock regression moment

Direct inversion of C=[[M2,-M1],[-M1,M0]] gives, for delta=(x,v),

    beta_v/D=(M1 x+M2 v)
             /(M0|x|^2+2M1 x dot v+M2|v|^2)
            =(int u(x+uv)dS)/(int |x+uv|^2dS).

The factor 2a and the determinant cancel exactly. This remains a vector
identity in every stated dimension; replacing the numerator by a scalar
condition-number bound would not prove the needed result.

Let F(u)=x+uv, Q=int |F|^2dS, and A=int |F|^(2alpha)du. Poisson Campbell
and 1/Q=int_0^infinity exp(-tQ)dt yield

    E[(int g dS)/Q]
      = c_alpha Gamma(1-alpha) int_0^infinity
           exp(-k_alpha A t^alpha)t^(alpha-1)dt
                    int g|F|^(2alpha-2)du
      = [int g|F|^(2alpha-2)du]/A.

The cancellation uses alpha*k_alpha=c_alpha Gamma(1-alpha), so there
is no missing alpha factor. All interchanges are nonnegative. For
nonzero delta the affine vector F has at most one zero, a deterministic
Lebesgue-null set containing no clock atom almost surely. Q>0 almost
surely because F is nonzero on an interval of positive length.

For p=2alpha>=1, the clock weights q_j|F(u_j)|^2/Q sum to one.
Convexity of the Euclidean p-power applies to their vector average and
the choice g=u^p|F|^(2-p) makes the Poisson numerator exactly int u^pdu.
Thus E|beta_v/D|^p<=C/A.

For 0<p<1, triangle inequality first bounds the first moment by
[int u|F|^(p-1)du]/A. Normalize |delta|=1. If |v|<=1/2 then
|F|>=sqrt(3)/2-1/2. Otherwise projection onto v/|v| has slope at least
1/2. Because p-1<0, its absolute scalar affine value to the power p-1
is an UPPER bound for |F|^(p-1), and it is uniformly integrable since
p-1>-1. Concave Jensen then supplies the p-moment. The projection
inequality direction and the integrability at a possible root are both
correct.

Finally A>=c_p|delta|^p follows from the positive quadratic form
int_0^1|x+uv|^2du and the bound |F|<=sqrt(2)|delta|. Homogeneity gives
E|beta_v/D|^p<=C|delta|^(-p) in both regimes. At p=1 the convex case
already applies, so there is no endpoint gap at alpha=1/2.

The other moment E|beta_v|^p<=C|delta|^p uses the negative moments of
lambda_min(C). They can be reconstructed without a condition-number
moment: retain clock masses on two separated subintervals of [0,1].
Their rank-one directions have uniformly separated angles, so
lambda_min(C)>=c min(S(I1),S(I2)). Positive stable increments have every
negative moment by their Laplace transform; the same follows for that
minimum. Tensoring with I_d does not change this least eigenvalue.

## Full rectangle and scope

The kinetic stable scaling sends delta to
(h^(-1-1/(2alpha))x,h^(-1/(2alpha))v) and q to h^(1/alpha)k.
It preserves oddness and the Lipschitz bound of the rescaled jump maps,
and gives dh nu(dq)=c_alpha(dh/h)k^(-1-alpha)dk. The logarithmic slope
of the rescaled separation norm lies between 1/(2alpha) and
1+1/(2alpha), uniformly in its changing phase direction. The integral
of min(r^(2alpha),r^(-2alpha))dr/r is finite, with the stated constant
after this change of variables. The positive amplitude average is finite.

Two arbitrary real labels multiply the result by their squared
difference: the constant and linear parts cancel because the passive
channel preserves total mass and total attached label. Coincident phase
states have constant pre-posterior and exactly zero first variation,
even if their latent-label endpoint channels differ.

This checks the complete two-state theorem. It does not authorize
averaging it over pairs inside a many-state posterior, replacing the
copied covariance by a different geometry, or removing physical-time,
local-exit and original-process obligations from the target argument.
