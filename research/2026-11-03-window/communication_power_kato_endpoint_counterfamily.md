# A classical counterfamily to the endpoint under a sublinear power-Kato budget

Date: 3 November 2026. Author: `/root/communication`.
Status: complete explicit proper-class counterfamily; independent audit requested.
Root and alternative independently reconstructed the central angular
cancellation and annular-response estimates before this note was frozen.

This is NOT a counterexample to the authoritative target, which
asks for some positive structural Hölder exponent. It proves a
sharper distinction within the newly established extra class:
for \(0<\theta<1\), a fixed uniform power-Kato budget does not
in general give the endpoint \(\sigma/(1+\sigma)\), even though
KIB gives EVERY strict subendpoint. The construction is in
\(d\ge2\), with one fixed ellipticity tuple, bounded classical
solutions, and uniformly bounded actual forcing.

## PKE1. Exact claim

Fix
\[
 d\ge2,\qquad 0<\sigma<2,\qquad 0<\theta<1,\qquad
 0<\lambda<\Lambda.
\]
Set
\[
 a=1-\theta\in(0,1),\quad p=a\sigma<d,\quad
 a_0=(\lambda+\Lambda)/2,\quad
 \varepsilon_0=(\Lambda-\lambda)/2 .
\]
There exist constants \(B,C<\infty\), independent of a sequence
\(r\downarrow0\), and classical stationary functions \(f_r\),
measurable increment-even rows
\(k_r(x,v,w)\in[\lambda,\Lambda]\), and forcings \(h_r\) such that:

1. On the EXACT original domain and equation,
   \[
    \partial_t f_r+v\cdot\nabla_xf_r=L_{k_r}f_r+h_r.
    \tag{PKE1}
   \]
   The functions are defined for all velocities, and
   \[
      \|f_r\|_{L^\infty(D)}+\|h_r\|_{L^\infty(Q)}\le C.
      \tag{PKE2}
   \]
2. Relative to the SAME constant additive reference \(a_0\),
   \[
    b_r(x,v)=\int|k_r(x,v,w)-a_0|^2\nu(dw)
   \]
   satisfies the uniform-in-start Kato estimate
   \[
    \sup_{(t,z)}
       E_{\mathsf R^{t,z}}\int_0^u
                  b_r(X_s,V_s)\,ds
              \le B u^\theta,\qquad 0<u\le1,
    \tag{PKE3}
   \]
   with \(B\) independent of \(r\). The reference is the exact
   additive kinetic law with constant row \(a_0\nu\).
3. Nevertheless, with \(\alpha_*=\sigma/(1+\sigma)\),
   \[
       [f_r]_{C^{\alpha_*}
        ((1/2,1)\times B_{1/2}\times B_{1/2})}
                         \longrightarrow\infty.
       \tag{PKE4}
   \]

Thus the endpoint conclusion cannot have a constant depending
only on the structural parameters and this fixed power-Kato
budget when \(\theta<1\). Arbitrarily small but fixed positive
contrast is allowed; its value changes the fixed core size and
constants, not the varying parameter \(r\).

## PKE2. A smooth angular background and a spatial oscillation

Choose a smooth radial cutoff \(\chi\), equal to one on \(B_{1/4}\)
and supported in \(B_{1/2}\). Choose
\(\varphi\in C_c^\infty(B_1)\) with \(0\le\varphi\le1\),
\(\varphi(0)=1\), and a strict maximum at zero.
For \(r>0\), put
\[
 \begin{split}
 \rho_r(v)&=(|v|^2+r^2)^{1/2},&
 L_\rho&=\log(e/\rho),&
 L_r&=\log(e/r),\\
 F_r(v)&=(v_1^2-v_2^2)
          (|v|^2+r^2)^{(\sigma-2)/2}
           \log\!\left(\frac e{\sqrt{|v|^2+r^2}}\right)\chi(v),\\
 O_r(x,v)&=r^\sigma L_r\,\varphi(v/r)
                    \cos(x_1/r^{1+\sigma}),&
 f_r(t,x,v)&=F_r(v)+O_r(x,v).
 \end{split}
 \tag{PKE5}
\]
Each function is smooth for every fixed \(r>0\), stationary in time,
and bounded on all of \(\mathbb R^d_x\times\mathbb R^d_v\).
Uniformly in \(r\),
\[
                    \|F_r\|_\infty+\|O_r\|_\infty\le C.
 \tag{PKE6}
\]
The factor \(\rho^\sigma\log(e/\rho)\) is bounded near zero.
On \(|v|\le1/4\), direct differentiation gives for \(j=0,1,2\)
\[
                   |D^jF_r(v)|
             \le C\,\rho_r(v)^{\sigma-j}L_{\rho_r(v)}.
 \tag{PKE7}
\]
Away from zero the derivative bounds are uniform in \(r\).
The radial cutoff and regularization preserve the EXACT angular
mean-zero identity
\[
                \int_{\mathbb S^{d-1}}F_r(s\omega)
                                       d\omega=0
                    \quad\hbox{for every }s>0.
 \tag{PKE8}
\]

