# A rare-digit hierarchy gives almost linear full signed passive growth

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: complete auxiliary candidate, author checked; independent review
requested. This is a frozen-prior obstruction, not an actual controlled-
source solution or a counterexample to the exact Holder target.

Read and used inputs:

- RGI, `rare_gaussian_posterior_clock_identity_20261027a.md`,
  `30e254819ea97df36bc50f3ab27a01ce6e23c41d`;
- FNP, `finite_prior_nonadditive_clock_profile_20261027a.md`,
  including its coincident-state scope and full-q scale-gap domination;
- CFS, `canonical_full_signed_passive_obstruction_20261027a.md`,
  especially the exact order of the fixed-N, separated-scale limits;
- CTM/FSH through the fully read constructions and CFS's explicit
  canonical-map and exterior-window checks.

RGI's scalar identity is the new input. The finite-hierarchy passage
below is reconstructed explicitly with unequal Bernoulli weights.

## ROR1. Statement and distinction from the older square-root hierarchy

Fix 0<sigma<2, put a=sigma/2, and fix any two slopes 0<c_-<c_+.
Let c_0^sigma=(c_-^sigma+c_+^sigma)/2. For the scalar stable copied
kinetic covariance and any fixed positive compact amplitude interval,
there are finite priors P_N on DISTINCT spatial phase states (y,0),
colors F_N in [0,1], and canonical odd increasing tail maps T_y,
independent of current size q, for which

\[
 c_-\le T_y'(b)\le c_+\quad\hbox{a.e.},
\]

and the complete signed passive first variation satisfies

\[
 J_N=\int_0^\infty dh\int_0^\infty\nu(dq)
       \int {db\over b}\,\mathbb E_{\rm copy}T_{{\rm pass},N}
       \ge c\,{N\over[\log(2N)]^a}-C,
                                      \qquad N\ge2.        \tag{ROR1.1}
\]

Every fixed-N integral is absolutely convergent. The constants depend
on the displayed fixed parameters but not on N. Slopes can be chosen
arbitrarily close, so the resulting physical stable contrast can be
placed inside any prescribed strict ellipticity interval after a fixed
normalization.

In fact each individual map has derivative different from c_0 on at
most ONE contiguous positive annulus. Its inner endpoint depends on
the atom; its upper endpoint is common. Thus many alternating radial
pieces at each individual state are unnecessary for this obstruction.

The estimate improves CFS's sqrt(N) growth as a function of hierarchy
length. It does not by itself determine the optimal small-Holder-
exponent dependence of HCB: the separation ratio chosen below may
depend on N, and no quantitative rate for that choice is supplied.

## ROR2. A bounded OR color and the separated atoms

Fix epsilon=1/8 and choose a fixed delta>0 such that

\[
 \delta\le\min\left\{1/8,
       {\epsilon(c_+^\sigma-c_-^\sigma)\over8c_0^\sigma}\right\}.
                                                               \tag{ROR2.1}
\]

For each N>=2 put p=1/(2N). Let B_1,...,B_N be independent Bernoulli(p)
bits, and let H be an independent fair sign. Write

\[
 R_N=\mathbf1_{\{\exists n:B_n=1\}},\qquad
 F_N={1\over2}+\epsilon H+\delta R_N.                       \tag{ROR2.2}
\]

These colors stay in [0,1] with a fixed margin. Unlike a sum of N
independent signed increments, the OR term stays bounded without a
factor N^(-1/2).

For a separation ratio 0<r<1/5, place the atom with these digits at

\[
 Y_{N,r}=\sum_{n=1}^N r^n B_n+r^{N+1}H,
                         \qquad V=0.                       \tag{ROR2.3}
\]

All 2^(N+1) phase states are distinct. A first differing Bernoulli
digit dominates the sum of the later digits and the final sign for
the stated r; if all Bernoulli digits agree, the two signs are distinct.
All locations lie in one fixed compact interval. The finite probability
list is positive, although its smallest entry depends on N.

## ROR3. One annular modification at each physical atom

Let

\[
 \gamma=1+1/\sigma,\quad d_n=r^n,\quad
 h_n=d_n^{1/\gamma},\quad
 \lambda_n=r^{n/(1+\sigma)},\quad q_n=\lambda_n^2.
\]

Use the adjacent positive annuli

