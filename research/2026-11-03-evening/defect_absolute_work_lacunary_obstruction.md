# Small original-profile energy does not pay absolute additive-test work

Date: 2026-11-03. Author: `/root/defect`.
Status: written self-contained auxiliary proof; independent audit requested.

This note gives an ACTUAL full-row calibration for the absolute-value
replacement of PGC's signed generator defect. The original profile is a
bounded classical homogeneous kinetic solution, the physical horizon is
fixed, and the large work occurs at positive physical elapsed ages. Its
one retained label is identically zero. There is no balanced two-anchor
family and no counterexample to the target Holder estimate.

## AWO1. Statement

Fix any `0<sigma<2`, two distinct positive constants `kappa,a`, and
`T=1`. Normalize the one-dimensional symmetric stable generator by

\[
 \mathcal L e^{i\xi x}=-|\xi|^\sigma e^{i\xi x},
 \qquad \mathcal L\phi=c_\sigma\operatorname{PV}
       \int[\phi(x+w)-\phi(x)]|w|^{-1-\sigma}dw.
\]

Thus the ACTUAL physical kernel is the fixed full row
`kappa c_sigma |w|^(-1-sigma)` and the additive reference is the
fixed full row with coefficient `a c_sigma`. Both lie in one fixed
strict ellipticity interval. Let

\[
 V_t=L_t^{\kappa},\quad V_0=0,\qquad
 X_t=X_0+\int_0^tV_s\,ds,
 \quad X_0\sim\operatorname{Unif}[0,2\pi],
\]

where `X0` is independent of the full stable velocity path. Position
is a real variable; periodic payoffs are used, not modified torus
dynamics. The initial phase law is supported in one fixed compact.

For every odd integer `N>=3` there is a smooth finite trigonometric
polynomial `f_N` with

\[
                 0\le f_N\le\varepsilon_N=N^{-1/2}
\]

such that the ACTUAL backward extension

\[
 U_N(t,x,v)=E_\kappa^{t,x,v}f_N(X_1)
\]

solves the BACKWARD equation
`(partial_t+v partial_x+kappa mathcal L_v)U_N=0`, and its exact original
martingale `M_t=U_N(t,X_t,V_t)` satisfies

\[
 \sup_{t\le1}E|M_t-0|\le\varepsilon_N,
 \quad \sup_{t\le1}E|M_t-0|^2\le\varepsilon_N^2,
 \quad E[M]_1
   =E\int_0^1\Gamma_{\kappa\mathcal L}U_N(t,X_t,V_t)dt
   \le\varepsilon_N^2.                              \tag{AWO1}
\]

Let `u_N=E_a^{t,x,v} f_N(X_1)` be the ADDITIVE-REFERENCE backward
extension of the SAME terminal payoff. There is `c_sigma,kappa,a>0`,
independent of `N`, such that

\[
 \boxed{\quad
 E_\kappa\int_{3/4}^{1}
  |(\kappa-a)\mathcal L_vu_N(t,X_t,V_t)|\,dt\ge c.
 \quad}                                             \tag{AWO2}
\]

In contrast, the full SIGNED PGC defect is exactly zero:

\[
 E_\kappa\int_0^1
       (\kappa-a)\mathcal L_vu_N(t,X_t,V_t)dt=0.       \tag{AWO3}
\]

Consequently no bound with a right side tending to zero solely with
the one-color original fidelity and martingale/jump-energy budgets
can pay the absolute work in AWO2 uniformly over this class.
The example does not invalidate a genuinely signed paired estimate.

## AWO2. Exact conversion to spatial stable-semigroup variation

Write `P_r=exp(r mathcal L_x)` on periodic functions. For `h=1-t`,
the characteristic function of the stable integral gives exactly

\[
 E_b^{t,x,v}f(X_1)
   =P_{b h^{1+\sigma}/(1+\sigma)}f(x+hv),\qquad b>0. \tag{AWO4}
\]

Indeed the random spatial increment is
`int_t^1 (1-r)dL_r^b`, whose characteristic exponent is
`b |xi|^sigma int_0^h r^sigma dr`.
For a finite trigonometric polynomial this also proves the
backward equation by direct differentiation, including the terminal
one-sided classical interpretation. The profile is smooth in phase;
no derivative norm is used in AWO1--2.

