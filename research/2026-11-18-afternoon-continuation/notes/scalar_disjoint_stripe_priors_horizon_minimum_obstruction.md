# PUR30 — Smooth disjoint priors do not repair the separately minimized HVP functional

Date: 2026-11-18 UTC. Author: /root/repository_identity.
Status: proved extension of the HGO30 observation obstruction; independent audit requested.

Sources: HGO30 v1 `b2d14ce1e6ba6ed45287030c72e78fe8a9043842`; HVP30 v2 `13ea526615e62a32e0ded1a95a449a7b86fa2fc0`. This is an obstruction to a weakened arbitrary-prior observation inequality, **not** to the actual common-height native current or to the repository's exact Hölder target.

The new point is that the two latent color measures can be smooth and have disjoint supports. Fine spatial stripes are invisible to a fixed positive Gaussian observation scale. This does not supply a genuine whole-future kinetic solution or an attainable CPB live population.

## 1. Smooth separated spatial stripes

Let \(n=2d\), \(1<\sigma<2\), \(p\in(0,1)\), and retain HGO's age band \(r\in[1,2]\). The original comparison Gaussians have covariance \(I_n\), means \(m_0=0\), \(m_1=e\), where \(e\) is one unit velocity direction.

Choose fixed nonnegative smooth 1-periodic functions \(a_0,a_1\), each of mean one, such that
\[
\operatorname{supp}a_0\subset(1/8,3/8)\pmod1,\qquad
\operatorname{supp}a_1\subset(5/8,7/8)\pmod1.
\]
For \(\epsilon>0\), define probability measures
\[
d\nu_i^\epsilon(z)
=\frac{G_{I_n}(z-m_i)a_i(x_1/\epsilon)}{Z_i^\epsilon}\,dz,
\qquad
Z_i^\epsilon=\int G_{I_n}(z-m_i)a_i(x_1/\epsilon)\,dz.
\tag{1}
\]
They are finite and \(C^\infty\), and their supports are disjoint with a spatial gap comparable to \(\epsilon\). No positive lower density is claimed.

The Fourier series of \(a_i\) is absolutely convergent with every polynomial Fourier weight. Since the \(x_1\) marginal of both Gaussians is \(N(0,1)\),
\[
Z_i^\epsilon=1+O(e^{-c/\epsilon^2}).
\tag{2}
\]
For small \(\epsilon\), these normalizations are uniformly bounded above and below.

## 2. Exact Gaussian conditioning gives uniform relative smoothing

Use the same pure Gaussian observation
\[
Y=M_rZ+N_{\Omega_r},\qquad
M_r(x,v)=(x+rv,v),\qquad
\Omega_r=\theta\Omega_r^0.
\]
Write
\[
\Sigma_r=M_rM_r^\top+\Omega_r,\qquad
P_r=M_r^\top\Sigma_r^{-1}M_r.
\]
For \(0<\theta\le\theta_0\), uniformly on \(r\in[1,2]\),
\[
c\theta I_n\preceq V_r:=I_n-P_r\preceq C\theta I_n.
\tag{3}
\]
The unmodulated conditional law of \(Z\) given \(Y=y\) is Gaussian with covariance \(V_r\) and an affine mean whose derivative with respect to \(y\) is uniformly bounded.

Let \(Q_{i,r}^\epsilon\) be the observed density of (1), and \(Q_{i,r}^G\) the corresponding unmodulated Gaussian observed density. Bayes' formula gives the exact factorization
\[
Q_{i,r}^\epsilon(y)=Q_{i,r}^G(y)A_{i,r}^\epsilon(y),
\qquad
A_{i,r}^\epsilon(y)
=\frac{E[a_i(Z_{x_1}/\epsilon)\mid Y=y]}{Z_i^\epsilon}.
\tag{4}
\]
If the conditional stripe-coordinate mean and variance are \(\mu_{i,r}(y)\) and \(v_r\), the numerator is
\[
\sum_{\ell\in\mathbb Z}\widehat a_i(\ell)
 \exp\left(2\pi i\ell\mu_{i,r}(y)/\epsilon
           -2\pi^2\ell^2v_r/\epsilon^2\right).
\]
This proves, for \(j=0,1,2\),
\[
\sup_{r,y}|D_y^j(A_{i,r}^\epsilon-1)|
\le C_j\epsilon^{-j}\eta_{\theta,\epsilon},
\qquad
\eta_{\theta,\epsilon}=e^{-c\theta/\epsilon^2},
\tag{5}
\]
after harmless changes of structural constants, whenever
\(\epsilon^2/\theta\) is sufficiently small. The normalizing error (2) is smaller than this bound. The estimate is GLOBAL in output; it is not weak convergence of a prior followed by an unproved conditional statement.

