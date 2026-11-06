# Matched-scale projected integrability from the actual posterior covariance

Date: 2026-11-06. Author: /root/kjn_audit.
Abbreviation: NPI.
Status: complete auxiliary candidate; independent audit requested.
The constants below are uniform in the actual jump law and the fixed
observation scale. Their displayed scale factors are not uniform as that
scale tends to zero.

## 1. Inputs and actual stopped occupation

Use the existing conservative kinetic law and fixed structural tuple
\((d,\sigma,\lambda,\Lambda)\) in
[NVP](krylov_actual_natural_observation_posterior.md), frozen blob
3b5b5cd83952cfdfa440f28b11b1d4858d381dce.
In particular the actual predictable row is increment-even and lies
between the two stable rows; \(X'=V\), the continuous velocity
martingale is absent, and the symmetric-truncation drift is zero.
No full phase density, conditional spatial density, or velocity moment
is assumed.

Let \(\tau\le T\) be any stopping time. All occupation below is
pre-stop occupation of this actual conservative continuation; actual
initial and stopped endpoint values are retained. Set
\[
 w(v)=e^{-|v|^2},\quad a(v)=(1,v),\quad
 M(dt,dx)=E[1_{\{t<\tau\}}w(V_t)a(V_t)\otimes a(V_t)
                         \delta_{X_t}(dx)]\,dt .
 \tag{NPI1}
\]
The established bounded-test current construction in
[PSH](../../../projected_singular_velocity_hyperplane_20261027a.md),
blob cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07, gives
\[
       D:=\|\operatorname{Div}_{t,x}M\|_{\mathcal M}
                  \le C_{d,\sigma}(1+\Lambda T).
 \tag{NPI2}
\]
Here each row is the actual current for the bounded smooth test
\(w(v)a_j(v)\). Its second derivatives and \(v\,w(v)a_j(v)\) are
bounded. The stable second difference bounds its generator. Ito's
formula gives the two true endpoint measures plus the generator
source, with no unbounded overshoot estimate.

The determinant-weighted estimate is
[PWI](../../../projected_weighted_compensated_integrability_20261027a.md),
blob 1d762b3b0f152ea96e8d4ef8a0125599f144223c.
Both source files were read completely. Its external input was
checked again in Denis Serre,
[Compensated integrability, arXiv:1803.02641v3](https://arxiv.org/html/1803.02641v3),
Theorem 2.2 and the following matrix-measure extension, together with
the preceding trace-based definition of the determinant measure.
The theorem bounds the \(L^{m/(m-1)}\) norm of the determinant
measure \((\det S)^{1/m}\) by the row-divergence mass, with boundary
trace added on bounded domains. Applying cutoffs and letting their
radius tend to infinity gives the whole-space version used here.

## 2. Fixed spatial observation and its exact divergence budget

Fix
\[
 0<h\le\min(T,1),\qquad \rho=h^{1/\sigma},
       \qquad \ell=h\rho=\rho^{1+\sigma}.
 \tag{NPI3}
\]
The parameter \(h\) is fixed over physical time. Let \(\phi_\ell\)
be the centered Gaussian density with covariance \(\ell^2 I_d\),
and convolve \(M\) in the spatial variable only:
\[
                 M_h=M*_{x}\phi_\ell.
\]
This convolution commutes with every component of row divergence,
including the time derivative. Hence
\[
       \|\operatorname{Div}M_h\|_{\mathcal M}\le D.
 \tag{NPI4}
\]
In particular no derivative of \(h\), artificial stopping boundary,
or discarded endpoint has been inserted. A time-varying scale would
require a separate source term and is not used.

Disintegrate the blurred weighted occupation as
\[
 E[1_{\{t<\tau\}}w(V_t)\phi_\ell(x-X_t)\delta_{V_t}(dv)]\,dt\,dx
                   =n_h(t,x)\,dt\,dx\,\pi_{h,t,x}(dv).
 \tag{NPI5}
\]
The velocity probability \(\pi_{h,t,x}\) is defined where \(n_h>0\).
All its moments are finite: after multiplication by \(n_h\), each
moment integral is bounded by a Gaussian-weighted velocity moment
of a subprobability law. Write
\[
 b_h=\int v\,\pi_h(dv),\qquad
 \Gamma_h=\int(v-b_h)\otimes(v-b_h)\,\pi_h(dv).
\]
Then
\[
 M_h=n_h
       \begin{pmatrix}1&b_h^T\\b_h&\Gamma_h+b_h\otimes b_h\end{pmatrix}
           \,dt\,dx,\qquad
        \det M_h=n_h^{d+1}\det\Gamma_h .
 \tag{NPI6}
\]
Consequently PWI and NPI4 give
\[
 I_h:=\int_{\mathbb R^{1+d}}
       n_h^{(d+1)/d}(\det\Gamma_h)^{1/d}\,dt\,dx
                     \le C_dD^{(d+1)/d}=:I_0.
 \tag{NPI7}
\]
For harmless logarithmic estimates below \(I_0\) may be replaced by
\(\max(1,I_0)\).

## 3. Actual natural-scale covariance tail

Let \(\beta\) be the structural exponent in the inherited conditional
PTC estimate, and put
\[
             \gamma=\frac{\beta\sigma}{d+\sigma},
             \qquad \delta=\frac{\gamma}{2d}>0.
 \tag{NPI8}
\]
For every physical \(t\ge h\), the observation in NPI5 is exactly
\(X_t+\ell N\) applied to the positive submeasure with actual path
weight \(1_{\{t<\tau\}}w(V_t)\le1\). NVP11 and NVP17 therefore give
\[
 \int_{\mathbb R^d} n_h(t,x)
          1_{\{\det\Gamma_h(t,x)<\kappa\rho^{2d}\}}\,dx
                    \le C\kappa^\delta,\qquad 0<\kappa\le1.
\]
After integration over the physical strip
\(\Omega_h=[h,T]\times\mathbb R^d\),
\[
 \int_{\Omega_h} n_h
          1_{\{\det\Gamma_h<\kappa\rho^{2d}\}}
                    \le CT\kappa^\delta.
 \tag{NPI9}
\]
The bound uses true subpopulation mass. In particular it does not
divide by a potentially small survival probability or Gaussian
weight normalization. It says nothing about times \(t<h\), which
may simply be omitted or paid by their occupation mass at most \(h\).

Let \(M_h^*=\int_{\Omega_h}n_h\le T\), and abbreviate
\(D_h(t,x)=\det\Gamma_h(t,x)/\rho^{2d}\).
NPI9 implies \(D_h>0\) at \(n_h\,dt\,dx\)-almost every point. For
\(0<a<\delta\), layer cake gives the more useful inverse moment
\[
 \int_{\Omega_h}n_h D_h^{-a}
              \le M_h^*+\frac{CTa}{\delta-a}.
 \tag{NPI10}
\]
Indeed \(D^{-a}\le1+
a\int_0^1\kappa^{-a-1}1_{\{D<\kappa\}}\,d\kappa\).
The same estimate with \(M_h^*\) replaced by
\(M_E=\int_E n_h\) holds when the integral is restricted to any
measurable \(E\subset\Omega_h\); the error term \(CTa/(\delta-a)\)
is unchanged. This restriction is made after observation and
uses the already established global tail, not a new conditional law.

## 4. Explicit spatial density gain and its scale cost

Define
\[
             p_*=
       1+\frac{\gamma}{d(\gamma+2)}>1.
 \tag{NPI11}
\]
For \(1<p<p_*\), put
\[
        \vartheta=d(p-1)\in(0,1),\qquad
        a=\frac{p-1}{1-d(p-1)}\in(0,\delta).
\]
The exact factorization
\[
 n_h^p
  =\bigl(n_h^{(d+1)/d}(\det\Gamma_h)^{1/d}\bigr)^\vartheta
       \bigl(n_h(\det\Gamma_h)^{-a}\bigr)^{1-\vartheta}
 \tag{NPI12}
\]
uses \(a(1-\vartheta)=\vartheta/d\). Holder's inequality,
NPI7, and NPI10 give
\[
 \boxed{\quad
 \int_{\Omega_h}n_h^p
 \le I_0^\vartheta\,\rho^{-2d(p-1)}
       \left(M_h^*+\frac{CTa}{\delta-a}\right)^{1-\vartheta}.
       \quad}
 \tag{NPI13}
\]
The same formula holds on any \(E\subset\Omega_h\), with \(M_h^*\)
replaced by \(M_E\). Thus, for each fixed \(1<p<p_*\),
\[
        \int_{\Omega_h}n_h^p
                 \le C_{p,T}\rho^{-2d(p-1)}
                 =C_{p,T}\ell^{-\frac{2d}{1+\sigma}(p-1)}.
 \tag{NPI14}
\]
All constants depend only on the structural tuple, \(T\), and \(p\).
The factor \(\rho^{-2d(p-1)}\) is part of the conclusion.

For comparison, Gaussian convolution alone gives
\[
       \int_{\Omega_h}n_h^p
                    \le C_{p,d}T\ell^{-d(p-1)}
                    =C_{p,d}T\rho^{-d(1+\sigma)(p-1)}.
 \tag{NPI15}
\]
Thus NPI14 improves that trivial exponent when \(1<\sigma<2\).
For \(\sigma=1\) it gives the same scale exponent; for \(0<\sigma<1\)
the trivial bound is stronger. NPI13 remains a valid dynamical
covariance estimate throughout \(0<\sigma<2\).

A corresponding set estimate follows directly by splitting according
to NPI9. For every Borel \(E\subset\Omega_h\),
\[
 \int_E n_h
 \le CT\kappa^\delta
       +C_dD\,\kappa^{-1/(d+1)}
          \rho^{-2d/(d+1)}|E|^{1/(d+1)}.
 \tag{NPI16}
\]
On optimizing \(0<\kappa\le1\) and using the total mass bound,
\[
 \int_E n_h\le C_T\min\left\{
       1,\left(\frac{|E|}{\rho^{2d}}\right)^\eta\right\},
 \qquad
        \eta=\frac{\gamma}{\gamma(d+1)+2d}.
 \tag{NPI17}
\]
Constants may absorb \(T,D\). This is a weak \(L^{p_*}\) bound,
consistent with NPI13 for every \(p<p_*\).

## 5. The small-power constants and positive entropy

NPI13 keeps the \(p\downarrow1\) constants instead of hiding them in
an arbitrary \(C_p\). For fixed \(h\) and positive \(M_h^*\),
its right side approaches \(M_h^*\); its first-order excess is
controlled by a constant plus \(2dM_h^*\log(1/\rho)\).
This fact does not make that logarithmic scale cost disappear.

A direct entropy consequence avoids any issue with an infinite
negative entropy on an unbounded spatial domain. Let
\[
                E_+=\{(t,x)\in\Omega_h:n_h(t,x)\ge1\},
                  \qquad M_+=\int_{E_+}n_h .
\]
If \(M_+=0\), the positive entropy is zero. Otherwise apply the
restricted NPI13 to \(E_+\), subtract \(M_+\), divide by \(p-1\),
and let \(p\downarrow1\). Fatou on
\((n_h^p-n_h)/(p-1)\ge0\) yields
\[
 \int_{\Omega_h} n_h\log_+n_h
 \le 2dM_+\log(1/\rho)
       +dM_+\log(I_0/M_+)+\frac{CT}{\delta}.
 \tag{NPI18}
\]
Here \(a/(p-1)\to1\) and
\(\vartheta/(p-1)=d\) were used exactly.
The continuous extension of \(M\log(I_0/M)\) at zero is zero,
and its maximum over \(0\le M\le T\) is finite. Hence
\[
     \int_{\Omega_h} n_h\log_+n_h
             \le 2dM_h^*\log(1/\rho)+C_{d,\sigma,\lambda,\Lambda,T}.
 \tag{NPI19}
\]
This is a logarithmic concentration bound for the observed projected
density. The trivial convolution estimate would have coefficient
\(d(1+\sigma)\) instead of \(2d\). There is still an unbounded
logarithm as the blur is removed.

## 6. Exact remaining gate

The proof combines actual conditional velocity uncertainty with a
physical-time-retaining current estimate. It does not insert an
unproved conditional spatial density assumption. It also does not
show that the unblurred projected occupation is absolutely continuous
or uniformly integrable: both NPI14 and NPI19 degenerate as
\(h\downarrow0\).

The result is only projected in \((t,x)\). It must not be substituted
for the fine full-phase \(L^p\) norm in KCR. Even a separate velocity
Gaussian smoothing introduces a further scale cost, and passing
between a fixed spatial observation and the full sheared observation
requires the actual covariance/source calculation.

The next concrete research question is whether the signed native
source balance or the covariance potential pays this exact
\(\rho^{2d}\) determinant scale through its own kinetic weights.
Equivalently, any use that removes the spatial blur must exhibit
a summable multiscale remainder or a stronger conditional
nondegeneracy estimate. A fixed positive lower covariance at exact
position is not contained in NVP or NPI.