For any periodic bounded function `g`, conditioning on the entire
velocity path shows that `X_t+hV_t` modulo `2pi` is uniform. Hence
with normalized spatial `L1` norm on `[0,2pi]`,

\[
 E_\kappa|\mathcal L_v P_r f(X_t+hV_t)|
             =h^\sigma\|\mathcal L_xP_r f\|_1.
\]

No velocity moment is invoked. With
`r_*=a(1/4)^(1+sigma)/(1+sigma)`, changing variables
`r=a h^(1+sigma)/(1+sigma)` gives the literal identity

\[
 E_\kappa\int_{3/4}^1
  |(\kappa-a)\mathcal L_vu_f|dt
    ={ |\kappa-a|\over a}
       \int_0^{r_*}\|\partial_rP_r f\|_1dr.          \tag{AWO5}
\]

This is absolute ORIGINAL-law work, not a derivative of a reference
expectation. Every physical receiving mark is retained.

## AWO3. A bounded majority polynomial

For odd `N`, define on `[-1,1]^N`

\[
 H_N(z)=2^{-N}\sum_{e\in\{-1,1\}^N}
       1_{\{\sum e_j>0\}}\prod_{j=1}^N(1+e_jz_j).
                                                               \tag{AWO6}
\]

The product weights are nonnegative and sum to one, so
`0<=H_N<=1`. This is the multilinear extension of majority.
It is nondecreasing in each coordinate: conditional on all other
bits, changing bit `j` from minus to plus cannot decrease majority.
Its constant coefficient is `1/2`. Its coefficient of each single
coordinate is

\[
 b_N=2^{-N}\binom{N-1}{(N-1)/2}>0,
       \qquad b_N\ge {1\over 2\sqrt{2N}}.             \tag{AWO7}
\]

For completeness the coefficient equals one half the probability
that the other `N-1` unbiased bits sum to zero. The displayed lower
bound follows, for `N=2m+1`, from
`binom(2m,m)/4^m >= 1/(2 sqrt(m))`, `m>=1`;
the latter follows by induction from
`(2m+1)/(2m+2) >= sqrt(m/(m+1))`.

Choose positive integer frequencies `K_j=K_1 R^(j-1)` with integer
`R>=4` to be enlarged below, and put

\[
 F_N(x)=H_N(\cos K_1x,\ldots,\cos K_Nx),
\]
\[
 M_j(x)=H_N(\cos K_1x,\ldots,\cos K_jx,0,\ldots,0),
       \quad 0\le j\le N.                            \tag{AWO8}
\]

Here `M_0=1/2`, `M_N=F_N`, and all these functions lie in `[0,1]`.
No independence of the phases `K_j x` is assumed.
Multilinearity gives

\[
 M_j-M_{j-1}=\cos(K_jx) A_j(x),\quad A_j\ge0,         \tag{AWO9}
\]

where `A_j` is a trigonometric polynomial supported at frequencies
of size at most `L_{j-1}=sum_(l<j) K_l`. Its mean is exactly `b_N`:
every nonconstant monomial has a frequency which is a signed sum of
a nonempty subset of the lower `K_l`, and superincreasing frequencies
make that sum nonzero. The Fourier series of `|cos K_jx|` is supported
at `0, plus/minus 2nK_j`, `n>=1`. None of its nonzero frequencies can
pair with `A_j`. Since the mean of absolute cosine is `2/pi`,

\[
              \|M_j-M_{j-1}\|_1={2\over\pi}b_N.     \tag{AWO10}
\]

The sign `A_j>=0` is essential. Thus the `N` exact coarse-to-fine
increments have total `L1` size `2Nb_N/pi`, of order `sqrt(N)`,
although the terminal polynomial is bounded by one.

## AWO4. Stable smoothing isolates all the increments

Let `L_j=sum_(l<=j)K_l` and `D_j=K_(j+1)-L_j`, `1<=j<N`.
The Fourier support of `M_j` is contained in `|n|<=L_j`.
Every Fourier mode of `F_N-M_j` contains a larger frequency and has
absolute value at least `D_j`; the largest frequency in any signed
sum dominates the sum of all smaller ones. Consequently these are
disjoint frequency sets, and both orthogonal projections have `L2`
norm at most `||F_N||_2<=1`.

Set `eta_N=b_N/(8pi)`. Enlarge the integer `R` until

