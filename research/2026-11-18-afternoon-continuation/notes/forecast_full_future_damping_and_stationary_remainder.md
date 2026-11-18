# FTM30 — Full-future damping and a stationary small-source calibration

**18 November 2026, v3. Status: two proved auxiliary calibrations; independent
audit requested.**

A finite lacunary selected row can have arbitrarily large terminal
feature complexity while its exact constant-row backward evolution
has a uniformly finite time-integrated radial remainder norm. Conversely,
small source, small native work, and bounded positive height on a whole
future strip do not by themselves bound that canonical remainder:
a stationary one-mode example has a genuine evolved phase law under
which both its second-moment and centered-variance norms diverge.

The first assertion uses the homogeneous original equation on the
whole strip. The second has a uniformly small, nonzero original source.
Neither has the nontrivial two-anchor normalization or complementary
two-color information of the unrestricted research problem.

Sources: HSX30 c6898e71fe80970d1a7b543641127421af7fdae3;
GHR30 7568d58d1b17c1d1cb00f7ad35dca6bf70ead9d2;
GMI30 v2 0f11a07d970d98d2a180a05cfb3aa812528df3e1;
GMR30 fe2c365ba0b30b0a3c7dbbf0ee457f969ed67447.
Versions 1 and 2 are preserved as b147371532db91d30264a3c4300fd924141b4b9a
and a362120cbdf643de23f28430965c8c37e08cd99f.
This version makes the Euclidean martingale-problem tests and the
sharper GMR norm explicit, and restricts the lower-bound parameter
to its declared range; the estimates are unchanged.
The stationary cosine-square test was proposed by /root. The
finite-interlacing stationary-law construction and two-sign variance
refinement were supplied independently by /root/repository_identity.

## 1. Exact whole-future homogeneous solution

Work in one velocity dimension, with fixed \(0<\sigma<2\),
\(0<\lambda<\Lambda\), and
\[
 m_0=(\lambda+\Lambda)/2,\qquad
 L_\sigma f(v)=\frac12\int_{\mathbb R}\delta_w^2 f(v)
                                      |w|^{-1-\sigma}\,dw.
\]
Let \(c_\sigma>0\) satisfy
\(L_\sigma\cos(nv)=-c_\sigma n^\sigma\cos(nv)\).
Fix \(0<T\le1\) and \(0<\kappa_0\le1/2\).

Use HSX's constants \(K\ge100\), \(c_j=C_*K^{j-1}\),
\(n_j=n_*L^{j-1}\), \(n_*>4\). Choose its integer \(L\) still larger,
if necessary, so that
\[
 K/L^{\sigma(1-\kappa_0)/2}\le1/2.                       \tag{1}
\]
This is compatible with all HSX requirements for every \(\sigma<2\).

Set \(\nu_j=m_0c_\sigma n_j^\sigma\), and define
\[
 H_N(t,v)=G\alpha+\alpha^2\sum_{j=1}^N\frac{c_j}{n_j^2}
                 e^{-\nu_j(T-t)}\cos(n_jv),\quad 0\le t\le T .
                                                               \tag{2}
\]
Here \(G>0\) is fixed. This smooth, bounded, spatially independent
function solves the ORIGINAL homogeneous equation
\[
 (T+m_0L_\sigma)H_N=0                                  \tag{3}
\]
on the entire strip. The sign is backward: every mode increases as
physical time approaches its prescribed terminal value.

Uniformly in \(N\),
\[
 |H_N-G\alpha|\le C\alpha^2C_*n_*^{-2},\qquad
 |\partial_vH_N|\le C\alpha^2C_*n_*^{-1}.
\]
For sufficiently small alpha, independently of \(N,T\),
\[
 G\alpha/2\le H_N\le2G\alpha<1/4.                       \tag{4}
\]
There is no fold switch anywhere on this example.

## 2. The prescribed actual row and native work

Let \(r_0(w)=\min(w^2,1)\), and take
\[
 q_N(t,v,w)=m_0-\frac{\Lambda}{2}
       \tanh\!\left(\frac{\delta_w^2H_N(t,v)}
                              {\alpha^2r_0(w)}\right).
                                                               \tag{5}
\]
It is even in \(w\), smooth and periodic in \(v\), and belongs to
the fixed selected interval \([\lambda/2,\Lambda+\lambda/2]\).
Every full stable mark is retained. The exact selected drift is
\[
 (T+L_{q_N})H_N=-K_N,\qquad
 K_N=\frac{\Lambda}{4}\int
     \delta_w^2H_N\tanh\!\left(\frac{\delta_w^2H_N}{\alpha^2r_0(w)}\right)
                    \nu_\sigma(dw)\ge0.                         \tag{6}
\]
Thus any conservative law with this actual row has this same
nonnegative height clock.