Let \(L_1\) be the constant unit stable generator, in the symmetric
second-difference convention. Define the uncorrected equation
residual
\[
 G_r(x,v)=v\cdot\nabla_xf_r-L_{a_0}f_r.
\]
Exact stable scaling gives
\[
 \begin{split}
 G_r(x,v)={}&-a_0L_1F_r(v)\\
 &-L_r\left[
  (v_1/r)\varphi(v/r)\sin(x_1/r^{1+\sigma})
       +a_0(L_1\varphi)(v/r)\cos(x_1/r^{1+\sigma})
                  \right].
 \end{split}
 \tag{PKE9}
\]

## PKE3. The residual has only one logarithm

For \(|v|\) in a fixed small neighborhood of zero, set
\(\rho=\rho_r(v)\). Then
\[
                         |L_1F_r(v)|\le C L_\rho .
 \tag{PKE10}
\]
Here is a direct proof, avoiding any formula for fractional
Laplacians of homogeneous functions.

For \(|w|\le\rho/2\), the regularized radii along \(v\pm w\)
are comparable to \(\rho\). Taylor's formula and (PKE7) give
\(C\rho^{\sigma-2}L_\rho |w|^2\), whose stable integral is
\(CL_\rho\). On \(\rho/2<|w|\le4\rho\), the amplitude bound
\(C\rho^\sigma L_\rho\) and the finite annular rate give the same
bound.

On \(|w|>4\rho\), write
\[
 \delta_w^2F_r(v)
 =2F_r(w)-2F_r(v)
       +[F_r(w+v)+F_r(w-v)-2F_r(w)].
\]
The radial integral of \(2F_r(w)\) is EXACTLY zero by (PKE8).
The term involving \(F_r(v)\) has size at most
\(C\rho^\sigma L_\rho\rho^{-\sigma}=CL_\rho\).
Until a fixed radius, the bracket has size
\[
 C|v|^2|w|^{\sigma-2}\log(e/|w|).
\]
Its stable integral is at most
\[
 C\rho^2\int_{4\rho}^{c_0}
             s^{-3}\log(e/s)\,ds\le CL_\rho.
\]
At larger radii the cutoff and its derivatives give a fixed
finite bound. This proves (PKE10).

The oscillatory part of (PKE9) obeys the same bound:
\[
                       |G_r(x,v)|\le C L_{\rho_r(v)}
             \quad\hbox{for }|v|\le v_0,
 \tag{PKE11}
\]
uniformly in \(x\) and \(r\), for any fixed sufficiently small
\(v_0\). Indeed, on \(|v|\le2r\), \(L_r\) and \(L_\rho\) are
comparable. Outside that region the transport term vanishes,
and compact support of \(\varphi\) gives
\[
 |L_1\varphi(v/r)|\le C(|v|/r)^{-d-\sigma}.
\]
For \(q=\rho/r\ge1\) and \(m=d+\sigma\),
\[
 q^{-m}L_r=q^{-m}(L_\rho+\log q)\le C L_\rho .
\]
This proves the stated uniform logarithmic bound.

For each FIXED \(v_0>0\), there is also
\[
                  \sup_{|v|\ge v_0,x}|G_r(x,v)|
                                      \le C_{v_0},
 \tag{PKE12}
\]
uniformly for small \(r\). For \(F_r\), split small marks at a
fixed fraction of \(v_0\) and use uniform derivatives away from
zero, then use the uniform amplitude on the remaining marks.
For \(O_r\), the preceding tail bound and
\(r^{d+\sigma}L_r\le C\) suffice. This includes all exterior
velocities.

## PKE4. One even mean-zero annulus has a squared-logarithmic response

Fix \(R_0=1/16\). For a small core radius \(v_0>0\), to be chosen
once below, and \(0<r<v_0/4\), define for \(|v|<v_0\)
\[
 \ell_r(v)=\rho_r(v)^a,\qquad
 H_{r,v}(w)=
      \operatorname{sgn}(w_1^2-w_2^2)
        1_{\{\ell_r(v)<|w|<R_0\}}.
 \tag{PKE13}
\]
Take \(v_0\) so small that for every \(\rho\le2v_0\),
\[
                       8\rho\le\rho^a<R_0/2 .
 \tag{PKE14}
\]
This is possible because \(0<a<1\). The sign on the null angular
zero set can be chosen arbitrarily. The function \(H_{r,v}\)
is Borel, even in the mark, bounded by one, and
\[
                            \int H_{r,v}(w)\nu(dw)=0.
 \tag{PKE15}
\]
The last equality follows by swapping the first two coordinates;
the radial annulus and stable measure are unchanged.

