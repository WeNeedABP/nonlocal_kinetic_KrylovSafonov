# A super-Gaussian near-cap observer with an ordinary age clock

Date: 2026-11-18 UTC. Author: /root/native_current, following /root's
super-Gaussian proposal.
Identifier: **NSG31**, version 1.
Status: auxiliary full-mark sourcewise clock for 1<sigma<2;
independent audit requested. Its clock coefficient has not been
shown smaller than one. The true receiving ledger remains separate.

The exact compatible Gramian has insufficient transverse damping for a
radial super-Gaussian. A small signed change to its Lyapunov equation
repairs that issue while keeping every covariance positive. This note
proves a finite ordinary gamma/r clock, replacing FLC's power-logarithmic
clock in this declared near-cap setting. It does not claim that the
resulting gamma is integrable against a one-dimensional horizon measure.

## 1. Native premise and the exact scalar minimum

Use NFC31's unchanged CPB law and strict bounded common exponential h:

\[
 0<h\le1,\qquad bh\ge(q_0/2)A_h,\qquad q_0\le q\le q_1.
 \tag{NSG1}
\]

Fix an integer n>=2. Choose the positive cap slack eta from NFS28, so
that h>=a=(1+eta)^{-1} at every live source and the scalar function

\[
 H_\eta(\xi)=\inf_{\substack{q_0\le q\le q_1\\0\le x,y\le1+\eta}}
 \{q[e^\xi x^n+e^{-\xi}y^n-2-n(x+y-2)]
                          +q_0 n|x+y-2|\}             \tag{NSG2}
\]

satisfies

\[
 |H_\eta(\xi)|\le C\min(\xi^2,1),\qquad
 I_\eta=\int_{\mathbb R}H_\eta(s)|s|^{-1-\sigma}ds>0.
 \tag{NSG3}
\]

It is continuous and even. These are NFS28's exact scalar conclusions;
q may subsequently depend on the actual sender and mark.

For any positive observer with paired log ratios
R_+=exp(-b/2+xi), R_-=exp(-b/2-xi), b>=0, its complete physical/live
current has the lower scalar bound

\[
 {\cal T}\ge H_\eta(\xi)-C\min(b,1).                    \tag{NSG4}
\]

This is NFS's exact damping identity, not a local Taylor truncation.

## 2. A full stable estimate for radial super-Gaussian ratios

Fix p>2, put rho=(1+|u|^2)^{1/2}, and define

\[
 \phi(u)=\rho^p,\qquad
 \xi(u,w)=\tfrac12[\phi(u+Bw)-\phi(u-Bw)],\qquad
 b(u,w)=\phi(u+Bw)+\phi(u-Bw)-2\phi(u),
 \tag{NSG5}
\]

where B is any fixed full-column-rank 2d-by-d matrix. Let

\[
                    a_u=B^T\nabla\phi(u).
\]

Then there are positive constants c,C, depending only on the displayed
fixed parameters and B, such that

\[
 \int H_\eta(\xi(u,w))\,\nu(dw)
                 \ge c|a_u|^\sigma-C\rho^{-\sigma},    \tag{NSG6}
\]
\[
 \int\min(b(u,w),1)\nu(dw)
                         \le C\rho^{(p-2)\sigma/2}.    \tag{NSG7}
\]

Here and below nu(dw)=|w|^{-d-sigma}dw.

Proof of NSG6. Radiality gives the exact formula
xi=((A+z)^q-(A-z)^q)/2 with
A=rho^2+|Bw|^2, z=2u.Bw, q=p/2.
Consequently xi has the sign of a_u.w. On |Bw|<=rho/2,

\[
 \xi=(a_u.w)[1+O_p(|Bw|^2/\rho^2)] .                 \tag{NSG8}
\]

The error is uniform even when a_u.w is small: it is the symmetric
difference of the one-variable power, whose divided difference is
even in z. Globally,

\[
 |\xi|\le C|a_u.w|(1+|Bw|^2/\rho^2)^{(p-2)/2}.        \tag{NSG9}
\]

If a_u=0, radiality gives xi=0 for every w. Otherwise scale
v=|a_u|w. When |a_u|rho tends to infinity, NSG8 converges uniformly
to xi=hat(a_u).v on each fixed v ball. The small-v bound in NSG3 is
dominated by C|v|^2 on that ball, uniformly once |a_u|rho is large.
The negative part outside a large fixed ball is bounded by C|v|^{-d-sigma}.
The rotational projection identity and I_eta>0 therefore give, uniformly
in u and the direction of a_u,

