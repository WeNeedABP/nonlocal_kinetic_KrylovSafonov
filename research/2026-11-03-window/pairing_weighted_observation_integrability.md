# A full-tail spatial-observation integrability bound from covariance inversion

Date: 2026-11-03. Author: /root/intrinsic_pairing.
Status: new quantitative consequence of WPC and the inherited positive
moment-tensor estimate. Independent reconstruction requested.
This is a scale-dependent bound, not uniform projected integrability.

Exact inputs read:

- WPC, \`pairing_weighted_terminal_covariance.md\`,
  \`ef9838c4db8294f9d8ab31d6b5c99683bf64f41b\`.
- PWI, \`../../projected_weighted_compensated_integrability_20261027a.md\`,
  \`1d762b3b0f152ea96e8d4ef8a0125599f144223c\`.
- MI, \`../../moment_interaction.md\`,
  \`eac872ed9584705971170a3f79db6be08550a871\`, for comparison with
  the scalar determinant/interaction mechanism.

The external compensated-integrability input was checked again directly:
Denis Serre, *Compensated integrability. Applications to the Vlasov--Poisson
equation and other models in mathematical physics*, arXiv:1803.02641v3,
Theorem 2.2 and its measure-valued extension on printed page 6; determinant
measure convention on printed page 5.
Primary source: <https://arxiv.org/pdf/1803.02641>.
Only that theorem is imported. The actual kinetic matrix and every
observation/interpolation step are given below.

## PWC1. Statement

Let \((X,V)\) be an actual conservative full-tail law in WPC, in arbitrary
dimension \(d\) and order \(0<\sigma<2\), on \([0,T]\). No initial moment
or density is assumed. Put
\[
 w(v)=e^{-|v|^2},\qquad
 \mu_w(dt,dx)=dt\,E[w(V_t)\delta_{X_t}(dx)].
\]
For the same positive spatial kernel with
\(|\nabla k|\le A k\), let
\[
 \rho_\ell(t,x)=E[w(V_t)k_\ell(x-X_t)].                \tag{PWC1}
\]
Fix a positive-time buffer \(0<t_0<T\). Let \(\beta,p_*,a_*\) be WPC's
structural constants:
\[
 p_*=\frac2\beta+\frac2{\sigma(1+\sigma)},\qquad
 a_*=\frac2{1+\sigma}.
\]
For every
\[
 0<q<1/p_*,
 \qquad
 \theta=\frac{q}{d(q+1)}
       <\frac1{d(p_*+1)},                            \tag{PWC2}
\]
one has, uniformly for all sufficiently small \(\ell\),
\[
 \boxed{\quad
 \int_{t_0}^T\!\int_{\mathbb R^d}
       \rho_\ell(t,x)^{1+\theta}\,dxdt
       \le C_{q,t_0,T}\,
                \ell^{-a_*d\theta}.
 \quad}                                              \tag{PWC3}
\]
The constants are structural, including the kernel score bound; they
do not involve moments of the original stable tail.

The same statement holds with a fixed lower stable floor only for small
jumps, with the SBG time restriction and its structural constants.
It also holds for a normalized law conditioned on an initially known
immutable color, because that law retains the original conditional
characteristics. This is not conditioning on a terminal event.

## PWC2. The actual positive matrix and its full divergence

Let \(a(v)=(1,v)\in\mathbb R^{d+1}\), and define the matrix measure on
spacetime
\[
 M(dt,dx)=dt\,E[w(V_t)a(V_t)\otimes a(V_t)\delta_{X_t}(dx)],
 \qquad 0<t<T,                                       \tag{PWC4}
\]
extended by zero outside this time interval.
It is positive symmetric and has finite total mass, since
\(w(v)(1+|v|^2)\) is bounded.

For row \(i\), use the original bounded \(C^2\) velocity test
\(\phi_i(v)=w(v)a_i(v)\), where \(i=0,\ldots,d\).
The original martingale formula gives, in the open time interval,
\[
 (\operatorname{Div}M)_i
       =dt\,E[(L_t\phi_i)(V_t)\delta_{X_t}].          \tag{PWC5}
\]
The physical flux in this equality is exactly
\(E[V_j\phi_i(V_t)\delta_{X_t}]\), which is the \((i,j)\) entry of
PWC4. Thus no clipped-velocity flux is substituted.

Evenness allows the centered second-difference expression for
\(L_t\phi_i\). The fixed bounded \(C^2\) norms of \(\phi_i\) and the
original stable upper row give
\[
 \sup_{t,\omega}|(L_t\phi_i)(V_t)|
       \le C_{d,\sigma}\Lambda.                     \tag{PWC6}
\]
This estimate uses \(|w|^2\) for small increments and a constant for
large increments, so it holds at every order and without a first
moment of the tail.

Extension by zero adds the TRUE time faces
\[
 E[\phi_i(V_0)\delta_{X_0}]\,\delta_0
      -E[\phi_i(V_T)\delta_{X_T}]\,\delta_T
\]
to PWC5. Their variations are bounded by fixed norms of \(\phi_i\).
Consequently
\[
 D:=\|\operatorname{Div}M\|
       \le C_{d,\sigma}(1+\Lambda T).                \tag{PWC7}
\]
There is no claim that \(L_t w/w\), or \(L_t(wv_i)/w\), is bounded.
PWC7 is an ABSOLUTE finite-measure source estimate. It is insufficient
by itself for CAO's bounded relative-source hypothesis.

## PWC3. Observation preserves the exact tensor estimate

Convolve PWC4 only in the spatial variables:
\[
 M_\ell=k_\ell*_x M.
\]
The resulting matrix has a density on \((0,T)\times\mathbb R^d\);
the time faces remain in its divergence. Spatial convolution commutes
with every distributional row derivative and contracts finite-measure
variation, so
\[
 M_\ell\succeq0,\qquad
 \|M_\ell\|\le\|M\|,\qquad
 \|\operatorname{Div}M_\ell\|\le D.                  \tag{PWC8}
\]

Serre's theorem in dimension \(d+1\), together with PWI's whole-space
cutoff argument, gives
\[
 \int_{\mathbb R^{1+d}}(\det M_\ell)^{1/d}
           \le C_d D^{1+1/d}.                       \tag{PWC9}
\]
For completeness, cut off \(M_\ell\) by a smooth spatial-time function
equal to one on a ball of radius \(R\), supported in its double, with
gradient \(O(1/R)\). Its extra divergence costs at most
\(C\|M_\ell\|/R\), and its normal trace vanishes on a larger ball.
Apply the bounded-domain theorem and then Fatou as \(R\to\infty\).
This retains the time faces already present in PWC8.

At almost every \((t,x)\), disintegrate the weighted observed law.
With its posterior mean \(m_\ell\) and covariance \(\Sigma_\ell\),
\[
 M_\ell
   =\rho_\ell
      \begin{pmatrix}
       1&m_\ell^T\\
       m_\ell&\Sigma_\ell+m_\ell\otimes m_\ell
      \end{pmatrix},
 \qquad
 \det M_\ell=\rho_\ell^{d+1}\det\Sigma_\ell.          \tag{PWC10}
\]
The posterior is precisely WPC's choice
\(\mathfrak a=w(V_t)\). Therefore PWC9 becomes
\[
 \int_0^T\!\int
   \rho_\ell^{1+1/d}(\det\Sigma_\ell)^{1/d}
       \le C_dD^{1+1/d}.                            \tag{PWC11}
\]
This is an estimate for the spatially observed actual law. It does not
require a density before observation.

## PWC4. Exact interpolation with WPC

Let \(\zeta_\ell=\lambda_{\min}\Sigma_\ell\).
For each \(t\ge t_0\), WPC applies with the entire original interval
\([0,t]\), once
\(c_*\ell^{\sigma/(1+\sigma)}\le t_0\).
Its Gaussian terminal weight has finite selected second moment.
Thus
\[
 \int_{t_0}^T\!\int\rho_\ell\zeta_\ell^{-q}
       \le C_q(T-t_0)\ell^{-a_*q}.                  \tag{PWC12}
\]
The covariance is positive definite at every output, as WPC proves;
one could also use the finite inverse-moment conclusion almost
everywhere for the following interpolation.

Since \((\det\Sigma_\ell)^{1/d}\ge\zeta_\ell\), PWC11 bounds
\(\int\rho_\ell^{1+1/d}\zeta_\ell\). The exact factorization is
\[
 \rho_\ell^{1+\theta}
   =
   (\rho_\ell^{1+1/d}\zeta_\ell)^{q/(q+1)}
   (\rho_\ell\zeta_\ell^{-q})^{1/(q+1)},
 \qquad \theta=\frac{q}{d(q+1)}.                    \tag{PWC13}
\]
Hölder on spacetime, then PWC11--12, gives
\[
 \int_{t_0}^T\!\int\rho_\ell^{1+\theta}
 \le
 [C_dD^{1+1/d}]^{q/(q+1)}
 [C_q(T-t_0)\ell^{-a_*q}]^{1/(q+1)}.
\]
Because \(q/(q+1)=d\theta\), this is exactly PWC3.
There is no exchange of an observation limit with a nonlinear
covariance or determinant.

## PWC5. A spatial-thickening consequence, and its limitations

For a Borel spacetime set \(E\subset[t_0,T]\times\mathbb R^d\), let
\[
 E^{(\ell)}
   =\{(t,y):\operatorname{dist}(y,E_t)<\ell\}
\]
be its spatial thickening, with Lebesgue outer measure if necessary.
The positive continuous kernel has positive mass on the unit ball.
For each \(x\in E_t\), the entire ball \(B(x,\ell)\) lies in the
thickening (up to its boundary). Tonelli therefore gives
\[
 \mu_w(E)
   \le c_k^{-1}\int_{E^{(\ell)}}\rho_\ell(t,y)\,dydt,
 \qquad c_k=\int_{B_1}k(z)dz>0.                     \tag{PWC14}
\]
PWC3 and Hölder yield
\[
 \boxed{\quad
 \mu_w(E)\le C
  \left[\frac{|E^{(\ell)}|}
                  {\ell^{a_*d}}\right]^{\theta/(1+\theta)}.
 \quad}                                              \tag{PWC15}
\]
Hence \(\mu_w(E)=0\), and also the unweighted original occupation
\(\mu(E)=0\), whenever
\[
          |E^{(\ell)}|=o(\ell^{\,2d/(1+\sigma)}).
                                                               \tag{PWC16}
\]
The last implication uses only \(w(V_t)>0\): a nonnegative strictly
positive weight cannot erase positive original occupation mass.

For example, a compact carrier whose time-integrated spatial
thickening satisfies
\(|E^{(\ell)}|\le C\ell^{d-D}\) is excluded if
\[
            D<d\frac{\sigma-1}{1+\sigma}.            \tag{PWC17}
\]
This example is nontrivial only for \(\sigma>1\), and states an
integrated Minkowski-volume condition, not a conclusion about an
arbitrary carrier's Hausdorff dimension. PTC's separate projection
concentration can be stronger on some such sets.

The upper bound in PWC3 diverges as \(\ell\to0\). Therefore it does
NOT give PWI5's scale-independent determinant tail, uniform
integrability of the unobserved occupation, or common-clock overlap.
Nor does positivity of every observed covariance pass to the exact
conditional covariance at zero observation. The latter may degenerate
while the displayed scale-dependent bounds remain true.

In scalar high order, inherited NVC has a stronger pointwise
weighted covariance floor in its stated proper class. PWC's addition
is the full-tail, arbitrary-dimension and all-order derivation with
no initial moment premise, using only bounded velocity tests and
actual conditional characteristics. At low order the numerical
density-growth exponent may be weaker than trivial spatial bounds;
the formula is retained with that limitation.