Define its response to the background:
\[
            J_r(v)=\frac12\int H_{r,v}(w)
                              \delta_w^2F_r(v)\nu(dw).
 \tag{PKE16}
\]
For sufficiently small fixed \(v_0\), uniformly on \(|v|<v_0\),
\[
                      J_r(v)\ge c_a L_{\rho_r(v)}^2>0.
 \tag{PKE17}
\]
To verify this, the \(-2F_r(v)\) term vanishes by (PKE15). At
the annular marks all points \(w\), \(w\pm v\) lie in the region
where \(\chi=1\), and \(|w|\ge8\rho\). The leading response is
\[
 \int H_{r,v}(w)F_r(w)\nu(dw)
 \ge c\int_{\rho^a}^{R_0}\log(e/s)\frac{ds}{s}
 \ge c_a L_\rho^2-C_{R_0}.
 \tag{PKE18}
\]
The positive angular constant is
\(\int_{\mathbb S^{d-1}}|\omega_1^2-\omega_2^2|d\omega>0\).
The regularization changes the radial integrand only by fixed
comparability constants because \(|w|\ge8r\).

The symmetric Taylor remainder around \(w\) has integrated size
at most
\[
 C|v|^2\int_{\rho^a}^{R_0}s^{-3}\log(e/s)\,ds
           \le C\rho^{2(1-a)}L_\rho .
 \tag{PKE19}
\]
It is lower order than \(L_\rho^2\) uniformly as \(v_0\) is made
small. Equations (PKE18)--(PKE19) prove (PKE17).

Crucially, the SAME annulus has ZERO response to the oscillatory
component. By (PKE14), every receiver \(v\pm w\) has magnitude
greater than \(r\), so \(O_r(x,v\pm w)=0\). Hence
\[
 \frac12\int H_{r,v}(w)\delta_w^2O_r(x,v)\nu(dw)
         =-O_r(x,v)\int H_{r,v}(w)\nu(dw)=0 .
 \tag{PKE20}
\]
This holds throughout the core, including points outside the
support of the bump. No asymptotic cancellation is being used.

## PKE5. Exact admissible row and uniformly bounded forcing

For \(|v|<v_0\), put
\[
                   c_r(x,v)=G_r(x,v)/J_r(v),
\]
and define
\[
 k_r(x,v,w)=
 \begin{cases}
       a_0+c_r(x,v)H_{r,v}(w),& |v|<v_0,\\
       a_0,& |v|\ge v_0.
 \end{cases}
 \tag{PKE21}
\]
By (PKE11) and (PKE17),
\[
                         |c_r(x,v)|\le C_a/L_{\rho_r(v)}.
 \tag{PKE22}
\]
Choose the fixed core radius \(v_0\) smaller once more, if needed,
so that this is at most \(\varepsilon_0\) whenever
\(\rho_r(v)\le2v_0\). Then EVERY row in the family lies in the
SAME interval \([\lambda,\Lambda]\). It is increment-even,
Borel in all variables, independent of time, and has the full
stable lower and upper tails. It need not be symmetric between
two receiver rows, which the exact target does not require.

Evenness and (PKE20) give the exact generator identity in the core:
\[
       L_{k_r}f_r=L_{a_0}f_r+c_rJ_r
                         =L_{a_0}f_r+G_r
                         =v\cdot\nabla_xf_r .
 \tag{PKE23}
\]
Define the actual forcing by
\[
 h_r(t,x,v)=
 \begin{cases}
           0,& |v|<v_0,\\
           G_r(x,v),& |v|\ge v_0.
 \end{cases}
 \tag{PKE24}
\]
At the boundary use the exterior branch; equality remains exact.
By (PKE12), \(h_r\) is uniformly bounded, including on the exact
required \(Q\). Every \(f_r\) is smooth and defined on all
velocities, so all PV integrals are classical. The coefficient
may jump at the core boundary; measurability is exactly the
admitted coefficient hypothesis, and the forcing is only
required to be bounded.

For each fixed \(r>0\), the perturbation is supported in the
finite mark annulus \(|w|>r^a\). Thus it also has an ordinary
finite-proposal realization if a stochastic law is desired.
The counterfamily itself is the explicit classical PDE family
(PKE23)--(PKE24); it uses no unproved existence assertion.

## PKE6. One fixed positive power-Kato budget for the whole family

Inside the core,
\[
 \begin{split}
 b_r(x,v)
 &=c_r(x,v)^2\int H_{r,v}(w)^2\nu(dw)\\
 &\le C_a L_{\rho_r(v)}^{-2}\rho_r(v)^{-a\sigma}
 \le C_a |v|^{-p}\,1_{\{|v|<v_0\}},
                 \qquad p=a\sigma<d ,
 \end{split}
 \tag{PKE25}
\]
where the last bound is interpreted as \(+\infty\) at \(v=0\);
the actual \(b_r(0)\) is finite for every \(r>0\). Outside the
core \(b_r=0\). All constants are independent of \(r,x\).

