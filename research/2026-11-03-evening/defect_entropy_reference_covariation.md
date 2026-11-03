# Original-color covariation with the additive test vanishes at every order

Date: 2026-11-03. Author: `/root/defect`.
Status: complete auxiliary estimate; independent reconstruction requested.
Abbreviation: ERC. This pays a signed label-replacement term, not the
unweighted paired defect required by PGC.

## ERC1. Original law, source and reference test

Use EMR1--3 and the same whole-space MRP law. On a branch with retained
initial label `i` let `C=c` if `i=0`, and `C=1-c` if `i=1`. Then

\[
 0\le C\le1,\quad C=C_0+N+A,\quad
 EC_0+E\operatorname{TV}(A)\le K\alpha,
 \quad E\int_0^1\!\int|\Delta_wc|^2k_t(w)\nu(dw)dt
                                                        \le K\alpha.
                                                               \tag{ERC1}
\]

The finite-variation source is continuous, and all jumps use the actual
receiving profile values. Fix a constant isotropic additive reference a.
Let `0<=F<=1` be any terminal function with global kinetic alpha modulus
bounded by a structural constant, and put `u(t)=P^a_(t,1)F`.
The important application is `F=c(1,.)`; this is not required until the
product identity below. PSC2 gives, with `h=1-t`,

\[
            \|D_vu(t)\|_\infty
                       \le C h^{(\alpha-1)/\sigma}.    \tag{ERC2}
\]

The literal terminal shift from a present velocity mark includes `(h w,w)`.
EMR's first-increment weighted-energy lemma is valid for C in either
color because `|Delta C|=|Delta c|`.

## ERC2. Full-horizon absolute mixed receiving work

Use the same moving cutoff as EMR,

\[
 r_\alpha(h)=\rho h^{(2-\alpha)/(2\sigma)},\qquad0<\rho\le1.
\]

The coarse mixed work is bounded by EMR15, since `|Delta_wu|<=1`:

\[
 E\int_0^1\!\int_{|w|\ge r_\alpha(h)}
          |\Delta_wc\,\Delta_wu|k_t(w)\nu(dw)dt
 \le C\{\alpha L_\alpha+
           \rho^{-\sigma/2}\sqrt{\alpha L_\alpha}\},
 \qquad L_\alpha=\log(e/\alpha).                     \tag{ERC3}
\]

For the fine region, the actual upper row and ERC2 give the deterministic
bound

\[
\begin{split}
 E\int_0^1\!\int_{|w|<r_\alpha(h)}|\Delta_wu|^2k_t(w)\nu(dw)dt
 &\le C\rho^{2-\sigma}
       \int_0^1h^{-1+\alpha/\sigma+\alpha/2}dh\\
 &\le {C\over\alpha}\rho^{2-\sigma}.                 \tag{ERC4}
\end{split}
\]

The exponent follows by adding
`2(alpha-1)/sigma` from the squared current-phase derivative and
`(2-sigma)(2-alpha)/(2sigma)` from the squared-jump moment below
the cutoff. It is strictly larger than -1 for every fixed alpha>0.
Cauchy--Schwarz with the ORIGINAL full energy in ERC1 therefore yields

\[
 E\int_0^1\!\int_{|w|<r_\alpha(h)}
       |\Delta_wc\,\Delta_wu|k_t(w)\nu(dw)dt
                           \le C\rho^{1-\sigma/2}.    \tag{ERC5}
\]

Both terms refer to the SAME original law and physical clock. No
reference occupation or reference bracket has been substituted for
either factor in the Cauchy--Schwarz estimate.

Combining and choosing `rho=sqrt(alpha L_alpha)` gives, for every
fixed `0<sigma<2`,

\[
 \boxed{\quad
 E\int_0^1\!\int|\Delta_wc\,\Delta_wu|k_t(w)\nu(dw)dt
             \le C(\alpha L_\alpha)^{(2-\sigma)/4}
                      \longrightarrow0.
 \quad}                                               \tag{ERC6}
\]

