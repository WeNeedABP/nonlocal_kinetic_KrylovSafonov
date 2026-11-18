# Quantitative thin-tube exclusion from actual jump escape

**TGE30 v2, 18 November 2026.** This note extends JEP30 from exact conditional graphs to quantitative occupation of thin tubes around prescribed material-regular graphs or affine hyperplanes. **No monokinetic or hyperplane-support assumption is needed.** The source is gated by the actual pre-jump distance to the tube. Successful escape intervals exclude every later eligible sender and pack across all radii.

For a critical kinetic material modulus, the tube mass is at most a structural multiple of `1/log(1/epsilon)`. For the logarithmic endpoint of JEP30 it is at most a structural multiple of `1/log log(1/epsilon)`. The argument also permits an actual predictable live-population gate, while retaining the original un-stopped future after each real jump.

This is a proper-class auxiliary theorem. A uniform material modulus for the conditional covariance planes of arbitrary target laws is not proved.

Version 2 makes the restriction E contained in K explicit in the PWI consequence (22)--(23), as requested by independent review. The proof and numerical estimates are unchanged from v1, blob `7c89f9a193acda45b5f6fcdb7a6a1d0f3f5fd4ea`.

**Exact source:** JEP30 v2, blob `ee2cc5575d57d705d54e0a8999ab05e560e390d3`; independent audit COM-JEP30-A2, blob `2211ac8e1f51100c643fcf0a9ab0a1f4c9c8a70d`. The compensated-integrability corollary uses PWI, blob `1d762b3b0f152ea96e8d4ef8a0125599f144223c`. The new quantitative source gate and its estimates are proved below.

## 1. Original law, live weights, and scalar tube mass

Let `(X,V)` be a genuine conservative scalar kinetic law on `[0,H]`, with `X'=V`, càdlàg velocity, zero symmetric-truncation drift, no continuous velocity martingale part, and original predictable even stable density

\[
 q_t(w)|w|^{-1-\sigma}\,dw\,dt,\qquad
 \lambda\le q_t(w)\le\Lambda,\quad0<\sigma<2.
 \tag{1}
\]

Let `K` be compact in `(0,H) times R`. Let `b:K->R` be Borel and bounded by `M>=1`. Extend it measurably off `K`.

An optional live-population weight `J_t in[0,1]` is predictable. In particular it can be the actual pre-exit indicator of a genuine stopping experiment. It does not change the law or the post-mark continuation. Write

\[
 \rho(A)=E\int_0^H1_A(t,X_t)\,dt,
 \quad
 g_\varepsilon^J(K)
 =E\int_0^H
    J_t1_K(t,X_t)1_{\{|V_t-b(t,X_t)|\le\varepsilon\}}\,dt.
 \tag{2}
\]

Use `g_epsilon(K)` when `J=1`. At ordinary times `V_t` may be replaced by `V_{t-}`. In particular the source gate in (2), with `V_{t-}`, is predictable.

Define the same material modulus as JEP30:

\[
 \Omega_K(a,c)
 =\sup\{|b(s,y)-b(t,x)|:
  (t,x),(s,y)\in K,\ 0<s-t\le a,\
  |y-x-b(t,x)(s-t)|\le c\}.
 \tag{3}
\]

Let `0<r_0<=1` and let `h(r)>0` be Borel, with

\[
 h(r)\le c_0r^\sigma,\qquad
 \Omega_K(h(r),2rh(r))\le r/2.
 \tag{4}
\]

The constant `c_0` is chosen so that the original conditional maximal estimate at radius `r/8` gives a future quiet probability at least `3/4`. Require the same strict deterministic time buffer as JEP30, so every interval of length `h(r)` starting in `K` remains inside `[0,H]`.

Set

\[
 D_h(a,R)=\int_a^R h(r)r^{-1-\sigma}\,dr,\qquad
 h_*(R)=\sup_{0<r\le R}h(r).
\]

## 2. Scalar quantitative theorem

For `0<8epsilon<R<=r_0`,

\[
 \boxed{\quad
 \frac32\lambda\,g_\varepsilon^J(K)D_h(8\varepsilon,R)
 \le
 \rho(K^{(M+3)h_*(R)})-g_\varepsilon(K).
 \quad}
 \tag{5}
\]

