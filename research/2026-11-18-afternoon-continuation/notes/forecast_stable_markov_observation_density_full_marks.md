# SMD30 — Density and full-mark estimates for the subcritical stable observation channel

Date: 2026-11-18. Author: /root/forecast_energy.
Status: proved auxiliary construction and estimates, independent audit pending.
The endpoint-to-averaged entropy-production comparison is not proved here.

## 1. The exact channel symbol

Fix 0<sigma<beta<2, set p=beta/sigma>1, and write

\[
 N=\begin{pmatrix}0&I\\0&0\end{pmatrix},\quad
 M_r=e^{rN},\quad D_s=\binom{sI}{I}.
\]

Define the symmetric beta-stable characteristic exponent

\[
 I_r(\xi_x,\xi_v)=
 \int_0^r s^{p-1}|s\xi_x+\xi_v|^\beta\,ds .
\tag{1}
\]

The identity proposed by /root is exact:

\[
 \begin{split}
 J_r(\xi)
 &:=\partial_r I_r(\xi)-(N^T\xi)\cdot\nabla_\xi I_r(\xi)\\
 &=(p-1)\int_0^r s^{p-2}|s\xi_x+\xi_v|^\beta\,ds .
 \end{split}
\tag{2}
\]

Indeed N^T xi=(0,xi_x), and its contraction with the integrand gradient is the s derivative of |s xi_x+xi_v|^beta. Integration by parts gives (2). Its lower boundary vanishes because p>1. The formula is not to be evaluated at p=1 by simply deleting the integral: at that endpoint the lower boundary is |xi_v|^beta.

For each r>0, J_r is a nonnegative Levy symbol: it is a positive mixture of beta-stable symbols in the directions D_s. It is locally integrable in r at zero. An additive process with deterministic jump characteristics J_r and kinetic drift N therefore gives an inhomogeneous Markov channel

\[
 Y_r=M_r Z+\Xi_r,\qquad
 E e^{i\xi\cdot\Xi_r}=e^{-I_r(\xi)} .
\tag{3}
\]

The forward characteristic equation for its noise is exactly
partial_r I_r=(N^T xi) dot grad I_r+J_r. Multiplying I and J by a fixed a>0 gives the same construction.

This is an auxiliary observation channel. Its jumps are not substituted for the original physical row.

## 2. Scaling and nondegeneracy

Let

\[
 S_r=\operatorname{diag}(r^{1+1/\sigma}I,r^{1/\sigma}I),
 \qquad Q=d(1+2/\sigma).
\]

A change of variables gives

\[
 I_r(\xi)=I_1(S_r^T\xi).
\tag{4}
\]

Moreover I_1 is a continuous positive homogeneous function of degree beta, positive on every nonzero xi. If its integral vanished, s xi_x+xi_v would vanish on a positive interval, forcing both vectors to be zero. Compactness of the unit sphere yields

\[
 c|\xi|^\beta\le I_1(\xi)\le C|\xi|^\beta.
\tag{5}
\]

The resulting density g is smooth. Its scaled version is

\[
 G_{r,a}(y)=a^{-2d/\beta}r^{-Q}
 g(a^{-1/\beta}S_r^{-1}y).
\tag{6}
\]

Strict positivity and relative derivative bounds are established below by an explicit independent component.

## 3. Primary source used only for one constant-coefficient component

The needed external input is Hou and Zhang, *Heat kernel estimates for nonlocal kinetic operators*, arXiv:2410.18614v2, Theorem 1.1:
https://arxiv.org/html/2410.18614v2

For the ordinary constant-coefficient kinetic beta-stable density at a fixed positive time, their theorem bounds the density above and below by the same profile

\[
 {\cal N}_{d+\beta}(x,v)
 =(1+|(x,v)|)^{-(1+d+\beta)}
  \left(1+\inf_{u\in[0,1]}|x-uv|\right)^{1-d-\beta},
\tag{7}
\]

after the fixed kinetic scaling, and bounds every fixed spatial/velocity derivative by that profile. Only this time-homogeneous constant-coefficient theorem is used. Their remark about a possible time-dependent extension is not assumed.

## 4. Extraction of the legal component

Set c_0=2^{1-p}. Since s^{p-1}>=c_0 on [1/2,1],

\[
 I_1(\xi)=
 c_0\int_{1/2}^1|D_s^T\xi|^\beta\,ds
 +I_{\rm rem}(\xi),
\qquad I_{\rm rem}\ge0
\tag{8}
\]

as a sum of Levy symbols. The first component equals

\[
 c_0\int_0^{1/2}|D_u^T M_{1/2}^T\xi|^\beta\,du .
\]

Its random vector is therefore a fixed linear image, and a fixed scalar multiple, of the ordinary kinetic beta-stable noise on a half interval. Denote its density by g_0. The remainder in (8) is an independent stable random vector with some probability law rho, so

\[
 g=g_0*\rho.
\tag{9}
\]

The source theorem and fixed linear transformations imply