Stable scaling and the geometric conditions imply
\[
 \sup_t\bigl[\|A_{H_N}(t)\|_\infty+
             \|\partial_tH_N(t)\|_\infty+\|K_N(t)\|_\infty\bigr]
       \le C\alpha^2 C_*n_*^{\sigma-2},                         \tag{7}
\]
\[
 \int_0^T\bigl[\|A_{H_N}(t)\|_\infty+
             \|\partial_tH_N(t)\|_\infty+\|K_N(t)\|_\infty\bigr]dt
       \le C\alpha^2\sum_jc_jn_j^{-2}
       \le C\alpha^2C_*n_*^{-2}.                               \tag{8}
\]
Indeed each pointwise work term is bounded by
\(C\alpha^2\sum_j c_jn_j^{\sigma-2}e^{-\nu_j(T-t)}\);
its time integral gains the factor \(\nu_j^{-1}\).
These estimates hold after integration against the actual selected
law, for every initial distribution. Normalization by any fixed
\(c\alpha\) leaves an error tending to zero with alpha.

At time \(T\), (5) is exactly HSX's selected row: spatially constant
backgrounds and the constants in \(1+\cos\) do not change second
differences. Its \(N\)-column intrinsic feature lower bound survives.
The ORIGINAL row in (3) is constant; HSX's separate complicated
original comparison row is not being asserted here.

## 3. Full-mark, time-integrated canonical remainder

Define its angular limit
\[
 a_N(t,v)=m_0-\frac{\Lambda}{2}\tanh\!\left[
       -\sum_j c_j e^{-\nu_j(T-t)}\cos(n_jv)\right],
 \qquad e_N=q_N-a_N .                                           \tag{9}
\]
It is a bounded actual angular feature, independent of mark radius.

For \(f(z)=2(1-\cos z)/z^2\), with \(f(0)=1\),
\[
 0\le f\le1,\qquad |1-f(z)|\le C\min(z^2,1).
\]
Tanh is 1-Lipschitz. Hence, for \(0<|w|\le1\),
\[
 |e_N(t,v,w)|\le C\min\!\left\{1,\,
       \sum_j c_j e^{-\nu_j(T-t)}\min((n_j|w|)^2,1)\right\}.
                                                               \tag{10}
\]
For \(|w|>1\), the actual selector coefficient of the \(j\)-th
cosine is \(2[1-\cos(n_jw)]/n_j^2\), whereas its angular-limit
coefficient is one. Since \(n_j>4\),
\[
 |e_N(t,v,w)|\le C\min\!\left\{1,\,
                      \sum_jc_j e^{-\nu_j(T-t)}\right\}.         \tag{11}
\]
Let \(\epsilon_N(t,w)\) be these deterministic even upper bounds.

For \(0<\kappa\le\kappa_0\), put
\[
 {\cal R}_{\kappa,N}
 =\int_0^T\!\int_{\mathbb R}\epsilon_N(t,w)^2
          \min(1,|w|^{\sigma(1-\kappa)})\nu_\sigma(dw)\,dt .
                                                               \tag{12}
\]
Then, uniformly in \(N,T,\alpha\),
\[
 {\cal R}_{\kappa,N}\le{\cal R}_{\kappa_0,N}
 \le C_{\sigma,\kappa_0,m_0,\Lambda}
        \left[\sum_jc_jn_j^{-\sigma(1-\kappa_0)/2}\right]^2
 \le C C_*^2 n_*^{-\sigma(1-\kappa_0)}.                          \tag{13}
\]

Here is the complete integral calculation. Dropping the cap in
(10), apply Minkowski in
\(L^2(dt\,|w|^{-1-\sigma\kappa_0}dw)\). One mode satisfies
\[
 \int_0^T e^{-2\nu_j(T-t)}dt\le(2\nu_j)^{-1},\qquad
 \int_0^1\min((n_jr)^2,1)^2r^{-1-\sigma\kappa_0}dr
                  \le C_{\sigma,\kappa_0}n_j^{\sigma\kappa_0}.
\]
Its norm is at most \(C c_jn_j^{-\sigma(1-\kappa_0)/2}\).
Condition (1) sums these norms. The large-mark term (11) contributes
at most \(C[\sum_jc_jn_j^{-\sigma/2}]^2\), which is bounded by the
same right side. Thus (13) includes the entire mark line.