Here `K^eta` is the ordinary Euclidean spacetime neighborhood. Since
`g_epsilon>=g_epsilon^J`, it follows that

\[
 \boxed{\quad
 [1+\tfrac32\lambda D_h(8\varepsilon,R)]
            g_\varepsilon^J(K)
 \le \rho(K^{(M+3)h_*(R)})\le H.
 \quad}
 \tag{6}
\]

For `J=1`, the right side of (5) can also be written

\[
 \rho(K^{(M+3)h_*(R)}\setminus K)
 +E\int_0^H1_K(t,X_t)
          1_{\{|V_t-b(t,X_t)|>\varepsilon\}}\,dt.
 \tag{7}
\]

The theorem places no restriction on the mass in (7). It uses the real good-tube sending gate and obtains a quantitative bound directly.

### Proof: a good sender jumps out of every later good sender

Count actual jumps `T` whose source satisfies

\[
 (T,X_T)\in K,\quad
 |V_{T-}-b(T,X_T)|\le\varepsilon,\quad
 8\varepsilon\le r=|\Delta V_T|\le R.
 \tag{8}
\]

There are finitely many such annular jumps almost surely on the horizon. After each one, use the genuine original event

\[
 Q_T=\{\sup_{0\le u\le h(r)}
                    |V_{T+u}-V_T|\le r/8\}.
\]

Conditional on the real marked history, `P(Q_T|F_T)>=3/4`. This follows from the original upper stable bound, just as in JEP30; the live weight does not condition or alter the future.

Put `b_0=b(T,X_T)` and `e=V_{T-}-b_0`. On success, `|e|<=epsilon<=r/8` gives, for future velocities and their left limits,

\[
 |V_{T+u}-b_0|
 \ge r-\varepsilon-r/8\ge3r/4.
 \tag{9}
\]

Also

\[
 |X_{T+u}-X_T-b_0u|
 \le(\varepsilon+r+r/8)u\le2rh(r).
 \tag{10}
\]

If the future base point lies in `K`, the modulus gives a change of graph value at most `r/2`. Therefore

\[
 |V_{T+u}-b(T+u,X_{T+u})|
 \ge r/4\ge2\varepsilon>\varepsilon.
 \tag{11}
\]

The same is true of the future left velocity.

Consequently **no later actual good-tube sender** can occur in this interval, regardless of its live weight or its mark size. Hence all successful intervals started by (8) are pairwise disjoint. An all-mark graph identity is not required: eligible senders are defined directly by their actual measured pre-jump velocities.

Their union has no ordinary good-tube occupation in `K`. The successful velocity magnitude is at most `M+2`, and every point of the union lies in `K^{(M+3)h_*(R)}`. Thus, pathwise,

\[
 \sum_T J_T h(r)1_{Q_T}
 \le\int_0^H1_{K^{(M+3)h_*(R)}}(t,X_t)\,dt
       -\int_0^H1_K(t,X_t)
              1_{\{|V_t-b(t,X_t)|\le\varepsilon\}}\,dt.
 \tag{12}
\]

Here `0<=J_T<=1` only decreases the sum of the disjoint interval lengths.

Condition on each genuine marked history to remove `1_{Q_T}` from the expected left side, at cost `3/4`. Apply compensation only after this removal. The predictable source gate and the stable lower bound yield

\[
 E\sum_T J_T h(r)
 \ge2\lambda\,g_\varepsilon^J(K)D_h(8\varepsilon,R).
\]

Together with (12), this proves (5) and then (6).

No selected receiving value is clipped, and no original mark is removed. The calculation counts genuine jumps on the complete path; it is not a sum of overlapping stopped-probability budgets.

## 3. Quantitative rates

Under the critical material modulus of JEP30, one can take

\[
 h(r)=cr^\sigma
\]

with fixed `c>0`. For fixed `R<=r_0` and sufficiently small `epsilon`,

\[
 g_\varepsilon^J(K)
 \le\frac{H}
 {1+\frac32\lambda c\log(R/(8\varepsilon))}
 =O\!\left(\frac1{\log(1/\varepsilon)}\right).
 \tag{13}
\]

All constants are uniform over laws and graph fields sharing the declared original tuple, graph-modulus constant, time buffer, and velocity bound.