The extra term `alpha L_alpha` is smaller for sufficiently small alpha
and is absorbed. Unlike the fine GENERATOR response in EMR, the fine
term here is a mixed first-increment product and benefits from the
original `O(alpha)` jump energy. This is why the vanishing rate has no
restriction `sigma<1`.

## ERC3. A paid signed replacement of the retained label by the profile

Now take the common terminal function `F=f=c(1,.)`. Write

\[
             G_t=(L_{k_t}-L_a)u(t,Z_{t-}).
\]

For each fixed alpha, EMR14--17 prove full-horizon integrability of this
drift and the exact original decomposition `du=G_tdt+dM^u_t`, with
the true terminal value u(1,Z_1)=f(Z_1). Its continuous martingale
part is zero on every compact pre-terminal interval: u is smooth,
the velocity process has no continuous martingale covariance, and
the position process has finite variation. The possible continuous
martingale part of the clipped c therefore has zero covariation
with `M^u`. Its jump covariation is exactly

\[
      E[c,u]_1=E\int_0^1\!\int
                         \Delta_wc\,\Delta_wu\,k_t(w)\nu(dw)dt.
                                                               \tag{ERC7}
\]

One may first work on a compact pre-terminal interval, use the ordinary
bounded stopped product identity, and pass to the full horizon. ERC6
gives absolute convergence of the cross term. The source variation is
integrable, and boundedness of c,u plus EMR's drift integrability pays
the remaining boundary and drift limits. This avoids presupposing an
unproved terminal covariation formula.

Apply the product formula to `(i-c)u`. The source of c, denoted B in
MRP, is continuous; hence there is no additional jump product with it.
The exact expected identity is

\[
\begin{split}
 E_i\int_0^1(i-c)G_tdt
 &=E_i[(i-f)f]-E_i[(i-c_0)u(0,Z_0)]\\
 &\quad+E_i\int_0^1u(t,Z_{t-})dB_t
       +E_i\int_0^1\!\int\Delta_wc\,\Delta_wu\,k_t(w)\nu(dw)dt.
\end{split}                                                    \tag{ERC8}
\]

Initial and terminal wrong-color `L1` errors are `O(alpha)`, and the
source variation is `O(alpha)`. Therefore ERC6 proves

\[
 \boxed{\quad
 \left|E_i\int_0^1(i-c)(L_{k_i}-L_a)u\,dt\right|
          \le C(\alpha L_\alpha)^{(2-\sigma)/4}=o(1).
 \quad}                                               \tag{ERC9}
\]

No estimate of the absolute value of this whole signed drift integral
is claimed. The jump covariation itself, in contrast, was bounded in
absolute value before expectation and time integration.

For a balanced mixture of the two original laws, with retained initial
label I, `d_i=E_i integral G_i dt` gives the exact algebra

\[
 d_1-d_0=2E\int_0^1(2I-1)G_tdt
        =2E\int_0^1(2c-1)G_tdt
               +O((\alpha L_\alpha)^{(2-\sigma)/4}).   \tag{ERC10}
\]

The replacement uses the original common field c along the retained
mixture. It does not identify the two conditional rows, nor assume a
new common Markov selection in the MRP limit.

## ERC4. Exact remaining limitation

ERC10 pays the signed error in replacing I by c, but it does not pay
the remaining `2c-1` weighted generator defect. A product identity for
`c u` rewrites that remaining term in terms of its initial and terminal
values and the same small cross term; those boundary values can be of
order one and reproduce the original PGC comparison. They do not
produce a contradiction on their own.

Similarly, ERC6 is not a bound for the full bracket of u under the
original law. That bracket can remain much larger. It is the mixed
receiving work with the nearly pure original color that is controlled.
No new density, occupation transfer, or reference terminal fidelity is
inferred. The unresolved EMR coarse continuation-error contrast and
the unrestricted Holder target remain unresolved.

Sources: EMR, `defect_entropy_moving_cutoff_residual.md`, frozen
`badd6e46f0e7380cf14d952d7efcbc87311aee0f`; PSC's exact current-phase
derivative estimate and terminal interface; MRP's original bounded
color, continuous BV source and full receiving energy. The splitting,
optimization and signed product identity are derived above.
