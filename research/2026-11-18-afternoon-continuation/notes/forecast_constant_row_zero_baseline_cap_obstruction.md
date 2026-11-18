# CCO30 — A constant-row obstruction to a uniform small-power capped clock

Date: 2026-11-18. Author: /root/forecast_energy.
Status: proved auxiliary countertest, independent audit pending.
This concerns the proposed cap extension of DFG28, not the original Hölder target.

## 1. The cap

For 0<p<=1/2 and fixed 0<epsilon<1/4, set
h_p(u)=[u(1-u)]^p. Define h_{p,epsilon} by h_p on [epsilon,1-epsilon], by the line h_p(epsilon)u/epsilon on [0,epsilon], and symmetrically near one.

The function is concave, has exact zero endpoints, and has bounded first variations. Its derivative drops at epsilon by

\[
 J_{p,\epsilon}
 ={h_p(\epsilon)\over\epsilon}-h_p'(\epsilon)>0.
\]

As p tends to zero with epsilon fixed, the capped function tends to
min{1,u/epsilon,(1-u)/epsilon}. This is not the constant degree-one mass functional obtained from the untruncated raw power.

## 2. Exact periodic calibration

Normalize a spatially homogeneous velocity period to total observed density one and take

\[
 u(v)=\epsilon+b\cos(nv),\qquad 0<b<\epsilon/4.
\]

Let F_p(b) be the period average of h_{p,epsilon}(u). Since only the left cap can be crossed,

\[
 \lim_{p\downarrow0}F_p(b)=1-{b\over\pi\epsilon},
 \qquad
 \lim_{p\downarrow0}F_p'(b)=-{1\over\pi\epsilon}.
\tag{1}
\]

These are dominated-convergence identities: on cos(nv)<0 the limiting function is 1+(b/epsilon)cos(nv), while on cos(nv)>=0 it is one. Its derivative in b is bounded uniformly for p in (0,1/2] at this fixed epsilon.

Take the original row to be the SAME constant lambda for both colors, with stable Fourier multiplier -lambda c_{d,sigma}|k|^sigma. Use the actual DFG backward Gaussian covariance at age r=1 and physical time s=0. Its velocity block derivative contributes -theta partial_v^2. Thus the observed oscillatory amplitude satisfies, instantaneously,

\[
 b'=(\theta n^2-\lambda c_{d,\sigma}n^\sigma)b.
\tag{2}
\]

Choose n so that the parenthesis is strictly positive, which is possible because sigma<2. Then the complete physical-plus-copy current obeys

\[
 \lim_{p\downarrow0}E_p'
 =-{(\theta n^2-\lambda c_{d,\sigma}n^\sigma)b
       \over\pi\epsilon}<0.
\tag{3}
\]

For the Gaussian observation, b is the initial modulation times the fixed positive damping factor exp(-Gamma_vv n^2/2). It may be very small, but it is independent of p and nonzero.

Therefore no inequality

\[
 E_p'\ge-Cp\,E_p/r
\tag{4}
\]

can hold for these caps with theta and C independent of p, even after dropping every retained positive Fisher term. In (3) the adverse current stays strictly negative, while the right side of (4) tends to zero.

## 3. Finite Euclidean priors, without a velocity torus

The periodic computation is a limit of legal finite positive priors on R^(2d). Let rho_R be a centered Gaussian phase density with covariance R^2 I, and set

\[
 d\mu_1=\rho_R(z)[\epsilon+\delta\cos(nv_1)]\,dz,
 \qquad
 d\mu_0=\rho_R(z)[1-\epsilon-\delta\cos(nv_1)]\,dz,
 \quad 0<\delta<\epsilon/4.
\tag{5}
\]

Their total is rho_R and both are positive. After convolution with the actual fixed Gaussian covariance Gamma, conditional Gaussian integration gives

\[
 {P_1\over P}
 =\epsilon+\delta\exp[-\tfrac12 k^T
      R^2\Gamma(R^2I+\Gamma)^{-1}k]\,
      \cos(k_R\cdot y),
\]

where k=n e_{v_1} and k_R=(I+Gamma/R^2)^(-1)k. The amplitude tends to b=delta exp(-k^T Gamma k/2), and k_R tends to k. Broad Gaussian averages of the periodic functions converge to their period averages.

The complete stable current also converges. For any broad smooth Gaussian P_R and fixed k,

\[
 \|L_\sigma(P_R e^{ikv})
       +c_{d,\sigma}|k|^\sigma P_R e^{ikv}\|_1\to0.
\tag{6}
\]

To verify (6), use the paired product identity. Its commutator has L1 bound controlled by the stable integral of

\[
 \min(C|w|^2/R^2,4)
 +\min(C_k|w|,1)\min(C|w|/R,2).
\]

The integral tends to zero for every sigma<2: it is O(R^(-sigma)) for sigma<1, O(log R/R) at sigma=1, and O(R^(-1)+R^(-sigma)) for sigma>1. The extra broad-envelope second derivatives in the Gaussian copy term also vanish in L1.

At fixed epsilon the capped first variations are uniformly bounded for 0<p<=1/2. Hence these L1 current limits pass through the actual first-variation pairing. This proves (3)--(4) for finite Euclidean priors by first taking R large. The same calculation holds for the genuine kinetic free-coordinate marks at s=0; the broad spatial envelope removes no mark or transport term.

Compactly supported finite priors can also approximate (5), at fixed parameters, because the capped first variations and the Gaussian backprojected tests are bounded.

## 4. Exact scope

This disproves the proposed extension with the SAME type of DFG constants uniform in p. It does not exclude every conceivable p-dependent covariance choice; the Gaussian attenuation in b matters if theta is subsequently allowed to shrink with p. Root's independently derived correlated-rate finite-atom obstruction addresses a stronger rate issue.

Nor is this an original native ancient-field counterexample. It is a legal conservative colored-law calibration that any claimed arbitrary-prior capped DFG theorem must pass.

Sources: DFG28 6c45f5ef67f64b5b5614a29d4c998a536cff4dde; GFC28 2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd.