For

\[
 h(r)=cr^\sigma\ell(r)^{-p},\qquad
 \ell(r)=\log(e/r),\quad0\le p\le1,
\]

the integral is explicit:

\[
 D_h(a,R)=
 \begin{cases}
 \displaystyle\frac{c}{1-p}
       [\ell(a)^{1-p}-\ell(R)^{1-p}],&p<1,\\[2mm]
 \displaystyle c\log\frac{\ell(a)}{\ell(R)},&p=1.
 \end{cases}
 \tag{14}
\]

Thus the tube mass is
`O(ell(epsilon)^{-(1-p)})` when `p<1` and
`O(1/log ell(epsilon))` at the endpoint `p=1`.

Taking `epsilon downarrow0` recovers zero occupation of the exact graph whenever the Dini integral diverges, but (13)--(14) also control nonzero-width tubes. For finite Dini integral the theorem retains the explicit necessary neighborhood/bad-tube estimate (5).

## 4. All-dimensional affine tubes

Now let `X,V in R^d` and retain the original even stable lower and upper bounds in dimension `d`. Let deterministic Borel fields on compact `K` specify affine hyperplanes

\[
 {\cal H}_z=\{v:n(z)\cdot v=c(z)\},\qquad |n(z)|=1.
 \tag{15}
\]

They need not support any conditional occupation. Fix a sender cutoff `M>=1` and define

\[
 g_{\varepsilon,M}^J(K)
 =E\int_0^H J_t1_K(t,X_t)1_{\{|V_t|\le M\}}
             1_{\{|n(t,X_t)\cdot V_t-c(t,X_t)|\le\varepsilon\}}
                      \,dt.
 \tag{16}
\]

Let `g_epsilon^plane(K)` be the same full-law plane-tube occupation without `J` or the velocity cutoff.

Use JEP30's weighted plane modulus with source cutoff enlarged to `M+1`: take the supremum of

\[
 (M+3)|n(z')-n(z)|+|c(z')-c(z)|
\]

over ordered `z,z' in K` with time lag at most `a` and over
`u in H_z cap B_{M+1}` with
`|x'-x-u(t'-t)|<=c_*`. Denote it by `Omega_{K,M+1}(a,c_*)`. Assume

\[
 h(r)\le c_{0,d}r^\sigma,\qquad
 \Omega_{K,M+1}(h(r),2rh(r))\le r/4,
 \tag{17}
\]

and retain the time buffer.

Write

\[
 \kappa_d=
 {\cal H}^{d-1}
 \{\theta\in S^{d-1}:|e_1\cdot\theta|\ge1/2\}>0.
\]

For `0<32epsilon<R<=r_0`, the quantitative bound is

\[
 \boxed{\quad
 \frac34\lambda\kappa_d\,
      g_{\varepsilon,M}^J(K)D_h(32\varepsilon,R)
 \le
 \rho(K^{(M+3)h_*(R)})
       -g_\varepsilon^{\rm plane}(K).
 \quad}
 \tag{18}
\]

In particular,

\[
 [1+\tfrac34\lambda\kappa_d D_h(32\varepsilon,R)]
           g_{\varepsilon,M}^J(K)\le H.
 \tag{19}
\]

### The projection of the actual sender is necessary

At an eligible actual sender `z` with velocity `v_-`, put

\[
 e=n(z)\cdot v_--c(z),\qquad
 \bar v=v_--e n(z).
\]

Then `bar v in H_z`, `|bar v-v_-|<=epsilon`, and
`|bar v|<=M+epsilon<=M+1`. Thus `bar v`, not the slightly off-plane original sender, is a legitimate source velocity in (17).

Restrict real marks to the predictable transverse cone

\[
 |n(z)\cdot w|\ge|w|/2,\qquad
 32\varepsilon\le r=|w|\le R.
\]

On the genuine quiet event, for a future velocity or left limit `v'`,

\[
 |n(z)\cdot v'-c(z)|
 \ge r/2-\varepsilon-r/8
 \ge11r/32.
\]

The displacement from the free characteristic of `bar v` is at most
`(epsilon+r+r/8)h(r)<=2rh(r)`. Also `|v'|<=M+2`. If its future base point lies in `K`, (17) bounds the change in the plane equation, evaluated at `v'`, by `r/4`. Hence

