# A convex forward-action quotient contracts under copying, but its colored repair can be infeasible

Date: 2026-11-09. Author: /root/paired_trace.
Abbreviation: FQM. Status: auxiliary convex lemma and exact periodic
method obstruction; independent audit requested. No native TSC overlap,
Euclidean target counterexample, or unrestricted regularity is claimed.

## 1. A fixed full forward action and a finite mark-weighted quotient

Let \(\mu\) be a finite nonnegative phase measure on
\(\mathbb R_x^d\times\mathbb R_v^d\), and let
\(\nu(dw)=|w|^{-d-\sigma}dw\). Fix one even reference coefficient
\(a_0(w)\in[\lambda,\Lambda]\), independent of phase, and a finite
positive even mark measure
\[
                 \Pi(dw)=\varpi(w)\nu(dw),
       \qquad 0<\varpi(w)<\infty\quad\nu\text{-a.e.}   \tag{FQM1}
\]
One may normalize \(\Pi\) to have mass one. Its weight is FIXED while
the observation varies. For a row \(k\), the full forward distribution
is defined by
\[
 \langle L_k^*\mu,\phi\rangle
       =\frac12\int\mu(dz)\int k(z,w)\delta_w^2\phi(z)\nu(dw),
                         \qquad\phi\in C_c^\infty.     \tag{FQM2}
\]
There is no mark truncation in this constraint. The absolute test bound
\(|\delta_w^2\phi|\le C_\phi\min(|w|^2,1)\) makes it well defined.

For a specified feasible full forward distribution \(F\), set
\[
 \mathcal K(\mu,F)=\{k:\lambda\le k\le\Lambda,\ k(z,w)=k(z,-w),
                                     \ L_k^*\mu=F\},
\]
\[
 \mathcal E_\Pi(\mu,F)=\min_{k\in\mathcal K(\mu,F)}
          \int\mu(dz)\int|k(z,w)-a_0(w)|^2\Pi(dw).     \tag{FQM3}
\]
The minimum exists and is unique modulo \(\mu\otimes\nu\)-null sets.
Indeed the even structural box is weak-* compact in
\(L^\infty(\mu\otimes\nu)\). Each constraint FQM2 is weak-* closed,
because its test integrand is in \(L^1(\mu\otimes\nu)\). The quadratic
objective is weak-* lower semicontinuous; for example it is the supremum
of its affine integral minorants. Strict convexity and the strict
positivity of \(\varpi\) give uniqueness. A countable dense collection
of compact smooth tests defines the same feasible set. In particular
\[
       0\le\mathcal E_\Pi(\mu,F)
                 \le(\Lambda-\lambda)^2\mu(\mathbb R^{2d})\Pi(\mathbb R^d).
                                                               \tag{FQM4}
\]
This functional depends only on the full forward action, not on a chosen
representative of the original row. If \(F=L_{a_0}^*\mu\), it is zero
and its unique minimizing representative is \(a_0\). In particular the
entire forward-null KJN family has zero relative value at each physical
time, despite the original rows' changing truncated covariance labels.

## 2. Convolution preserves the uncolored feasible set and contracts the value

Let \(g\) be a nonnegative phase convolution kernel of mass one. For any
feasible \(k\), put
\[
 p=\mu*g,\qquad p(z)k_g(z,w)=(\mu k(\cdot,w))*g(z).    \tag{FQM5}
\]
Where \(p=0\), choose any structural even row. Conditional averaging
retains the same even structural box. Velocity translations commute
with every phase translation, so FQM2 gives exactly
\[
                          L_{k_g}^*p=F*g.               \tag{FQM6}
\]
For each mark, conditional Jensen applied to FQM5 yields
\[
 \int p(z)|k_g(z,w)-a_0(w)|^2dz
              \le\int|k(z,w)-a_0(w)|^2\mu(dz).
\]
Integrating the SAME mark weight and minimizing proves
\[
              \mathcal E_\Pi(\mu*g,F*g)
                              \le\mathcal E_\Pi(\mu,F).\tag{FQM7}
\]
Equivalently the flux functional is the convex perspective
\((p,q)\mapsto|q-a_0p|^2/p\), integrated in phase and mark. This is a
genuine quotient-by-forward-null improvement over retaining the
original scale-dependent coefficient label.