\[
 \int H_\eta(\xi)\nu(dw)\ge c|a_u|^\sigma
             \quad\hbox{if }|a_u|\rho\ge M
\]

for one fixed M. One can first choose the outer ball from its integrable
tail, then a small inner ball from its quadratic bound, and finally use
uniform convergence on the intervening compact annulus. This avoids
assuming a differentiable optimizer in NSG2.

If |a_u|rho<=M, instead scale w=rho v. NSG9 and NSG3 give an integrable
lower bound C_M min(|v|^2,1) near zero and a constant bound at infinity.
Thus the integral is at least -C_M rho^{-sigma}. Enlarging C absorbs
c|a_u|^sigma<=cM^sigma rho^{-sigma}, proving NSG6.

Proof of NSG7. Convexity gives b>=0, and the Hessian formula for phi gives

\[
 b(u,w)\le C[\rho^{p-2}|w|^2+|w|^p].
\]

Split the minimum and use the stable scaling of each term. The first
integral is C rho^{(p-2)sigma/2}; the second is a fixed finite constant
because p>sigma. Since rho>=1, it is absorbed in the first. This keeps
every large mark.

Combining NSG4--7 proves the sourcewise complete-current estimate

\[
 \int{\cal T}\nu(dw)
       \ge c|B^T\nabla\phi(u)|^\sigma
                           -C\rho^{(p-2)\sigma/2}.    \tag{NSG10}
\]

## 3. A positive covariance with favorable transverse shape

Let the diagonal kinetic scaling and its constant generator be

\[
 S_r=\operatorname{diag}(r^{1+1/\sigma}I_d,r^{1/\sigma}I_d),
 \qquad A=\operatorname{diag}((1+1/\sigma)I_d,(1/\sigma)I_d),
 \qquad b_0=(I_d,I_d)^T .
\]

The standard controllability Gramian

\[
 \Gamma_0=\int_0^\infty e^{-As}b_0b_0^Te^{-As}ds
\]

is positive definite. Indeed a vector annihilating its integrand for
all s would annihilate two distinct exponential rates in each coordinate,
and hence would be zero. Set

\[
 \Gamma_\varepsilon
 =\Gamma_0-\varepsilon\int_0^\infty e^{-2As}ds.
 \tag{NSG11}
\]

For a sufficiently small fixed epsilon>0 this remains positive definite,
and exactly

\[
 A\Gamma_\varepsilon+\Gamma_\varepsilon A
                           =b_0b_0^T-\varepsilon I_{2d}.       \tag{NSG12}
\]

No positive-semidefinite sign is required of the right side. The
covariance S_r Gamma_epsilon S_r^T is positive for every r>0.
The observer is the probability density

\[
 G_r(Y)=
 {(\det S_r)^{-1}(\det\Gamma_\varepsilon)^{-1/2}\over Z_p}
 \exp[-\phi(\Gamma_\varepsilon^{-1/2}S_r^{-1}Y)] .
 \tag{NSG13}
\]

It has all polynomial moments and a standardized exp(c|u|^p) moment.

Use the future chart Xi_r(x,v)=(x+rv,v). A physical velocity jump
changes its argument by D_rw=(rw,w). In standardized coordinates this
is r^{-1/sigma}Bw, where

\[
 B=\Gamma_\varepsilon^{-1/2}b_0.
\]

Let u=Gamma_epsilon^{-1/2}S_r^{-1}Y and
Q=tr A=d(1+2/sigma). Direct differentiation at fixed Y gives

\[
 r\partial_r^{\rm shape}\log G_r
 =-Q+{p\over2}\rho^{p-2}
      (|B^Tu|^2-\varepsilon|\Gamma_\varepsilon^{-1/2}u|^2).
 \tag{NSG14}
\]

The material derivative of the free chart cancels before this shape
derivative is taken. Formula NSG14 has a favorable negative transverse
term, which the exactly rank-d compatible Gramian does not have.

## 4. The full current has an ordinary structural clock

Assume now

\[
                     1<\sigma<2,\qquad
                     p>{\sigma\over\sigma-1}.          \tag{NSG15}
\]

The physical stable scaling in NSG10 contributes a factor 1/r.
Subtract the exact shape derivative NSG14. After factoring Gh^n/r,
the resulting lower bound is

\[
\begin{split}
 Q
 &+c\rho^{(p-2)\sigma}|B^Tu|^\sigma
 -C\rho^{(p-2)\sigma/2}\\
 &-{p\over2}\rho^{p-2}|B^Tu|^2
 +{p\varepsilon\over2}\rho^{p-2}
                    |\Gamma_\varepsilon^{-1/2}u|^2 .
\end{split}                                          \tag{NSG16}
\]

