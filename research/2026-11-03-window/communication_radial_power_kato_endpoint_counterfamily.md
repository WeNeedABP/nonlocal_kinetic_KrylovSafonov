# A radial endpoint counterfamily in every dimension under sublinear power Kato

Date: 3 November 2026. Author: `/root/communication`.
Status: complete all-dimensional extension; independent audit requested.

The frozen PKE counterfamily uses an angular quadrupole in \(d\ge2\).
Here a radial oscillation in logarithmic scale replaces that
quadrupole. Its signed stable integral has only one logarithm,
whereas an even mark sign selecting its positive and negative
oscillations has a squared-logarithmic response. The exact
coefficient correction uses the FULL profile response, including
the small spatial bump. This removes the dimension restriction.

The conclusion is again a failure of the ENDPOINT estimate under
a fixed extra power-Kato budget. It does not refute the original
target's request for some positive exponent.

## RKE1. Statement for every dimension and every sublinear power

Fix
\[
 d\ge1,\quad 0<\sigma<2,\quad 0<\theta<1,\quad
                    0<\lambda<\Lambda.
\]
Set \(a_0=(\lambda+\Lambda)/2\) and
\(\varepsilon_0=(\Lambda-\lambda)/2\).
Choose ONCE a number
\[
 0<a<\min(1-\theta,d/\sigma),\qquad
                 p=a\sigma<d,\quad \theta_0=1-a>\theta.
 \tag{RKE1}
\]
For example half the displayed minimum is admissible.

There is a sequence of smooth stationary \(f_r\), measurable
increment-even rows \(k_r\in[\lambda,\Lambda]\), and uniformly
bounded actual forcings \(h_r\), all on the exact original domain,
such that
\[
 \|f_r\|_\infty+\|h_r\|_\infty\le C,\qquad
 \sup_{(t,z)}E_{\mathsf R^{t,z}}\int_0^u b_r(X_s,V_s)ds
                                      \le B u^{\theta_0}
                                      \le B u^\theta
                       \quad(0<u\le1),
 \tag{RKE2}
\]
where \(b_r=\int|k_r-a_0|^2d\nu\), the additive reference \(a_0\)
is fixed, and \(B,C\) are independent of \(r\). Nevertheless,
\[
 [f_r]_{C^{\sigma/(1+\sigma)}
       ((1/2,1)\times B_{1/2}\times B_{1/2})}
                                      \longrightarrow\infty .
 \tag{RKE3}
\]
Thus the strict-subendpoint restriction in KIB cannot in general
be removed for ANY \(d\ge1\) and ANY prescribed \(0<\theta<1\).

The use of a stronger exponent \(\theta_0>\theta\) in (RKE2) is
intentional. It supplies a counterfamily within the stated
\(\theta\)-class even in dimensions where \((1-\theta)\sigma\)
would not be an integrable velocity singularity.

## RKE2. Smooth radial background and exact residual

Choose radial \(\chi\in C_c^\infty(B_{1/2})\), equal to one on
\(B_{1/4}\), and a fixed \(\varphi\in C_c^\infty(B_1)\) with
\(0\le\varphi\le1\), \(\varphi(0)=1\), and a strict maximum at
zero. Put
\[
 \begin{split}
 \rho&=\rho_r(v)=(|v|^2+r^2)^{1/2},\qquad L_\rho=\log(e/\rho),\\
 F_r(v)&=\rho_r(v)^\sigma L_{\rho_r(v)}
                       \sin(\log(1/\rho_r(v)))\,\chi(v),\\
 O_r(x,v)&=r^\sigma L_r\,\varphi(v/r)
                         \cos(x_1/r^{1+\sigma}),\\
 f_r(t,x,v)&=F_r(v)+O_r(x,v),\qquad L_r=\log(e/r).
 \end{split}
 \tag{RKE4}
\]
These functions are smooth for each fixed \(r>0\), including at
\(v=0\), and bounded uniformly in \(r\) on all positions and
velocities. On the core,
\[
          |D^jF_r(v)|\le C\rho_r(v)^{\sigma-j}L_{\rho_r(v)},
                                      \qquad j=0,1,2.
 \tag{RKE5}
\]
Away from zero their derivatives are uniformly bounded.