\[
 I_n=(\sqrt{\lambda_n\lambda_{n+1}},
                    \sqrt{\lambda_{n-1}\lambda_n}),
                            \qquad 1\le n\le N.             \tag{ROR3.1}
\]

At the atom labeled by (B_1,...,B_N,H), set the derivative on I_n to

\[
 T_y'(b)=
 \begin{cases}
 c_H,&B_1=\cdots=B_n=0,\\
 c_0,&\text{otherwise},
 \end{cases}                                                \tag{ROR3.2}
\]

where c_H=c_+ for H=+1 and c_- for H=-1. Set it equal to c_0 outside
the union of the I_n, integrate from T_y(0)=0, and extend oddly.
This gives a q-independent odd increasing bi-Lipschitz map.

If the first rare digit occurs at n_0, the exceptional annuli are
exactly I_1,...,I_(n_0-1). These are adjacent, hence their union is
one annulus; if n_0=1 it is empty. If no rare digit occurs, the union
is I_1,...,I_N, again one annulus. This proves the asserted map-shape
simplification.

For each fixed N,n and finite z, as r->0,

\[
 {T_y(\lambda_n z)\over\lambda_n}
     \longrightarrow
 \begin{cases}
 c_H z,&B_1=\cdots=B_n=0,\\
 c_0 z,&\text{otherwise},
 \end{cases}                                                \tag{ROR3.3}
\]

locally uniformly in z. The inner endpoint of I_n divided by lambda_n
goes to zero, and the outer endpoint divided by lambda_n goes to infinity;
all contributions below the inner endpoint have bounded slope and
vanishing normalized length. At the last visible H scale,

\[
                 T_y(\lambda_{N+1}z)/\lambda_{N+1}
                                  \longrightarrow c_0z.    \tag{ROR3.4}
\]

## ROR4. Exact local colors and their complete latent currents

Fix n<=N, normalize h=h_n u and q=q_n k, and keep u,k positive and
finite. The coarse prefix is resolved by the Gaussian observation,
the nth bit remains visible at locations 0 and 1, and all later bits
and H collapse. The normalized map limit remains sensitive to H in
(ROR3.3), as required for RGI's latent experiment.

If some earlier B_j equals one, the conditional mean color is constant
in the nth bit, and H is hidden. The pre-posterior is therefore constant
and the local current is exactly zero.

On the active prefix event E_n={B_1=...=B_(n-1)=0}, of probability
(1-p)^(n-1), the conditional mean of the future OR is
rho_n=1-(1-p)^(N-n). Thus the common and rare conditional colors are

\[
 {1\over2}+\delta\rho_n+\epsilon H
       \quad(B_n=0),\qquad
 {1\over2}+\delta+\epsilon H
       \quad(B_n=1).                                      \tag{ROR4.1}
\]

The effective mean-color step is

\[
                       \delta_n=\delta(1-p)^{N-n}.          \tag{ROR4.2}
\]

Future bits were averaged through their EXACT conditional mean; they
were not discarded pointwise. The common offset in (ROR4.1) cancels
from the passive first variation. Equations (ROR3.3) and (ROR4.1)
therefore give precisely RGI5 with p,epsilon,delta_n. Its full-q/full-u
integral is

\[
 G_a\left[(1-p)\epsilon\delta_n
      (c_+^\sigma-c_-^\sigma)\mathcal A(p)
                       -\delta_n^2c_0^\sigma\mathcal D(p)\right].
                                                               \tag{ROR4.3}
\]

At n=N+1 the prefix fixes the OR color offset, H becomes visible, and
the map is the common additive c_0 channel by (ROR3.4). Its full integral
is a finite negative constant -epsilon^2 B_*, independent of N and of
the prefix. In RGI's normalization it is exactly
B_*=4c_0^sigma G_a Dcal(1/2)>0: the visible color step is 2epsilon,
and the spatial gap cancels from the full logarithmic clock integral.
Thus its finiteness also follows directly from RGI1.6 at p=1/2.

## ROR5. No discarded current sizes, horizons or baseline charges

For each fixed N and its probability list, FNP applies to all the
actual distinct atoms and all maps above. With
beta=min(a,1-a)>0 and Theta(s)=min(s^beta,s^(-sigma)), it gives