GHR's proof applies verbatim to a deterministic envelope
\(\epsilon(t,w)\): it applies the Gaussian displacement estimate
at each fixed physical time, integrates age, and only then integrates
physical time. Its conclusion is therefore
\[
 \int_0^T\!\int\rho_t^\gamma
       \le C T^{1-\kappa}+C\int_0^T{\cal R}_\kappa(t)\,dt,
 \quad \kappa=D(\gamma-1)\le\min(\kappa_0,1/2),\quad
 D=1+2/\sigma,                                                \tag{14}
\]
with the same structural small choice of \(\gamma-1\), covariance
cascade, and absence of initial-moment assumptions.

Apply this to the bounded angular feature (9) and the errors
(10)–(11). It gives a uniform \(L^\gamma\) occupation bound for the
ACTUAL row (5), independent of terminal complexity \(N\).
A terminal phase-kernel lower bound does not imply a lower bound
for its time-integrated remainder.

## 4. A whole-future small-source supermartingale height

For an integer \(n>4\), put
\[
 D_n=m_0c_\sigma\alpha^2n^{\sigma-2},\qquad
 \widetilde H_n(t,v)=G\alpha-D_nt+\alpha^2n^{-2}\cos(nv).
                                                               \tag{15}
\]
For alpha small, uniformly in \(n\) and \(T\le1\), this remains
positive and of size \(G\alpha\). Its ORIGINAL constant-row source is
\[
 (T+m_0L_\sigma)\widetilde H_n
       =-D_n[1+\cos(nv)]=:\widetilde e_n\le0,\qquad
 \|\widetilde e_n\|_\infty\le2D_n\longrightarrow0
                                      \quad(n\to\infty).        \tag{16}
\]
Its prescribed selected row is independent of time:
\[
 \widetilde q_n(v,w)=m_0-\frac{\Lambda}{2}\tanh\!\left[
       -\cos(nv)\frac{2(1-\cos(nw))}{n^2r_0(w)}\right].
                                                               \tag{17}
\]
The exact selected drift is
\[
 (T+L_{\widetilde q_n})\widetilde H_n
             =\widetilde e_n-\widetilde K_n\le0,                 \tag{18}
\]
with the nonnegative shape clock (6). Retaining
\(-\widetilde e_n+\widetilde K_n\) as its full clock gives a
source-free single-height supermartingale ledger. Original source,
material derivative, absolute curvature, and full selected clock
are all bounded by \(C\alpha^2n^{\sigma-2}\) on the whole strip.

## 5. A genuine stationary phase law without a limiting uniqueness assumption

Write \(\ell=\lambda/2\), \(U=\Lambda+\lambda/2\).
For each fixed \(n\) and cutoff eta, take the periodic row
\[
 q_{n,\eta}(v,w)=\ell+
              [\widetilde q_n(v,w)-\ell]1_{\{|w|>\eta\}}.
\]
It has an explicit Feller construction: interlace the additive
constant-\(\ell\) stable process with the finite-rate proposal marks
outside eta, retaining each with its continuous phase-dependent
acceptance probability. Its projection to the circle of length
\(2\pi/n\) is Feller. Compactness and Cesaro averages give an
invariant circle law \(\pi_{n,\eta}\).

Lift that initial law to one compact Euclidean period and run the
interlaced process. Uniform bounded-row jump estimates give
tightness on each finite time strip. Along a subsequence
eta decreases to zero. The paired generators converge uniformly
on smooth periodic test functions and on every Euclidean compactly
supported smooth test function, since their small-mark error is
at most \(C\|f''\|_\infty\eta^{2-\sigma}\). The same estimate applies
to compactly supported kinetic tests after adjoining X; transport is
unchanged. Periodic tests identify the invariant phase, whereas the
Euclidean tests identify the full process. Their limit solves the
FULL-row martingale problem with row (17); conservativeness follows
from the same bounded-row tightness. The phase marginals converge
to a circle law \(\pi_n\) and remain equal to \(\pi_n\) at every
physical time. This passage uses stochastic continuity at deterministic
times, and does not require uniqueness or a Feller assertion for
the limiting full-row martingale problem. Set \(X_t=X_0+\int_0^tV_sds\).

Thus there is one genuine Euclidean kinetic law whose velocity
modulo the period is stationary. No density or absolute continuity
of \(\pi_n\) is used.