This expression is bounded below by a finite constant -gamma.

To verify this uniformly, first consider
|B^Tu|^2<=(epsilon/2)|Gamma_epsilon^{-1/2}u|^2.
The last two terms then dominate c_epsilon rho^p-C_epsilon,
which absorbs the negative damping power because
p>(p-2)sigma/2.

On the complementary cone, |B^Tu|>=c_epsilon|u|.
The positive source score is therefore at least
c_epsilon rho^{sigma(p-1)}-C_epsilon, whereas all adverse shape
terms have order at most rho^p and the damping has lower order.
NSG15 gives sigma(p-1)>p, so this cone also has a finite lower bound.
The remaining compact region is bounded by continuity.

It follows that at every near-cap live source,

\[
 J_{\rm physical/live}-J_{\rm shape}
                   \ge-{\gamma\over r}Gh^n.            \tag{NSG17}
\]

This is a combined full-mark lower bound. It does not require separate
absolute integrability of a raw nonlocal logarithmic source.

Multiply by the actual nonnegative Brier first variations of the two
original-bit h^n populations and integrate. Euler's degree-one identity
gives the complete stopped inequality

\[
 \boxed{\qquad
 dE(t,T-t)\ge-{\gamma\over T-t}E\,dt-dD_{\rm rec}^{\,h^n}.
 \qquad}                                             \tag{NSG18}
\]

The receipt is the literal finite-removal Brier loss, bounded by the
actual removed h^n mass. It includes the cap, original-bit branch and
true box exits, counted once. No low live source remains because the
cap is an actual stopping rule. The law is the one on which NSG1 holds.

At each fixed classical stage and positive age floor all identities
can first be derived on finite mark annuli and compact output sets.
NSG10 and NSG16 control the combined negative part. The actual full
population-generator identity supplies the nonnegative receiving terms;
localization and monotone treatment of those terms give the stated
lower inequality. Polynomial output factors are integrable under the
standardized super-Gaussian when beta_i<=1 and h<=1.

## 5. Horizon averaging: exact sufficient coefficient, not an assertion

If a separate quantitative argument proved gamma<1 for one admissible
choice of the structural parameters above, independent horizons
T in a fixed interval [T_0,T_1] would pay the *unweighted* cap receipts.
Indeed multiplication of NSG18 by (T-t)^{-gamma} and integration gives

\[
 r_f^{-\gamma}E(T-r_f,r_f)
 \ge T^{-\gamma}E(0,T)
       -\int_0^{T-r_f}(T-t)^{-\gamma}dD_{\rm rec}^{h^n}(t).
\]

The same physical stop is independent of T. After horizon integration,
the receipt is at most

\[
 {T_1^{1-\gamma}\over1-\gamma}
                         D_{\rm rec}^{h^n}([0,T_1]).
 \tag{NSG19}
\]

SFC/NFC's vanishing original-law cap/branch/box mass would then suffice.
The observer's standardized super-Gaussian tail gives the same separated
fine-face argument as SFC, with exp(-cR^p) in place of exp(-cR).

The proof above supplies only gamma<infinity, **not** gamma<1. A finite
gamma/r clock by itself does not pay SFC's logarithmic receiving mass.
Nor does it cover sigma<=1, for which no finite p satisfies NSG15.
These are exact remaining obligations, not implicit parameter choices.

## Frozen sources and provenance

- NFC31 v1, native_common_fold_strict_curvature_near_cap.md,
  blob 56d129073524b79e267918b34ce2af341689fe97.
- NFS28 v1, product_near_cap_fractional_gaussian_score_reserve.md,
  blob 9495f8d5f316ed7a139eb4075090b355b61a8dbe; matching independent
  audit 3ccfb17c7f494ee78616703d65bea6612d786e3b, fully read.
- FLC28 v2, receiving_fractional_score_logarithmic_covariance_closure.md,
  blob 293c164493fe52c2a5ad313c9d32cfc1dc6e42a0.
- SFC31 v1, root_stopped_fold_original_law_brier_current.md,
  blob 24bd3f7d59611b6ee95cb570e597268a128a5a6a.

Parent supplied the super-Gaussian exponent proposal and the horizon
threshold. The transverse Lyapunov modification, nonlinear stable
projection estimate and complete sourcewise ordinary clock are derived
here. No numerical diagnostic is used in this proof.