\[
 \mathbb E_{\rm copy}\int\nu(dq)\int {db\over b}
                  |T_{{\rm pass},N,r}(q,h,b)|
 \le {C_N\over h}\sum_{i<j}\Theta(d_{ij}h^{-\gamma}).      \tag{ROR5.1}
\]

Each positive pair distance is comparable to the first differing digit
scale r^n, including n=N+1 for H. Consequently outside the disjoint
windows W_n(R)=(h_n/R,Rh_n),

\[
 \int_{h\notin\cup_nW_n(R)}dh\int\nu(dq)\int {db\over b}
                      \mathbb E|T_{{\rm pass},N,r}|
                             \le C_N R^{-\gamma\beta}.     \tag{ROR5.2}
\]

N is fixed before choosing R and then taking r sufficiently small.
The unequal probability list changes C_N but no structural step in
FNP; no uniform-in-N domination is asserted.

On a fixed normalized u window, the original centered Gaussian
small-current estimate gives the r-uniform bound
C min(1,k u^(-1/a)), integrable against k^(-1-a)dk. Thus bounded
posterior convergence and dominated convergence include EVERY normalized
current size k>0 in the local limits of ROR4.

First let r->0 with N,R fixed, and then let R->infinity. RGI and FNP
give the absolute integrability of every local latent current;
(ROR5.2) removes the whole complement. Therefore the limit of the
actual finite signed integrals is EXACTLY

\[
 \begin{split}
 \lim_{r\to0}J_{N,r}
 &=G_a\sum_{n=1}^N(1-p)^{n-1}
       \left[(1-p)\epsilon\delta_n
         (c_+^\sigma-c_-^\sigma)\mathcal A(p)
                    -\delta_n^2c_0^\sigma\mathcal D(p)\right]
                   -\epsilon^2B_* .                       \tag{ROR5.3}
 \end{split}
\]

For reference the positive coefficient in this sum is exactly
N epsilon delta(c_+^sigma-c_-^sigma)(1-p)^N. The negative quadratic
coefficient contains

\[
 \sum_{n=1}^N(1-p)^{n-1}\delta_n^2
      =\delta^2(1-p)^{N-1}{1-(1-p)^N\over p}.              \tag{ROR5.4}
\]

No ordering of a conditionally convergent series is involved; all
fixed-N integrals are absolutely convergent before their limits.

## ROR6. The lower bound and genuine kernel realization

For p=1/(2N), Bernoulli's inequality gives (1-p)^N>=1/2.
Hence P(E_n)>=1/2 and delta_n>=delta/2 for every n. Also delta_n<=delta,
so RGI5.4 and (ROR2.1) apply at every active level. Equations
(ROR5.3) and RGI1.8 yield

\[
                  \lim_{r\to0}J_{N,r}
                  \ge cN[\log(2N-1)]^{-a}-C.              \tag{ROR6.1}
\]

For each fixed N choose one positive r_N<1/5 making the actual full
integral differ from that finite limit by at most one. This proves
(ROR1.1).

Push the fixed scalar stable Levy density K_0 through T_y. For positive
increments, its almost-everywhere density is

\[
 K_y(w)=\frac{K_0(T_y^{-1}(w))}{T_y'(T_y^{-1}(w))}.          \tag{ROR6.2}
\]

The fixed slope bounds give increment evenness and two-sided stable
bounds independent of N,r. In particular the stable coefficient lies
between fixed multiples c_-^(1+sigma)/c_+ and c_+^(1+sigma)/c_-.
The tail identity

\[
       \int_w^\infty K_y(z)dz
          ={c_\sigma\over\sigma}[T_y^{-1}(w)]^{-\sigma}
\]

identifies T_y as the canonical increasing positive-tail transport;
extend it oddly. Choose compatible density values at its finitely many
breakpoints, and use the common map c_0 b off the finite spatial support.
The resulting kernel is measurable and single-valued everywhere.

This remains a frozen-prior construction. It does not assert that an
actual kinetic trajectory spends positive time at the exceptional
atoms, or that these colors solve the target equation with small source.
Nor does it quantify how small r_N must be. In particular, translating
(ROR1.1) into a claimed lower bound as a function of a Holder exponent
would require additional quantitative separation estimates. The result
does show that full signed frozen currents can grow much faster than
sqrt(N), even with one annular canonical-map modification per atom.