## 3. The precise Gaussian de Bruijn inequality

Fix a positive definite phase matrix \(A\), let \(S_\theta\) have
Gaussian covariance \(2\theta A\), and put
\[
 p_\theta=S_\theta\mu,\quad F_\theta=S_\theta F,
 \quad E(\theta)=\mathcal E_\Pi(p_\theta,F_\theta).
\]
Let \(k_\theta\) denote the minimizer. The value is nonincreasing and
bounded. Define its extended weak-gradient energy
\[
 \mathcal I(\theta)=\int p_\theta(z)
            \int|\nabla_zk_\theta(z,w)|_A^2\Pi(dw)dz,  \tag{FQM8}
\]
with value infinity when the weighted weak derivative is absent.
For \(0<\theta_0<\theta_1\),
\[
            2\int_{\theta_0}^{\theta_1}\mathcal I(\theta)d\theta
                              \le E(\theta_0)-E(\theta_1).\tag{FQM9}
\]

Here are the minimization and differentiation details. At a fixed
\(\theta\), propagate its minimizing flux, rather than differentiating
the minimizer: write
\[
 p_r=S_rp_\theta,\qquad
 q_r(w)=S_r[p_\theta(k_\theta(w)-a_0(w))],
 \qquad e_\theta(r)=\int\!\int q_r(w)^2/p_r\,dz\,\Pi(dw).
\]
It stays feasible at \(\theta+r\), so
\(E(\theta+r)\le e_\theta(r)\) and
\(e_\theta(0)=E(\theta)\). The exact perspective heat identity is
\[
 -\frac{d}{dr}e_\theta(r)
       =2\int p_r\int|\nabla(q_r/p_r)|_A^2\Pi(dw)dz.    \tag{FQM10}
\]
For \(r>0\), this follows by integration by parts and then spatial
cutoffs; bounded conditional coefficients and Gaussian smoothing give
finite integrated scores. Truncating mark integrals and using positivity
handles the finite mark measure. As \(r\downarrow0\), weak-gradient
lower semicontinuity bounds the liminf of the right-hand energy by
\(2\mathcal I(\theta)\), including the infinite case. Thus
\[
       \limsup_{r\downarrow0}
          \frac{E(\theta+r)-E(\theta)}r
                                      \le-2\mathcal I(\theta).
\]
The bounded monotone function \(E\) is differentiable almost everywhere,
and its total drop dominates the integral of \(-E'\). This proves FQM9.

There is no tacit measurable-selection premise here. On any compact
positive \(\theta\)-interval, use the common weak-* compact metrizable
structural box in \(L^\infty(dz\otimes\nu)\). The Gaussian densities
vary continuously in \(L^1\), the countable distribution constraints
are Borel, and the objective is jointly Borel and weak-* lower
semicontinuous. Since \(E\) is monotone and hence Borel, the graph of
its unique minimizer is Borel. Uniqueness gives a measurable minimizer
map. The gradient energy can be expressed as a supremum over countably
many compact smooth dual tests, hence is measurable as well.

FQM9 is an observation-parameter statement. It does not differentiate
physical time, commute kinetic transport through a fixed Gaussian, or
change the mark weight with the observation scale. A varying kinetic
Gaussian covariance can use the same argument with its actual
nonnegative covariance derivative; a radius-dependent \(\Pi\) introduces
an additional variation which FQM9 does not pay.

## 4. Exact full signed current at a copied two-color prior

For a prior \(\mu_0+\mu_1=\mu\), retain ONE original common row \(k\)
and let \(F_i=L_k^*\mu_i\), \(F=F_0+F_1\). After a common convolution
set \(p_i=\mu_i*g\), \(p=p_0+p_1\), \(b=p_1/p\). The physical copied
current, with no subtraction of any additive floor, is
\[
 \mathcal C_g=\int[2b(F_1*g)-b^2(F*g)]dz.              \tag{FQM11}
\]
Its exact full-row expression is
\[
 \mathcal C_g=\int p(z)\int
       \{c(z,w)\delta_w^2 b(z)-\bar k(z,w)(\Delta_wb(z))^2\}
                                                     \nu(dw)dz,\tag{FQM12}
\]
where \(\bar k=E[k\mid O=z]\),
\(c=\operatorname{Cov}(I,k\mid O=z)\), and \(I\in\{0,1\}\) is the
original tag. Before even symmetrization the cross term is
\(2c\Delta_wb\). This identity includes the ENTIRE original negative
square and the full stable tail. It follows by applying the forward
actions to \(2Ib-b^2\); no positive part has been discarded.

The uncolored constraint in FQM3 preserves \(F\) but does not preserve
\(F_1\). The following example makes this distinction quantitative.

## 5. An exact periodic witness with zero quotient and positive full current

This subsection is on the velocity torus \(\mathbb T=\mathbb R/(2\pi\mathbb Z)\)
with normalized Haar measure. Jumps are still integrated against the
full real-line stable measure \(\nu(dw)=|w|^{-1-\sigma}dw\), acting on
periodic tests. It is a periodic method guard, not a Euclidean kinetic
native family. Fix ANY \(0<\sigma<2\), \(k_0>0\), and
\(0<\delta<k_0\); the structural interval is fixed once as
\([k_0-\delta,k_0+\delta]\).

Let
\[
 A_0(u)=1_{\{1/2<|u|<5/8\}},\qquad
 B_0(u)=1_{\{7/8<|u|<1\}},
\]
and write
\(\psi_H(q)=\int(1-\cos(qu))H(u)\nu(du)\),
\(M_H=\int u^2H(u)\nu(du)\). Define
\[
 D(u)=\frac{\psi_{B_0}(1)A_0(u)-\psi_{A_0}(1)B_0(u)}{C_0},
 \qquad C_0=\max(\psi_{A_0}(1),\psi_{B_0}(1)).         \tag{FQM13}
\]
Then \(D\) is even, \(|D|\le1\), \(\psi_D(1)=0\), and
\[
 M_D=\frac{\psi_{B_0}(1)M_{A_0}-\psi_{A_0}(1)M_{B_0}}{C_0}<0.
                                                               \tag{FQM14}
\]
The last sign follows because \((1-\cos u)/u^2\) is strictly decreasing
on \((0,\pi)\), and the entire \(A_0\) annulus lies below the
\(B_0\) annulus. This is the same elementary annular symbol separation
used in KJN; it is not a new nullspace construction.

For a large integer \(\ell\), put \(N=\ell+1\),
\(D_\ell(w)=D(\ell w)\), and
\[
             k(v,w)=k_0+\delta\cos(\ell v)D_\ell(w).   \tag{FQM15}
\]
The full total prior is \(\mu=1\). Its forward action is exactly zero:
\[
 L_k^*1=\delta L_{D_\ell}\cos(\ell v)
             =-\delta\ell^\sigma\psi_D(1)\cos(\ell v)=0.\tag{FQM16}
\]
Thus with reference \(a_0=k_0\), the quotient in FQM3 is zero for EVERY
positive finite \(\Pi\), and remains zero after every Gaussian copy.
Its minimizing representative is the constant \(k_0\), and its
de Bruijn dissipation is identically zero.

There is also a genuine stationary torus jump law with row FQM15.
Its perturbation is supported on one finite mark annulus. Interlace a
baseline with row \(k_0-\delta1_{\operatorname{supp}D_\ell}\) and
finite proposals of rate measure
\(2\delta1_{\operatorname{supp}D_\ell}\nu(dw)dt\), accepting a mark
with probability \((1+\cos(\ell v)D_\ell(w))/2\). This realizes FQM15.
The bounded finite-rate perturbation gives uniqueness of its forward
equation by the Duhamel formula and total-variation Gronwall. FQM16
therefore makes Haar measure stationary. This law claim is only on
the torus; it is not a kinetic real-space superposition assertion.

Let the initial label-one density be
\[
           f(v)=\tfrac12+a\cos v+b_*\cos(Nv),
           \qquad b_*=\tfrac18,                        \tag{FQM17}
\]
and label-zero density \(1-f\). Use the periodic heat convolution of
covariance \(2\theta\), with a FIXED \(\theta>0\), for example
\(\theta=1\). Its multiplier is \(\eta_m=e^{-\theta m^2}\).
The copied total prior is still one, and the copied posterior is
\(S_\theta f\). Let
\[
 s_m=\psi_{D_\ell}(m)=\ell^\sigma\psi_D(m/\ell),
 \qquad \psi_\nu(m)=c_\sigma|m|^\sigma,
 \quad c_\sigma>0.
\]
Since \(D\) has finite fourth moment,
\[
              s_1=\tfrac12M_D\ell^{\sigma-2}
                                +O(\ell^{\sigma-4})\ne0\tag{FQM18}
\]
for all sufficiently large \(\ell\). Choose
\[
                    a=-\frac{\delta s_1b_*}{4k_0c_\sigma}.
                                                               \tag{FQM19}
\]
Because \(|s_1|\le c_\sigma\) and \(\delta<k_0\),
\(|a|\le b_*/4\), so \(0<f<1\) uniformly.

The colored forward action is the exact full action
\[
                    F_1=k_0L_\nu f
                                +\delta L_{D_\ell}(\cos(\ell v)f).
\]
For \(N\ge4\), product-to-sum and Fourier orthogonality give the
complete current, including all loss terms:
\[
 \begin{split}
 \mathcal C_\theta
  ={}&\eta_1^2 a\left[-k_0c_\sigma a-\frac\delta2s_1b_*\right]\\
     &+\eta_N^2 b_*\left[-k_0c_\sigma N^\sigma b_*
                                      -\frac\delta2s_Na\right].
 \end{split}                                                 \tag{FQM20}
\]
Every other Fourier mode of \(F_1\) is orthogonal to the copied
posterior, so there are no omitted contributions. The first line is
exactly
\[
                   \eta_1^2\frac{\delta^2s_1^2b_*^2}
                                                  {16k_0c_\sigma}>0.
\]
The absolute value of the second line is at most
\(C b_*^2N^\sigma e^{-2\theta N^2}\), since
\(|s_N|\le c_\sigma N^\sigma\). By FQM18, the positive line has
polynomial size \(c\ell^{2\sigma-4}\); it dominates that exponential
error for a sufficiently large but FIXED \(\ell\). Hence
\[
                          \mathcal C_\theta>0,
          \qquad \mathcal E_\Pi=0,\quad\mathcal I=0.    \tag{FQM21}
\]
This refutes an upper bound on the original full copied colored current
using only dissipation or variation of the uncolored minimized value.
The negative square of FQM12 has been retained, not estimated away.
The mechanism is transfer of a weakly observed high label mode into a
strongly observed low mode by an uncolored-forward-null row component.

## 6. Two-color common-row minimization is not preserved by copying

One might replace FQM3 by a minimum over ONE common row \(\kappa\) with
\[
             L_\kappa^*\mu_0=F_0,
             \qquad L_\kappa^*\mu_1=F_1.                \tag{FQM22}
\]
At the uncopied prior this set is nonempty because the original row
belongs to it. At the copied data of the example it is EMPTY, even if
the upper and lower structural bounds are dropped and arbitrary
nonnegative Markov rows are allowed.

Indeed if a common receiving row satisfied
\(L_\kappa^*p=F*g\) and \(L_\kappa^*(bp)=F_1*g\), duality and the
Markov product formula would force
\[
 \begin{split}
 \mathcal C_g
 &=\int p[2bL_\kappa b-L_\kappa(b^2)]\\
 &=-\int p(z)\int\kappa(z,w)(b(z+w)-b(z))^2\nu(dw)dz
 \le0.                                                     \tag{FQM23}
 \end{split}
\]
For a smooth periodic \(b\), every term is legitimate after even
pairing; the identity also holds for any admitted finite-energy Markov
generator. FQM21 contradicts FQM23. Thus the convolution-feasibility
step needed for FQM7--FQM10 fails for the simultaneous common-row
colored constraints. Defining its infimum to be infinity does not
restore a finite monotone potential.

Allowing a separate row for each color does preserve feasibility:
\[
             p_i\kappa_{i,g}=(\mu_i k)*g,
                       \qquad L_{\kappa_{i,g}}^*p_i=F_i*g.
\]
The sum of their separate perspective minima contracts and has its own
Gaussian dissipation. But those are color-dependent generators. At
the receiving posterior their current is still exactly
\[
 \int p\int\{2b(1-b)(\kappa_1-\kappa_0)\Delta_wb
                        -\bar\kappa(\Delta_wb)^2\}\nu(dw)dz,
 \quad \bar\kappa=(1-b)\kappa_0+b\kappa_1.               \tag{FQM24}
\]
Young's inequality gives the valid but generally infinite bound
\[
 \mathcal C_g\le\int p\int
       \frac{b^2(1-b)^2|\kappa_1-\kappa_0|^2}{\bar\kappa}
                                                        \nu(dw)dz.\tag{FQM25}
\]
This is an UNWEIGHTED stable mark action, not the finite-\(\Pi\)
potential or its observation gradient dissipation. The native problem
does not supply it. The common-source and same-law premises are also
lost if the separate rows are substituted into the physical process.

## 7. Remaining normalization, source and realization gates

Finiteness of \(\Pi\) pays a bounded quotient and a true Gaussian
telescope, but it does not pay every normalized fine-annulus quantity.
For the normalized small-mark covariance measure
\[
 m_R(dw)=c_{d,\sigma}R^{\sigma-2}|w|^2 1_{|w|\le R}\nu(dw),
                         \qquad m_R(\mathbb R^d)=1,
\]
the annulus \(R/2<|w|\le R\) has a fixed positive \(m_R\)-mass,
whereas its \(\Pi\)-mass tends to zero as \(R\downarrow0\). Thus
no structural embedding of all these normalized mark norms into a
single finite-\(\Pi\) norm is available by a measure comparison.
This is an exact normalization limitation, not a further counterexample
for a constrained minimizer. Choosing \(\Pi=m_R\) changes the
minimization problem with radius and adds an unpaid selection/weight
variation. Using \(\Pi=\nu\) removes this particular mismatch but can
make the original coefficient objective infinite.

Even a measurable minimizing row at each physical time preserves only
the specified one-time forward action. A genuine common kinetic law
with those marginals requires its own construction or superposition
theorem. The original pointwise profile inequalities, stopped
POSTfutures, conditional variation budgets and exit faces do not follow
from an uncolored forward distribution identity. Averaged generator
pairings against a legal fixed test ARE preserved by that identity;
this weaker fact is not a replacement for those conditional/source
requirements.

The periodic witness does not have the native persistent two-anchor
profile data or small original common-field variation. No Euclidean
localization or target counterexample is claimed here. The useful
positive output is the exact convex quotient lemma and its Gaussian
dissipation. Its color-current use requires a new argument beyond
uncolored forward feasibility; imposing the full common-row colored
constraints is explicitly not a convolution-stable repair.

## Provenance and novelty boundary

KJN, `research/2026-11-05-native-overlap/notes/` plus
`krylov_jump_actual_forward_null_telescope_obstruction.md`, blob
`0bc93e4f9a16932038df04ae60c83b05b8ee289b`, was read completely.
It already supplies actual full-forward-null perturbations and the
annular symbol separation used in FQM13--14. The present functional
quotients them out, so it does bypass THAT uncolored witness.

MC/FMC already establish the generic mixed conditional coefficient
covariance obstruction. CDQ,
`research/legacy-root/notes/2026-10-26/colored_duhamel_quotient_obstruction_20261026.md`,
blob `f037d2a37d6ab4816468b5bd2e85b6681d9b9f09`, was also read; its
Fourier-only posterior guard and color-tilt loss of evenness are separate
inherited limitations. New here are FQM3--10's precise convex
forward-action quotient, FQM20's full signed zero-quotient witness, and
the resulting emptiness of the common-row two-color copied feasible
set. None upgrades those method guards into a native counterexample.
