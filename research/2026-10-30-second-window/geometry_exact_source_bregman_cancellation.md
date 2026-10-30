# Exact source cancellation as a translated matrix Bregman difference

Date: 2026-10-30. Author: `/root/matrix_source_trace`.
Status: proved finite-annulus identity and a structural O(alpha) negative
source bound, valid for every full Gaussian covariance. The identity retains
one actual prior and every row coefficient. The infinite-activity signed
integral is the remaining obligation; its two nonnegative terms must not be
integrated separately without an additional estimate.

This note refines FCM's scalar-mass cancellation. It neither replaces the
conditional Schur variance by its marginal variance nor pays the ordered
spatial face.

## SBC1. The homogeneous matrix tangent deficit

Write D=d+1 and let

    f_alpha(M)=M_00^(1-D alpha) det(M)^alpha,
    0<alpha<=1/D,

on positive definite matrices. Put

    D_alpha(M,N)=Df_alpha(M)[N]-f_alpha(N).

Concavity and degree-one homogeneity imply D_alpha(M,N)>=0. If

    lambda M<=N<=Lambda M,

then, with r=Lambda/lambda, a structural constant gives

    0<=D_alpha(M,N)<=C_(d,lambda,Lambda) alpha f_alpha(M). (SBC1)

Here the dependence on lambda,Lambda is their stated fixed dependence,
not a scale-dependent coefficient regularity assumption. To check the
estimate, set c=N_00/M_00 and A=M^(-1/2) N M^(-1/2). Then c lies in
[lambda,Lambda], all eigenvalues of A/c lie in [r^(-1),r], and

    D_alpha(M,N)/f_alpha(M)
      =c{1+alpha[tr(A/c)-D]-exp[alpha log det(A/c)]}.

The inequality exp(z)>=1+z bounds this by

    alpha c sum_j [ell_j-1-log ell_j],

where ell_j are the eigenvalues of A/c. They lie in a fixed compact
positive interval, so this is bounded by C alpha. In particular the
entire tangent deficit, including its scalar-entry term, is small with
alpha. Bounding the mass entry and inverse-matrix term separately would
lose that cancellation.

## SBC2. One row coefficient and an exact velocity translation

Let mu be any finite actual phase law, periodizing only x if needed, and
fix one positive covariance

    S=[[e,b],[b,v]] tensor I_d.

Use FCM's raw Gaussian moment matrix M=M_S(mu). For a fixed jump vector
w, let k_w(x,u)=k(t,x,u,w), with lambda<=k_w<=Lambda, and define

    N_w=M_S(k_w mu).

Thus lambda M<=N_w<=Lambda M. Let T_w=[[1,0],[w,I_d]], so that
(1,u+w)=T_w(1,u). The receiving moment matrix for this jump is exactly

    G_w(y,a)=T_w N_w(y,a-w) T_w^T.                      (SBC2)

This identity keeps the raw feature inside the actual jump. It does not
freeze that feature or transport the row coefficient to a receiving
state. It follows by writing the receiver as (x,u+w) in the defining
Gaussian integral.

The determinant of T_w is one and its first row is (1,0). Consequently

    f_alpha(G_w(y,a))=f_alpha(N_w(y,a-w)),
    integral f_alpha(G_w) dy da=integral f_alpha(N_w) dy da. (SBC3)

These equalities hold for the general correlated Gaussian covariance S,
including the ordered-face curve in FCM13.

## SBC3. Exact signed source identity

For one jump vector, the observed raw matrix collision is G_w-N_w.
SBC3 gives the exact center-integrated identity

    integral Df_alpha(M)[G_w-N_w]
      =integral D_alpha(M,G_w)-integral D_alpha(M,N_w).  (SBC4)

All integrals here are in y,a. At interior positive observation
parameters, the negative term is finite by SBC1 and the FCM entropy
bound. The positive term is allowed to be positive infinity; in that
case the identity is understood through its nonnegative truncated
integrals. For applications requiring a finite differentiated identity,
first retain ordinary finite physical/observation rectangles and the
corresponding source integrability assumptions. Gaussian center cutoffs
are removed using the normalized scalar entropy bound, and the positive
term is retained by Fatou.

Normalize by v^(-d alpha), exactly as in FCM. For a finite symmetric
annulus A={delta<|w|<R}, write

    nu(dw)=|w|^(-d-sigma)dw,
    C_A=integral_A (G_w-N_w)nu(dw).

The entropy source is therefore

    v^(-d alpha) integral Df_alpha(M)[C_A]
      =integral_A [P_alpha(S,w)-Q_alpha(S,w)]nu(dw),    (SBC5)

where P and Q are the normalized first and second nonnegative tangent
deficits in SBC4. They use the SAME actual prior mu and the actual
coefficient k_w. In particular

    0<=Q_alpha(S,w)<=C alpha mass(mu),
    v^(-d alpha) integral Df_alpha(M)[C_A]
                >=-C alpha mass(mu)nu(A).              (SBC6)

This is an O(alpha) lower bound for the concave entropy source, or an
O(alpha) upper bound for its rank-defect source. It is uniform in the
full covariance S and requires no bound on the ratio (v-b^2/e)/v.
It uses no source--receiver symmetry and no derivative of the row.
For an increment-even row one may average the w and -w versions before
integrating, preserving the exact centered-jump convention.

## SBC4. Relation to the positive full-stable gain

Let q=v-b^2/e and write the full Gaussian source as

    C=q^(-sigma/2)(B-C0 M),

as in FCM, with B positive. Its scalar entry b=B_00 satisfies

    integral b=C0 mass(mu).

At a positive observed matrix let u_M,u_B be the conditional velocity
means, Sigma_M,Sigma_B their covariance matrices, m=M_00, and

    z=(det(Sigma_M)/v^d)^alpha,
    D_B=tr(Sigma_M^(-1)Sigma_B)
                +(u_B-u_M)^T Sigma_M^(-1)(u_B-u_M).

Differentiation, followed by exact scalar-mass cancellation, gives

    source(R_alpha)
      =q^(-sigma/2){C0 integral m z
                    -integral b z [1-d alpha+alpha D_B]}. (SBC7)

Indeed tr(M^(-1)B)=(b/m)(1+D_B). Formula SBC7 is the precise version
of the cancellation that is lost if b and the inverse-matrix term are
bounded separately. The positive-gain lower covariance is still only
Sigma_B>=c q I. The equality integral b=C0 mass by itself gives no
pointwise comparison between b z and C0 m z.

SBC5 offers a second exact expression for the same source before the
full-stable limit. It packages scalar cancellation and the coefficient
tilt into nonnegative translated tangent deficits. It does not establish
joint convexity or heat monotonicity of these two-variable deficits;
neither property has been assumed.

## SBC5. The exact remaining infinite-activity task

The total stable mass nu({0<|w|<1}) is infinite. Hence SBC6 cannot be
summed down to zero, and the separate P and Q integrals in SBC5 may
both be infinite. The centered signed difference may nevertheless be
finite. To use it at the ordered spatial face, one needs a quantitative
bound on its actual-law, time-integrated negative part that preserves
the cancellation as w decreases to zero. An O(alpha) estimate times
the full jump rate is not such a bound.

The fact that Q_alpha is bounded and small with alpha is a useful
coefficient-potential normalization. A proposed covariance or scale
telescope must additionally handle that k_w changes with w and that the
prior evolves under those same coefficients. Frozen-prior rectangle
obstructions remain relevant to any claim based on geometry alone.
No raw spatial trace or solution of the exact Holder target is claimed.