Let \(C(v)=\cos(nv)\), and
\[
 B_k(v)=\int[1-\cos(knw)]\widetilde q_n(v,w)\nu_\sigma(dw).
\]
Evenness in \(w\) gives
\[
 L_{\widetilde q_n}C=-B_1 C,\qquad
 L_{\widetilde q_n}C^2=-\tfrac12B_2(2C^2-1),\qquad
 \ell c_\sigma(kn)^\sigma\le B_k\le Uc_\sigma(kn)^\sigma.
                                                               \tag{19}
\]
Stationarity and Dynkin imply
\[
 \mathbb E[B_1C]=0,\qquad
 2\mathbb E[B_2 C^2]=\mathbb E B_2,\qquad
 \mathbb E C^2\ge\ell/(2U).                                    \tag{20}
\]
For \(P=\mathbb EC_+\), \(Q=\mathbb EC_-\), this yields
\[
 P+Q\ge\ell/(2U),\qquad
 \ell P\le UQ,\quad \ell Q\le UP,
\]
and hence
\[
 P,Q\ge d_0:=\frac{\ell^2}{2U(\ell+U)}>0.
\]
With \(\delta=d_0/2\), both events \(C\ge\delta\) and
\(C\le-\delta\) have probability at least \(d_0/2\). These
constants are structural and independent of \(n,\alpha,t\).

## 6. Actual remainder and variance divergence

The canonical angular reference of (17) is
\[
 \widetilde a_n(v)
       =m_0-\frac{\Lambda}{2}\tanh[-\cos(nv)] .
\]
Choose a fixed \(C_0\) so large that
\(4/C_0^2\le\tanh(\delta)/2\). On
\[
 C_0/n\le |w|\le1/2,
\]
the actual coefficient
\(2[1-\cos(nw)]/(n^2w^2)\) is at most \(4/C_0^2\).
Consequently \(\widetilde q_n-\widetilde a_n\) has opposite
signs, each of magnitude at least
\((\Lambda/4)\tanh(\delta)\), on the two events just obtained.
Uniformly at every physical time,
\[
 \mathbb E|\widetilde q_n(V_t,w)-\widetilde a_n(V_t)|^2\ge c,
 \qquad
 \operatorname{Var}[\widetilde q_n(V_t,w)
                         -\widetilde a_n(V_t)]\ge c.             \tag{21}
\]
For the variance, use
\(\operatorname{Var}(Z)=\tfrac12\mathbb E(Z-Z')^2\) with
independent copies and restrict to the two opposite-sign events.

For each fixed \(0<\kappa\le\kappa_0\), the canonical deterministic GHR norm
is therefore at least
\[
 cT\int_{C_0/n}^{1/2}r^{-1-\sigma\kappa}dr
                \ge c_\kappa T n^{\sigma\kappa}-C_\kappa T.
                                                               \tag{22}
\]
The ACTUAL capped moment norm of GMI has the same lower bound:
on this band its moment is bounded above and below structurally,
and its small-mark weight is comparable to
\(|w|^{\sigma(1-\kappa)}\nu_\sigma(dw)\).
The same applies after subtracting any deterministic mean, by
the variance lower bound in (21). GMR's sharper norm also has exactly
this lower bound: for \(\ell(M)=1+\log(E_0^2/M)\), both \(M\) (or
the centered variance) and \(\ell(M)\) lie between structural positive
constants on this band, so
\(M\min\{1,[|w|^2\ell(M)]^{\sigma(1-\kappa)/2}\) is comparable
to \(|w|^{\sigma(1-\kappa)}\). At the formal \(\kappa=0\)
endpoint, the corresponding logarithmic-square integral grows
at least like \(cT\log n\).

This defeats deriving this chosen canonical angular-reference norm
from small full-future source, small height, and small native work,
even along an actual evolved law. It does not exclude an alternative
uniform Hilbert factorization. The analytic one-mode factorization
recorded in GMI is available for (17).

## 7. Exact remaining distinction

The homogeneous family (2) shows that genuine future damping can
pay a complexity which is unbounded at the terminal time. The
small-source family (15) shows that a theorem using only small
source, near-bit size, and small native work would still be false
for the canonical reference, including after deterministic centering.

Neither family has two separated normalized anchor values. The
stationary family additionally has a nonzero original source and
only one positive-height supermartingale ledger. Passing its source
to zero collapses the oscillatory height to a constant. It supplies
no complementary two-color closure and no unrestricted-counterexample
claim.

The executable positive problem is to find an analogue of (13)
using the actual whole-future equation, exact anchor normalization,
and both colors, while allowing the original row to depend on phase
and mark radius.
