# Signed weak-limit defects of the causal curvature product

Version KCW1, 2026-10-25. **Explicit auxiliary construction, author
checked.** This tests a proposed compactness shortcut, not the Holder
estimate. Even with smooth nonnegative causal velocity-concave functions,
bounded curvature products, uniform convergence, and uniform convergence
of the velocity derivative, the product

    D=(T Gamma)(-Gamma_vv),   T=partial_t+v partial_x,

need not converge weakly to the corresponding product of the limit.
The defect can have either sign. In particular ordinary weak lower
semicontinuity is not available from these hypotheses alone.

## KCW1 — A strictly admissible background on the packet region

Take0<=t<=1/2, |x|<=1, |v|<=1. Let

    rho(x)=sqrt(x^2+1/256).

Choose a smooth nondecreasing H with H=0 on(-infinity,0], H(r)=r for
r>=1/16, and H>=0. Define

\[
 \Gamma_0(t,x,v)=H(t-\rho(x))(1-v^2).
\]

It vanishes initially and near the spatial boundary, and is zero at the
velocity boundary. Also

\[
 T\Gamma_0=H'(t-\rho)(1-v\rho')(1-v^2)\ge0,
 \qquad -\Gamma_{0,vv}=2H(t-\rho)\ge0.
\]

On the compact box

    1/4<=t<=3/8,   |x|<=1/16,   |v|<=1/4,

both quantities have fixed strictly positive lower bounds: there H is
the identity, t-rho(x)>=1/4-sqrt(2)/16>0, and |rho'|<=1. The function
Gamma_0 itself is bounded below by a positive constant there.

Choose a nonzero real A in C-infinity with compact support in(-1,1),
and a smooth0<=chi<=1 with compact support in the interior of the stated
time-position box. All these choices remain fixed below.

## KCW2 — Velocity cells with kinetic-frequency oscillations

For integer N>=1 put

\[
 w={1\over4N},\quad n=w^{-3},\quad
 v_j=-{1\over4}+(2j-1)w,\quad j=1,\ldots,N.
\]

The intervals(v_j-w,v_j+w) partition(-1/4,1/4). The compactly supported
packets therefore do not overlap. For s in{-1,+1}, write

\[
 z_j=(v-v_j)/w,\quad
 \theta_j=n(x-v_jt)+s z_j,
 \quad
 P_N^s=\kappa w^2\chi(t,x)
          \sum_{j=1}^N A(z_j)\cos\theta_j,
 \quad \Gamma_N^s=\Gamma_0+P_N^s.                 \tag{KCW2.1}
\]

Here kappa>0 is fixed and sufficiently small, independently of N.
On a packet,

\[
 \begin{split}
 (P_N^s)_v&=\kappa w\chi(A'\cos\theta-sA\sin\theta),\\
 (P_N^s)_{vv}&=\kappa\chi[(A''-A)\cos\theta
                                      -2sA'\sin\theta],\\
 T P_N^s&=-\kappa\chi zA\sin\theta
                 +\kappa w^2(T\chi)A\cos\theta.
 \end{split}                                          \tag{KCW2.2}
\]

The last line uses T theta=n(v-v_j)=w^(-2)z. The velocity phase
s z has no t or x derivative and therefore does not change this factor.

All second-velocity and transport perturbations are bounded by C kappa.
Choosing kappa below a fixed fraction of the background margins makes

    Gamma_N^s>=0,  T Gamma_N^s>=0,  -(Gamma_N^s)_vv>=0

for every N and either s. Outside the packet box the background is
unchanged. All boundary values are therefore retained. The functions are
smooth on the closed kinetic box, because A and chi vanish smoothly at
their support boundaries. Moreover

\[
 \Gamma_N^s\to\Gamma_0,\qquad
 (\Gamma_N^s)_v\to(\Gamma_0)_v
                    \quad\hbox{uniformly},       \tag{KCW2.3}
\]

and both T Gamma_N^s and (Gamma_N^s)_vv are uniformly bounded.
Consequently0<=D_N^s=(T Gamma_N^s)(-(Gamma_N^s)_vv) is uniformly bounded.

## KCW3 — Exact weak defect and its sign

Let D_0=(T Gamma_0)(-Gamma_0_vv). The linear oscillatory terms in
D_N^s-D_0 converge weakly to zero. This can be checked by integration
by parts once in x against a smooth compactly supported test: the
frequency is n, all x-derivatives of the amplitudes are uniformly
bounded, and the total length of the velocity cells is1/2. The terms
containing w^2 T chi also vanish uniformly after integration.

The remaining quadratic term on a packet is

\[
 - (T P_N^s)(P_N^s)_{vv}
 =\kappa^2\chi^2 zA[(A''-A)\sin\theta\cos\theta
                              -2sA'\sin^2\theta]+o(1)
                                                        \tag{KCW3.1}
\]

in the weak-integral sense. The first oscillatory product averages to
zero, and sin^2 averages to1/2. For a smooth test zeta(t,x,v), the cell
sum is then a Riemann sum. Since each cell has length2w,

\[
 {1\over2}\int_{-1}^1[-s zA(z)A'(z)]\,dz
             ={s\over4}\int_{-1}^1 A(z)^2\,dz.
\]

Therefore

\[
 D_N^s\rightharpoonup
 D_0+s\kappa^2 c_A\chi(t,x)^2
                  1_{\{|v|<1/4\}},\qquad
 c_A={1\over4}\int_{-1}^1A(z)^2\,dz>0.           \tag{KCW3.2}
\]

The same convergence follows against continuous compactly supported
tests by density, because D_N^s are uniformly bounded. For s=+1 the
defect is positive; for s=-1 it is negative. With a nonnegative test
supported where chi is positive, the latter gives

    lim integral zeta D_N^- < integral zeta D_0.

Thus weak lower semicontinuity fails as well as weak continuity.
Nonnegativity of the limiting density is automatic from D_N^s>=0 and
is also ensured directly by the small fixed choice of kappa.

## Scope

This construction does not make integral D_N tend to zero while keeping
a positive limit height, and it does not refute every coercive geometric
estimate. The background product remains positive. Nor are these functions
claimed to solve the target equation with a uniform source.

Its conclusion is narrower: a compactness proof for a causal curvature
budget cannot assume weak continuity or ordinary lower semicontinuity
from uniform convergence, velocity concavity, causal monotonicity, and a
uniform product bound. The mixed kinetic derivative has a real signed
defect. Any argument using a stronger envelope/PDE structure must prove
the additional compactness or sign mechanism explicitly.
