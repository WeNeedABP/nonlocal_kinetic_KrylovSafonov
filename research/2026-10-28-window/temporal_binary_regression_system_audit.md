# Independent audit of the temporal binary-regression identities

Date: 2026-10-28. Auditor: `/root/reset_trace`.
Candidate: `temporal_binary_regression_system.md`, TBR1--6,
Git blob `5cdf2d3b0e4ad31c7eae853d0fffbc2763effcdb`.
Conclusion: **NO_GAP_FOUND** for the exact identities, affine global estimate,
and fixed-degree local polynomial extension in their stated scope. The
transport remainder is unpaid for the target and is not discarded here.

## 1. Actual moment hierarchy and centered signs

Under the bounded-jump law, L1=LV=0 and L(V^2)=int w^2K=A_t with the displayed
strict structural lower and upper bounds. All velocity moments are finite
from compact initial data and bounded jumps. Therefore the three unweighted
moment equations and their tagged versions are exact. Multiplying by the
initial tag does not freeze or average away the actual predictable kernel.

I reconstructed the centered differentiation. In particular

    D_t c+2u_x c+e_x=-q h_x,
    D_t q+3u_x q+(J_3)_x=a,

and the n=2 color equation has precisely theta c_x, -J_3 h_x,
2c q_x/p, and the actual source a_1-ha. The binary covariance formula bounds
that last source by (a^*-a_*)p h(1-h). The binary-risk identity is
R_r'=-2 int c h_x, with no definite sign.

## 2. Affine regression and its collision sign

For z=c/q and L=I-h-z(V-u), the normal equations give <L>=<L(V-u)>=0.
The predictor is affine in the TRUE velocity, so L_K Pi=0 and its jump
square energy is exactly z^2 A_t. Thus the collision contribution is
+int a z^2; there is no extra coefficient covariance at affine degree.

As a direct check, differentiation of int c^2/q gives

    (int c^2/q)'=R_r'-2 int z e_x+int z^2[(J_3)_x-a].

Subtracting and integrating by parts gives

    F_r'=int a z^2-2 int z_x(e-zJ_3),

exactly as stated. This verifies the sign independently of the envelope
argument, including its positive homogeneous example.

When differentiating c and q in x, the derivatives of h and u vanish by
centering. Hence

    q z_x=<L(V-u) phi_r'/phi_r>.

There is no missing u_x term. Bounded score and two applications of Cauchy
then give the residual-dependent bound
|2z_xD_2|<=(2C_phi/r) f sqrt(M_4/q).

## 3. The global fourth-to-second posterior ratio

The unweighted version of NVC is legitimate: the mass comparison only needs
the p_tail increment moment, the selected-sign quadratic lower bound is
unchanged, and finite moments justify the unweighted quadratic test. Thus
q/p>=c r^[2/(1+sigma)] on a fixed positive-time interval, uniformly in x.

For the polynomial spatial kernel, its translation ratio and one compact
positive-probability phase event give p_r(t,x)>=c r^(p_tail) phi_r(x), for
ALL x. Joint exponential moments of X_t,V_t give the tail numerator at most
C r^(-p_tail) phi_r(x)e^(-cL). After division, posterior tails cost at most
C r^(-2p_tail)e^(-cL). Choosing a logarithmic threshold first controls the
posterior mean. Choosing a larger logarithmic CENTRAL threshold controls
the fourth central tail by c r^[2/(1+sigma)], hence by theta=q/p. On its
complement (V-u)^4<=L^2(V-u)^2. This proves M_4/q<=C[1+log(1/r)]^2, including
the asserted global-in-x scope. The final source now specifies the central
tail event explicitly.

Consequently the affine differential and integrated inequalities TBR4.6--7
follow with the stated logarithmic/r loss. For each fixed r and positive-time
strip, |z| is uniformly bounded by 1/(2sqrt(theta)); the mean and posterior
moment estimates control the affine regression flux by global finite velocity
moments. Smooth cutoff removal on the line is therefore legitimate, as are
the absolute integrability of the collision and transport terms. No uniform
bound as r decreases to zero is being silently used in that removal.

## 4. Fixed-degree polynomial extension

The actual velocity marginal has full topological support by the retained
stable-channel packet construction. Since phi_r is strictly positive, the
observed velocity posterior is equivalent to that marginal. Thus every
nonzero polynomial has strictly positive squared norm, and every finite-degree
Gram matrix is positive definite. Its local inverse and polynomial
coefficients can be differentiated using the local moment equations.

The local envelope identity is correct: time-coefficient derivatives are
orthogonal to the residual, and multiplication by V kills all spatial
coefficient derivatives except the leading one. The true collision term is
Gamma_K Pi_N-2L_N L_K Pi_N; its second term is present for N>=2.

For P(v+w)-P(v)=sum_(k=1)^N a_k w^k, the stable-lower quadratic form in these
coefficients is finite and positive definite. Evenness removes the linear
and every odd contribution to L_KP. The remaining even coefficients have
uniformly bounded multipliers on the finite mark range. Finite-dimensional
norm equivalence therefore proves |L_KP|^2<=C_N Gamma_KP, uniformly in the
actual state and kernel. Young's inequality gives exactly the displayed
half-energy minus 2C_N residual bound. No constant uniform in N follows.

Finally differentiating <L_N H_N>=0 yields
q_N(b_N)_x=<L_N H_N score>: the derivative of the monic H_N has degree at most
N-1, and lower coefficients are annihilated by orthogonality. Replacing
V^(N+1) by H_(N+1) in the other residual factor proves the transport ratio
bound TBR5.4. Its global integration is expressly not assumed without further
control; the local identity and compact-cutoff version are valid.

## 5. Remaining mathematical obligation

The actual positive quadratic collision source and fixed-degree covariance
absorption survive this audit. The logarithmic/r affine transport coefficient
is still too large for the currently available logarithmic noisy trace. At
higher degree the orthogonal-polynomial norm ratios and degree-dependent
collision constants remain to be controlled in one useful regime. Neither
this system nor its audit excludes the stable-law failure family yet.