\[
 (R-2)^\sigma\ge {2\over\eta_N}\log{2\over\eta_N}.  \tag{AWO11}
\]

For `1<=j<N`, put

\[
             r_j={\log(2/\eta_N)\over D_j^\sigma}.
\]

Since `D_j/L_j>=R-2`, the low modes satisfy
`r_j L_j^sigma<=eta_N/2`, while the high-mode multiplier is at
most `eta_N/2`. Parseval and `|1-exp(-z)|<=z` therefore give

\[
                   \|P_{r_j}F_N-M_j\|_1
                \le\|P_{r_j}F_N-M_j\|_2\le\eta_N.  \tag{AWO12}
\]

The `D_j` increase strictly, so these `r_j` decrease strictly.
Choose the integer `K_1` so large that `r_1<r_*` and
`exp(-r_* K_1^sigma)<=eta_N`. All nonzero Fourier modes of `F_N`
have size at least `K_1`, so also

\[
                 \|P_{r_*}F_N-M_0\|_1\le\eta_N.     \tag{AWO13}
\]

Finally take `r_0=r_*`, `r_N=0`. The ordinary fundamental theorem
of calculus for the finite polynomial and the triangle inequality
on each interval imply

\[
\begin{split}
 \int_0^{r_*}\|\partial_rP_rF_N\|_1dr
 &\ge\sum_{j=1}^N
          \|P_{r_j}F_N-P_{r_{j-1}}F_N\|_1\\
 &\ge N\left({2b_N\over\pi}-2\eta_N\right)
   ={7\over4\pi}Nb_N\ge c_0\sqrt N.                \tag{AWO14}
\end{split}
\]

At the terminal endpoint the approximation error is actually zero;
the uniform `2eta_N` subtraction only weakens the bound.

## AWO5. Finish the actual-law construction

Take `f_N=epsilon_N F_N`, `epsilon_N=N^(-1/2)`.
Formula AWO4 defines both the original classical profile and the
reference backward test. Since `U_N(t,X_t,V_t)` is the conditional
expectation of the bounded terminal payoff, it is a true bounded
martingale, with exact jump bracket given by its original receiving
energy. There is no continuous martingale part for this classical
profile: position is finite variation and velocity is pure jump.
Boundedness immediately gives AWO1.

AWO5 and AWO14 give AWO2 with the fixed positive constant
`c=(|kappa-a|/a)c_0`.
For the signed identity, the actual terminal spatial coordinate and
the reference terminal spatial coordinate are both uniform modulo
`2pi`, because of the independent uniform initial position.
Their common payoff expectation is `epsilon_N/2`. PGC's signed
Dynkin identity, or simply integration of the zero spatial mean of
`mathcal L_x P_r f_N` at each physical time, proves AWO3 exactly.

## AWO6. Scope and consequences for the next proof step

The original target-sign homogeneous solution associated with this
backward profile is `F_N(tau,x,v)=U_N(1-tau,x,-v)`, which satisfies
`partial_tau F_N+v partial_x F_N=kappa mathcal L_v F_N`. This
reflection identifies the sign convention; no target interior estimate
is contradicted.

The full physical kernel is fixed and additive throughout. The
reference is another fixed admissible additive row. The domain for
this calibration is the whole phase space. All final polynomials are
smooth and finite, all physical times and initial supports are fixed,
and no source, killing, exit, or row replacement is present.
The frequency separation may grow with `N`; no uniform derivative
norm is claimed or used. The work uses remaining reference ages
`1-t` tending to zero, despite the positive elapsed physical ages.
A bound with a fixed positive TERMINAL buffer is outside this
refutation. The exact normalized sharp-profile Holder modulus and its
O(alpha) two-anchor fidelity are not supplied by this calibration.

This refutes an ABSOLUTE-work deduction from one-color fidelity,
bounded amplitude, compact initialization, and the original bracket.
Its signed defect vanishes, so it supports the need to keep PGC's
signed state/age cancellations. It does not refute a bound using the
normalized balanced two-anchor premises, a different reference
selected from the profile, or another genuinely signed comparison.
It does not produce a target counterexample.

Exact prior interface read: PGC,
`../2026-11-03-window/communication_profile_visible_generator_comparison.md`,
Git blob `da1ca2b7a99d41fb75b4de470c12b09901ae22cc`, with its required
classical-composition companion. The construction and proof above
use no unverified external theorem.