Only output derivatives are used. No uniform derivative in \(r\) of the conditional mean at unbounded \(y\) is asserted.

## 3. Active decisions and compressed profiles remain close globally

Put \(c_0=p,c_1=-(1-p)\). The geometric active decisions are
\[
b_{i,r}^\epsilon
=\left(Q_{1,r}^\epsilon/Q_{0,r}^\epsilon\right)^{c_i}
=b_{i,r}^G T_{i,r}^\epsilon.
\]
Equations (4)--(5) give
\[
|T_i^\epsilon-1|\le C_p\eta_{\theta,\epsilon},
\qquad
|D_y^jT_i^\epsilon|\le C_{p,j}\epsilon^{-j}
                      \eta_{\theta,\epsilon},\quad j=1,2.
\tag{6}
\]

Define the FULL-output HVP profiles
\[
C_i^\epsilon(z)=\int_1^2\int
G_{\Omega_r}(y-M_rz)b_{i,r}^\epsilon(y)\,dy\,dr.
\tag{7}
\]
For the Gaussian comparison, HGO gives
\[
C_i^G(z)=\int_1^2 A_i(r)e^{c_i z\cdot P_re}\,dr.
\]
Completing the Gaussian square in (7) writes \(C_i^\epsilon/C_i^G\) as an age average of a Gaussian average of \(T_i^\epsilon\). The shifted Gaussian mean is affine in \(z\), with uniformly bounded derivative. The age weights have exponential slopes \(c_iP_re\), uniformly bounded for \(r\in[1,2]\).

Differentiating a normalized positive age average therefore introduces only bounded covariances of those slopes. Using (6) gives
\[
\left|\log C_i^\epsilon-\log C_i^G\right|
\le C_p\eta_{\theta,\epsilon},\qquad
\left\|D_z^2(\log C_i^\epsilon-\log C_i^G)\right\|
\le C_p\epsilon^{-2}\eta_{\theta,\epsilon}
\tag{8}
\]
uniformly in ALL sending phases. In particular, both compressed profiles are finite and positive.

Let
\[
L_i^\epsilon(z,w)
=\frac12\log\frac{C_i^\epsilon(z+(0,w))
                         C_i^\epsilon(z-(0,w))}
                        {C_i^\epsilon(z)^2}.
\]
The bounded function and bounded Hessian in (8) imply
\[
|L_i^\epsilon-L_i^G|
\le C_p\eta_{\theta,\epsilon}
               \min\{|w|^2/\epsilon^2,1\}.
\tag{9}
\]
Its COMPLETE stable integral is at most
\[
C_{p,d,\sigma}\eta_{\theta,\epsilon}\epsilon^{-\sigma}.
\tag{10}
\]

## 4. The weakened HVP functional is still too small

Fix a constant original even row \(q_0>0\) and the same fixed
\(0<2\kappa/q_0\le1/2\). HVP's scalar minimized cost
\(\mathfrak f_{q_0,\kappa}\) is globally Lipschitz, with constant at most
\(q_0+2\kappa\), because its derivative ranges between \(q_0-2\kappa\) and \(q_0+2\kappa\).

Let \(\mathcal H_{\theta,\epsilon}\) be the separately minimized HVP right side for the actual striped priors (1), the actual compressed profiles (7), and their actual pair curvatures \(L_i^\epsilon\). HGO's uniform-in-\(z\) bound for \(L_i^G\), together with (9)--(10), gives
\[
\mathcal H_{\theta,\epsilon}
\le C\bigl[\theta^\sigma+
      \eta_{\theta,\epsilon}\epsilon^{-\sigma}\bigr]
        \sum_i\omega_i\int C_i^\epsilon\,d\nu_i^\epsilon.
\]
The last weighted mass is exactly \(\int_1^2E_r^\epsilon\,dr\le1\). Thus
\[
\boxed{\quad
0\le\mathcal H_{\theta,\epsilon}
\le C\bigl[\theta^\sigma+
      e^{-c\theta/\epsilon^2}\epsilon^{-\sigma}\bigr].
\quad}
\tag{11}
\]
The nonnegative lower bound follows from HVP's full-output constant-row Jensen cancellation plus its nonnegative curvature reserve. All terms are integrable here: the Gaussian comparison has at most linear paired curvature, and (9) is integrable. No fixed output cutoff cancellation is used.

The exponent restriction \(\sigma>1\) is the same as HGO's:
\[
\int_0^\infty\min(\theta^2s^2,\theta s)s^{-1-\sigma}\,ds
=C_\sigma\theta^\sigma.
\]
No lower-order extension is asserted.

## 5. The actual covariance debit remains order theta