The additive reference velocity is isotropic stable with scale
\(s^{1/\sigma}\) and density bounded by \(Cs^{-d/\sigma}\),
uniformly over its starting velocity. For every \(p<d\),
splitting the receiving velocity integral at \(s^{1/\sigma}\)
gives
\[
             \sup_v E|v+L_s|^{-p}\le C_p s^{-p/\sigma}.
 \tag{PKE26}
\]
The inner part uses the density bound and integrability of
\(|z|^{-p}\); the outer part uses its pointwise upper bound.
Consequently, since \(p/\sigma=a<1\),
\[
 \sup_{(t,z)}E_{\mathsf R^{t,z}}\int_0^u b_r(X_s,V_s)ds
          \le C_a\int_0^u s^{-a}ds
          =B u^{1-a}=B u^\theta .
 \tag{PKE27}
\]
This is precisely the uniform-in-start reference condition,
with ONE \(B\) and ONE reference for every \(r\). The dependence
of \(c_r\) on the actual position causes no problem because
(PKE25) is uniform in position.

Restricting the equation to the authoritative cylinder and
extending the coefficient by \(a_0\) outside it only decreases
this action bound. Thus the same Kato statement applies with
KQH's exact exterior extension convention.

There is no contradiction with the linear-Kato endpoint theorem.
For a nonconstant bump with \(\varphi(0)=1\), choose it to have
a strict maximum there. Then \(L_1\varphi(0)<0\);
at \(x=0,v=0\), the background stable generator is zero by
angular mean zero, and the oscillatory residual has magnitude
comparable to \(L_r\). The denominator \(J_r(0)\) is comparable
to \(L_r^2\), so the actual quadratic action there grows like
\(r^{-a\sigma}/L_r^2\). Each fixed-\(r\) row has finite action,
but the family has no uniform linear short-time budget.

## PKE7. Exact endpoint failure and retained target scope

At \(t=3/4,v=0\), the angular background is exactly zero.
For small \(r\), both \(x=0\) and
\(x=\pi r^{1+\sigma}e_1\) lie in \(B_{1/2}\), and
\[
 |f_r(3/4,0,0)
       -f_r(3/4,\pi r^{1+\sigma}e_1,0)|
                                  =2r^\sigma L_r .
\]
Their Euclidean distance is \(\pi r^{1+\sigma}\). At
\(\alpha_*=\sigma/(1+\sigma)\), the Hölder quotient is therefore
\[
                         2\pi^{-\alpha_*}L_r
                                      \longrightarrow\infty.
 \tag{PKE28}
\]
The bounded-data norms (PKE2), fixed structural tuple and fixed
Kato budget (PKE27) do not change with \(r\). This proves the
claimed failure of a UNIFORM endpoint estimate under sublinear
power Kato.

For every strict \(\alpha<\alpha_*\), the same displayed
oscillation contributes
\(C r^{\sigma-\alpha(1+\sigma)}L_r\), which tends to zero.
The family is therefore compatible with KIB's every-strict-
subendpoint theorem. It is also compatible with the authoritative
target, whose required exponent may be much smaller.
No arbitrary-positive-exponent counterexample is claimed.

The need for \(d\ge2\) is explicit: the construction uses an
EVEN angular mean-zero quadrupole and its even sign. An odd
one-dimensional background would lose the required far-annular
leading response. This note makes no one-dimensional endpoint
counterexample assertion.

## Source and derivation ledger

- Authoritative target: `../../launch_message.txt`,
  `524f80602f92cc3a7529e4dff5a6d3a849de0c50`.
- KQH reference-Kato convention:
  `communication_reference_kato_quadratic_holder.md`,
  `e73a5d4ce6ca4801ca17d75a5edf3389830396ff`.
- Strict-subendpoint KIB theorem:
  `communication_kato_contrast_interpolation_bootstrap.md`,
  `5c5841ffb8d09a35df417b691290083c14a2ed7b`.
- Linear-Kato/uniform-quadratic endpoint EHT:
  `communication_weak_tail_endpoint_holder.md`,
  `4308912ef90a1fefba7e82ff06bc8e6c334bd52b`.
- The spatial scaling test was suggested by root's
  `root_additive_spatial_exponent_sharpness.md`,
  `f3167edc3368add0b492277575cdf33febbdbea9`.
  The new content is the smooth quadrupole background,
  exact annular correction, uniform positive-power action
  bound, and logarithmic endpoint divergence above.

All estimates in this note are direct calculations. No
external regularity or existence theorem is needed to verify
the classical counterfamily.