\[
 |D^k g_0(z)|\le C_k g_0(z)
\tag{10}
\]

for every fixed derivative order k.

The distance function in (7) is globally Lipschitz. Applying the triangle inequality to its two factors, in both directions, gives

\[
 {g_0(z+h)\over g_0(z)}
 \le C(1+|h|)^{2(d+\beta)}.
\tag{11}
\]

No asymptotic or off-cone restriction is imposed on z or h. Both estimates pass through the positive convolution (9):

\[
 \boxed{\quad
 |D^k g(z)|\le C_k g(z),\qquad
 {g(z+h)\over g(z)}
 \le C(1+|h|)^{2(d+\beta)}.
 \quad}
\tag{12}
\]

In particular g>0 everywhere, and the normalized logarithmic gradient and Hessian are uniformly bounded. The constants depend only on d,sigma,beta and the derivative order. This argument avoids needing heat-kernel bounds for the time-dependent weight s^{p-1} itself.

## 5. Full original sigma-mark inverse-power estimate

Let m>1 be fixed and satisfy

\[
 {2(d+\beta)\over m-1}<\sigma.
\tag{13}
\]

At an actual original physical row q(w), assume q(w)=q(-w) and
0<=q(w)<=Lambda. Fix any center y and set

\[
 R(w)={G_{r,a}(y-D_rw)\over G_{r,a}(y)}.
\]

Normalize h=a^{-1/beta}r^{-1/sigma}w. Since S_r^{-1}D_rw=D_1(r^{-1/sigma}w), the relative bounds (12) apply uniformly at every y.

For |h|<=1, Taylor's formula, the bounded logarithmic derivatives, and pairing w with -w give

\[
 \left|R(w)^{-1/(m-1)}
       +R(-w)^{-1/(m-1)}-2\right|\le C_m|h|^2.
\tag{14}
\]

For |h|>1, the reciprocal form of (12) gives

\[
 R(w)^{-1/(m-1)}
 \le C_m(1+|h|)^{2(d+\beta)/(m-1)}.
\tag{15}
\]

The small-mark integral is finite because sigma<2, and the entire large-mark integral is finite by (13). Rescaling therefore proves

\[
 \boxed{\quad
 \left|(m-1)\int
       [R(w)^{-1/(m-1)}-1]\,
        q(w){dw\over|w|^{d+\sigma}}\right|
 \le {C_{m,d,\sigma,\beta}\Lambda\,a^{-\sigma/\beta}\over r}.
 \quad}
\tag{16}
\]

The integral at small marks is the original even paired integral. No mark is deleted or replaced. The estimate is uniform in the output center and the actual sender row. It is valid for each fixed power in a positive taper expansion provided its smallest power satisfies (13).

The same proof, using the logarithmic version of (12), gives the absolute bound on the paired integral of log R:

\[
 \left|\int\log R(w)\,q(w)|w|^{-d-\sigma}\,dw\right|
 \le C\Lambda a^{-\sigma/\beta}/r.
\tag{17}
\]

For large marks, only the integrable growth C+C log(1+|h|) is needed in (17).

## 6. Noise moments and the observation part of a fine-face schedule

The beta-stable Levy measure of I_1 has finite angular mass. Its small-jump part has finite second moment, and the large-jump intensity has finite rho-moment for every 0<rho<beta. Splitting at unit jump size proves

\[
 E|\Xi_1|^\rho<\infty,\qquad 0<\rho<\beta.
\tag{18}
\]

One may choose rho strictly between sigma and beta. For a normalized-noise cutoff e^{kA}, Markov's inequality then gives a bad-noise mass at most C exp(-rho k A). At fine age r_f=exp(-sigma K A), the good physical velocity range is a fixed constant times exp(-(K-k)A), and the spatial range is smaller. Thus the observation part of the usual fine-copy argument allows

\[
 K-k>2,\qquad \rho k>\sigma\gamma K
\tag{19}
\]

when the current is weighted by r^{-gamma}. Such k,K exist whenever gamma<rho/sigma, and hence for every gamma<beta/sigma after choosing rho. The inequality beta>sigma creates a genuine range gamma>1 in this observation-tail calculation.

Equation (19) concerns only the observation's tail and geometry. The native raw tails, actual source, decision trim and all true receiving sinks still require their own already-declared ledger. No complete fine-face theorem for a new entropy loss is inferred from (18) alone.

## 7. Remaining exact gate

The Markov age derivative uses the positive mixture (2) of beta-stable directions D_s. Pure observation-noise dilation uses the endpoint direction D_r through partial_r I_r. A comparison between the corresponding optimized entropy productions is not supplied by (12) or (16).

In particular, a finite-shift triangle inequality for relative entropy cannot be assumed merely from the quadratic Gaussian Loewner comparison. That endpoint-to-average problem, and the full original native current, remain open. The contribution here is the exact channel verification and a complete, all-center, all-original-mark density estimate that makes its use analytically legal.