Let \(G_r=v\cdot\nabla_xf_r-L_{a_0}f_r\). The oscillatory part has
the exact stable scaling already used in PKE:
\[
 \begin{split}
 G_r(x,v)={}&-a_0L_1F_r(v)\\
 &-L_r\left[
 (v_1/r)\varphi(v/r)\sin(x_1/r^{1+\sigma})
       +a_0(L_1\varphi)(v/r)\cos(x_1/r^{1+\sigma})
                  \right].
 \end{split}
 \tag{RKE6}
\]
We claim, for fixed small \(v_0\),
\[
 |G_r(x,v)|\le C L_{\rho_r(v)}\quad(|v|<v_0),
 \qquad
 \sup_{|v|\ge v_0,x}|G_r(x,v)|\le C_{v_0}.
 \tag{RKE7}
\]
The bump part and the exterior bound are exactly PKE3's elementary
compact-support/scaling estimates. The radial background estimate
is proved next.

## RKE3. Signed radial cancellation leaves only one logarithm

Write the unregularized radial function
\[
 F_0(w)=|w|^\sigma\log(e/|w|)
                          \sin(\log(1/|w|))\chi(w).
\]
It is used only on annuli bounded away from zero.

For \(\rho=\rho_r(v)\), the marks \(|w|\le\rho/2\) are paid by
(RKE5) and Taylor's formula; the marks
\(\rho/2<|w|\le4\rho\) are paid by the amplitude bound and the
annular rate. Each part contributes at most \(CL_\rho\).

On \(|w|>4\rho\),
\[
 \delta_w^2F_r(v)
 =2F_r(w)-2F_r(v)
       +[F_r(w+v)+F_r(w-v)-2F_r(w)] .
\]
The departure term costs \(CL_\rho\). The translation bracket
costs
\[
 C|v|^2\int_{4\rho}^{c_0}s^{-3}\log(e/s)\,ds
                                      \le CL_\rho .
\]
Regularization of the leading term also costs only \(CL_\rho\):
for \(s=|w|>4\rho\),
\[
 |F_r(w)-F_0(w)|\le Cr^2s^{\sigma-2}\log(e/s),
\]
by differentiation in the squared regularization parameter, so
its stable integral is bounded by
\(Cr^2\rho^{-2}L_\rho\le CL_\rho\).

The remaining SIGNED radial integral is
\[
 \int_{4\rho}^{c_0}
       \log(e/s)\sin(\log(1/s))\,\frac{ds}{s},
\]
up to the fixed sphere area. With \(y=\log(1/s)\), its
antiderivative is, up to sign,
\[
                         -(1+y)\cos y+\sin y .
\]
Its magnitude between the two endpoints is \(O(L_\rho)\).
The fixed cutoff transition contributes a fixed bounded amount.
Therefore
\[
                           |L_1F_r(v)|\le CL_\rho ,
 \tag{RKE8}
\]
proving (RKE7). The leading radial term is not absolutely
integrated to obtain this bound: its exact signed cancellation
is explicit. For every fixed \(r\), the actual classical
generator itself is absolutely defined by the usual symmetric
second-difference formula.

## RKE4. An even radial sign has a positive squared-log response

Fix \(R_0=1/16\). Choose a core radius \(v_0>0\), once and for all,
so small that for every \(\rho\le2v_0\),
\[
                         8\rho\le\rho^a<R_0/2.
 \tag{RKE9}
\]
For \(|v|<v_0\), \(0<r<v_0/4\), define
\[
 H_{r,v}(w)=\operatorname{sgn}(\sin(\log(1/|w|)))
                       1_{\{\rho_r(v)^a<|w|<R_0\}} .
 \tag{RKE10}
\]
It is Borel, even in \(w\), and bounded by one. Unlike angular
PKE, its stable mean need not vanish. We retain that term.