\[
 |n(z')\cdot v'-c(z')|\ge3r/32\ge3\varepsilon.
 \tag{20}
\]

This excludes every later eligible plane-tube sender and all ordinary plane-tube occupation in `K` on the successful interval. The proof now repeats the scalar packing and conditioning argument. The angular lower rate is `lambda kappa_d`, giving (18). The full plane-tube occupation on its right side dominates the bounded and live source mass, giving (19).

The critical and logarithmic rates (13)--(14) remain valid after the stated change of constants.

## 5. A conditional covariance-tail consequence

The following corollary explains a possible use with PWI. Its additional geometric hypothesis is explicit and is not supplied by the original measurable coefficient assumptions.

Consider a family of actual conservative laws with uniformly bounded time horizon and original structural constants, and actual predictable live gates `J`. Suppose the live occupations have velocities bounded by one fixed `M` on the observation region `K`. Disintegrate each live occupation over `(t,x)` and let `m(z)` and `Sigma(z)` be its conditional mean and covariance.

Suppose there is a Borel unit eigenvector field `n(z)` for the smallest covariance eigenvalue, and set `c(z)=n(z) dot m(z)`. Assume these **actual conditional plane fields**, throughout the family, satisfy (17) with the same escape-time function and the same geometric constants on `K`.

For

\[
 E_\zeta=\{z\in K:\lambda_{\min}(\Sigma(z))\le\zeta\},
\]

use the actual predictable source gate also restricted to `E_zeta`. Conditional Chebyshev gives, with `epsilon=sqrt(2zeta)`,

\[
 P\{|n\cdot V-c|\le\varepsilon\mid(t,x)\}
 \ge\frac12\qquad(z\in E_\zeta).
\]

Thus (19) proves

\[
 \rho^J(E_\zeta)
 \le
 \frac{2H}
 {1+\frac34\lambda\kappa_d
                D_h(32\sqrt{2\zeta},R)}.
 \tag{21}
\]

Only the source gate is restricted to `E_zeta`; the geometric modulus still holds on the full `K`, so no uncontrolled modulus of the eigenvalue level set is introduced.

Since `det Sigma<=kappa` implies
`lambda_min(Sigma)<=kappa^{1/d}`, (21) gives a determinant-tail modulus tending to zero whenever the Dini integral diverges. Under the critical modulus it is bounded by

\[
 \sup_{\rm family}
 \rho^J\{\det\Sigma\le\kappa\}
 \le\frac{C}{\log(1/\kappa)}
\]

for small `kappa`. The logarithmic endpoint gives the corresponding reciprocal double logarithm.

For stopped bounded-velocity occupations with a uniform current-divergence bound, PWI's verified compensated-integrability estimate then yields, for every Borel set E contained in the same observation region K,

\[
 \rho^J(E)
 \le\omega(\kappa)+
       C\kappa^{-1/(d+1)}|E|^{1/(d+1)}.
 \tag{22}
\]

For the critical tube estimate, choosing `kappa=|E|^{1/2}` gives, for sufficiently small `|E|`,

\[
 \sup_{\rm family}\rho^J(E)
 \le\frac{C}{\log(e/|E|)}.
 \tag{23}
\]

This is a conditional projected-uniform-integrability theorem under a uniform material regularity assumption on the actual conditional covariance planes. It is not an inference from small unconditional velocity-ball probabilities.

The use of a live gate causes no hidden stopped-law error: the genuine conservative continuation is used after every real marked sender to establish quietness and interval packing. The source mass is the live occupation, and the global upper bound remains the original physical horizon. No full jump compensator is assigned to a process after its actual killing.

## 6. Research status

The thin-tube theorem is an unconditional actual-law estimate for every prescribed graph or plane field satisfying its stated material modulus. It strengthens exact graph exclusion by giving a quantitative bound before the tube width is sent to zero and by permitting genuine live-population weights.

For the repository's unrestricted problem, the still missing input is a uniform material modulus, or a different substitute, for the conditional covariance planes of the original native families. PSH/PWI gives those fields only measurably. Lusin continuity alone does not imply a critical or Dini modulus, and no such upgrade is asserted here.