For arbitrary smooth positive observed profiles, the geometric Gaussian covariance debit is exactly
\[
\mathcal D_r^\epsilon
=\theta p(1-p)r^{2/\sigma-1}
 \int (Q_{0,r}^\epsilon)^{1-p}(Q_{1,r}^\epsilon)^p
 \left|D_r^\top\nabla_y
        \log(Q_{1,r}^\epsilon/Q_{0,r}^\epsilon)\right|^2dy.
\tag{12}
\]
It follows by the ordinary integrated heat-chain identity. The relative Gaussian bounds (5) justify its integrations by parts.

For the unmodulated Gaussian pair, the directional score is the fixed vector \(e_v^\top P_re=e_v^\top e+O(\theta)\), with norm bounded below. Equation (5) perturbs it by at most
\(C\eta_{\theta,\epsilon}/\epsilon\), uniformly in output. The geometric overlap density is also changed by a relative \(1+O(\eta_{\theta,\epsilon})\) factor. Consequently,
\[
\boxed{\quad
\int_1^2\mathcal D_r^\epsilon\,dr\ge c_p\theta
\quad}
\tag{13}
\]
when \(\theta\) is small and \(\eta_{\theta,\epsilon}/\epsilon\) is sufficiently small.

Choose, for example, \(\epsilon=\theta\). Then the error in (11) is superpolynomially small, and
\[
\frac{\mathcal H_{\theta,\theta}}
 {\int_1^2\mathcal D_r^\theta\,dr}
\le C_p\theta^{\sigma-1}\longrightarrow0.
\tag{14}
\]
Therefore disjoint smooth latent color supports do not repair the false arbitrary-prior small-covariance inequality for the separately minimized HVP functional. If \(\theta\) is polynomially small in a large cutoff, a far allowance \(Ce^{-cX}\) cannot fill this polynomial deficit.

## 6. Optional local sharp-field embedding, with its actual height cost

The observation counterexample above does not require a height field. A scoped local embedding shows which further native hypothesis is absent.

Choose a fixed smooth periodic function \(\varphi\in[0,1]\), equal to zero on a neighborhood of \(\operatorname{supp}a_0\) and to one on a neighborhood of \(\operatorname{supp}a_1\), with fixed Lipschitz constant \(C_\varphi\). Let
\[
W_{\alpha,\epsilon}(x,v)
=cg+(1-2cg)\varphi(x_1/\epsilon),
\qquad g=\alpha A,\quad 0<c<1,\quad cg<1/4.
\tag{15}
\]
On the original color supports, the raw own and folded heights are both \(cg\). The field is smooth, bounded, and independent of velocity. At every sending point in those supports,
\[
(\partial_t+v\cdot\nabla_x)W=0,\qquad
\delta_w^2W=\delta_w^2H=R_w=0
\quad\text{for all velocity marks}.
\tag{16}
\]
In fact the velocity increments of the actual height are zero; the separately minimizing increments are not those of this field.

For the same-time kinetic gauge, let
\(\beta=\alpha/(1+\sigma)\). Its alpha-Hölder seminorm is bounded by
\[
[W]_{C^\alpha_\rho}
\le(1-2cg)(C_\varphi/\epsilon)^\beta.
\]
The sufficient condition
\[
2cA\ge\frac{\log(C_\varphi/\epsilon)}{1+\sigma}
\tag{17}
\]
makes this at most one, using \(\log(1-2cg)\le-2cg\). Choose
\(A\asymp\log(1/\epsilon)\) and \(\alpha A\to0\).

The height cost MUST remain explicit:
\[
H/\alpha=cA\asymp\log(1/\epsilon).
\]
For exponential scale \(\delta=c_0\alpha\), weighting these original priors by the actual sending height multiplies both by
\[
m_{\alpha,\epsilon}=e^{-cA/c_0}.
\]
All current and copy quantities above scale by this same positive factor, so their ratio is unchanged. This is not a bounded-\(H/\alpha\), bounded-\(U\), or fixed-coarse-supply counterexample. A further common scaling by \(A^{-1}\) makes the unnormalized own-error moment \(O(\alpha)\), but does not claim that the resulting subpopulation is attained from the prescribed initial sharp law.

The field (15) does NOT solve the homogeneous kinetic equation in the transition stripes or on an entire future strip, and no ancient spacetime modulus or LAB compact-live realization is claimed. The example isolates the insufficiency of disjointness and local sending identities; it does not bypass the actual future PDE.

## 7. Consequence for the remaining research gate

The true common-height native current retains more information than this minimized functional: its receiving increments have a one-sided range bound, are consistent along velocity fibers, and arise from the same evolving field. None of those restrictions is restored merely by requiring disjoint sending colors.

PUR therefore supports pursuing a stronger native functional that keeps the actual height-range or consistency reserve. It does not invalidate such a functional, and it does not resolve the unrestricted Hölder problem.