Define the FULL response
\[
 J_r(x,v)=\frac12\int H_{r,v}(w)
                              \delta_w^2 f_r(x,v)\nu(dw).
 \tag{RKE11}
\]
Uniformly in the core and in position,
\[
                            J_r(x,v)\ge c_a L_\rho^2>0
 \tag{RKE12}
\]
after choosing \(v_0\) small enough. The calculation is as follows.

All bump receivers vanish: (RKE9) gives
\(|v\pm w|>r\) on the annulus. The leading background term is
\[
 \begin{split}
 \int H_{r,v}(w)F_0(w)\nu(dw)
 &=|\mathbb S^{d-1}|
   \int_{\rho^a}^{R_0}
       \log(e/s)|\sin(\log(1/s))|\frac{ds}{s}\\
 &\ge c_a L_\rho^2-C_aL_\rho-C_a .
 \end{split}
 \tag{RKE13}
\]
To see the last inequality, set \(y=\log(1/s)\). The integral of
\((1+y)|\sin y|\) from a fixed lower endpoint to \(Y\) is bounded
below by \(cY^2-CY-C\), since each complete period has fixed
positive mean and the weight grows linearly. Here
\(Y=a\log(1/\rho)\).

Translation of the background around \(w\), and replacement of
\(F_r(w)\) by \(F_0(w)\), cost together at most
\[
                    C\rho^{2(1-a)}L_\rho .
 \tag{RKE14}
\]
This is the same second-derivative integral as in PKE, now with
\(r^2+|v|^2=\rho^2\).

The COMPLETE departure term is retained:
\[
                  -f_r(x,v)\int H_{r,v}(w)\nu(dw).
\]
On the core, \(|f_r(x,v)|\le C\rho^\sigma L_\rho\).
For the bump this follows because it vanishes unless
\(|v|<r\), where \(\rho\) and \(r\) are comparable.
Since \(\int|H_{r,v}|d\nu\le C\rho^{-a\sigma}\), the magnitude
of this term is at most
\[
                          C\rho^{\sigma(1-a)}L_\rho .
 \tag{RKE15}
\]
It is lower order than (RKE13). Thus (RKE12) follows.
The corresponding upper bound \(J_r(x,v)\le C_aL_\rho^2\)
follows from the same displayed estimates.

In particular the oscillatory bump is NOT declared annihilated.
Its true annular departure response is part of (RKE15) and
part of the denominator (RKE11).

## RKE5. Exact row correction, bounded forcing, and Kato action

On \(|v|<v_0\), define
\[
 c_r(x,v)=G_r(x,v)/J_r(x,v),\qquad
 k_r(x,v,w)=a_0+c_r(x,v)H_{r,v}(w),
\]
and put \(k_r=a_0\) outside that core. From (RKE7) and (RKE12),
\[
                         |c_r(x,v)|\le C_a/L_{\rho_r(v)}.
 \tag{RKE16}
\]
Choose the fixed \(v_0\) smaller so that this is at most
\(\varepsilon_0\). The SAME ellipticity tuple
\([\lambda,\Lambda]\) then holds for every \(r\), at every
base and every nonzero mark. Evenness is preserved.

Because the denominator is the FULL response,
\[
 L_{k_r}f_r=L_{a_0}f_r+c_rJ_r
                         =L_{a_0}f_r+G_r
                         =v\cdot\nabla_xf_r
                       \quad(|v|<v_0)
 \tag{RKE17}
\]
EXACTLY. Define \(h_r=0\) inside the core and \(h_r=G_r\) outside
it, using the exterior branch at its boundary. Equation (RKE7)
makes \(h_r\) uniformly bounded. The equation holds classically
for the smooth \(f_r\) with the admitted measurable coefficient
and bounded forcing, on the entire required cylinder and with
all exterior velocities retained.

For the quadratic discrepancy,
\[
 b_r(x,v)
   \le C_a L_{\rho_r(v)}^{-2}\rho_r(v)^{-a\sigma}
                       1_{\{|v|<v_0\}}
   \le C_a |v|^{-p}1_{\{|v|<v_0\}},\qquad p=a\sigma<d.
 \tag{RKE18}
\]
As in PKE6, the additive stable density upper bound gives
\[
 \sup_vE|v+L_s|^{-p}\le C s^{-p/\sigma}.
\]
Therefore
\[
 \sup_{(t,z)}E_{\mathsf R^{t,z}}\int_0^u b_r(X_s,V_s)ds
       \le C\int_0^u s^{-a}ds
       =B u^{1-a}=B u^{\theta_0}\le B u^\theta.
 \tag{RKE19}
\]
All constants are fixed independently of \(r\). The position
dependence in the full denominator is harmless because (RKE18)
is uniform in position. Extending by the additive row outside
the original equation domain only reduces the action.

For each fixed \(r>0\) the perturbation has a finite mark rate,
since \(|w|>\rho_r(v)^a\ge r^a\). No stochastic existence
assumption is needed for the explicit classical family.

## RKE6. Exact endpoint divergence and consistency with the positive results

At \(t=3/4,v=0\), the background is independent of \(x\), so it
cancels in the difference between \(x=0\) and
\(x=\pi r^{1+\sigma}e_1\). That difference is
\(2r^\sigma L_r\). Thus the endpoint quotient is exactly
\[
                2\pi^{-\sigma/(1+\sigma)}L_r
                                  \longrightarrow\infty .
 \tag{RKE20}
\]
Both points lie in the required interior cylinder for small
\(r\). This proves (RKE3) with the uniformly bounded data and
fixed Kato budget already established.

The family has no uniform LINEAR action budget. At \(v=0\),
the oscillatory residual contains the nonzero term
\(-a_0L_r(L_1\varphi)(0)\cos(x_1/r^{1+\sigma})\).
Choosing one of the two signs of that cosine ensures the full
residual has magnitude at least \(cL_r\), regardless of the
background residual. Since \(J_r\asymp L_r^2\), the quadratic
action at one of those bases is at least
\(c r^{-a\sigma}/L_r^2\). For each fixed \(r\) it is continuous
there and bounded globally; stochastic continuity of the
additive reference identifies the small-time average with its
base value. A uniform linear Kato constant would therefore
diverge along the family. This is consistent with EHT's
linear-Kato endpoint theorem.

Every strict subendpoint in KIB remains compatible with (RKE20),
because its displayed oscillation has quotient
\(r^{\sigma-\alpha(1+\sigma)}L_r\to0\).
The unrestricted target still asks for SOME positive exponent,
so neither PKE nor RKE is a counterexample to that target.

## Dependencies and exact improvement

- Frozen angular construction:
  `communication_power_kato_endpoint_counterfamily.md`,
  `fc477139c1088c15d8108c4c39cfd9f0a9dccafc`.
  RKE replaces its angular cancellation by the explicit radial
  antiderivative and retains the previously zero annular
  departure term.
- KIB:
  `communication_kato_contrast_interpolation_bootstrap.md`,
  `5c5841ffb8d09a35df417b691290083c14a2ed7b`.
- EHT:
  `communication_weak_tail_endpoint_holder.md`,
  `4308912ef90a1fefba7e82ff06bc8e6c334bd52b`.
- Authoritative target:
  `../../launch_message.txt`,
  `524f80602f92cc3a7529e4dff5a6d3a849de0c50`.

The construction uses only explicit smooth profiles, actual
measurable even coefficient rows, direct generator integrals,
and the elementary additive stable density bound. No surrogate
future or unproved conditional density is substituted.

