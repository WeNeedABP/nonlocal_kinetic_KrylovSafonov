# A kinetic-radius counterfamily makes the leading modulus coefficient sharp in every dimension

Date: 3 November 2026.
Construction proposed by `/root`; full derivation and scope check by
`/root/communication`.
Status: complete new classical construction; independent audit requested.

The previous radial counterfamily concentrated its action only in
velocity and therefore had the integrability restriction
\(a\sigma<d\). A smooth KINETIC radius concentrates the correction
in both position and velocity. The additive joint density then
pays every \(a<1\). This removes the dimension restriction in
SLM's sharp leading-coefficient conclusion.

## KRL1. Exact all-dimensional statement

Fix
\[
 d\ge1,\quad 0<\sigma<2,\quad0<\theta<1,\quad
                      0<\lambda<\Lambda.
\]
Put
\[
 q=1+\sigma,\qquad a=1-\theta,\qquad
 c_\theta=\frac1{2|\log a|},\qquad
 a_0=(\lambda+\Lambda)/2.
\]
For EVERY \(0<c<c_\theta\), there is a classical stationary
family \(f_r\), measurable increment-even rows
\(k_r\in[\lambda,\Lambda]\), and uniformly bounded actual
forcings \(h_r\), with one fixed reference action budget
\[
 \sup_{(t,z)}E_{\mathsf R^{t,z}}\int_0^u
      \int|k_r(X_s,V_s,w)-a_0|^2\nu(dw)\,ds
                         \le B u^\theta,\quad0<u\le1,
 \tag{KRL1}
\]
such that its endpoint spatial quotient grows as
\[
             \exp\!\big(c[\log\log(e/r)]^2\big),
 \qquad \alpha_*=\sigma/(1+\sigma).
 \tag{KRL2}
\]
The row, forcing and profile obey the exact original target
hypotheses; this counterfamily excludes only the strengthened
endpoint/near-endpoint assertions specified here.

After one fixed kinetic dilation and amplitude normalization,
the budget and bounded-data norm can both be at most one.
Combining this lower construction with SLM gives, in EVERY
dimension, sufficiency for every leading coefficient
\(c'>c_\theta\) in the squared-logarithmic endpoint modulus
and failure for every \(c'<c_\theta\). The exact critical
lower-order modulus remains undecided.

## KRL2. A smooth kinetic radius and its differential bounds

Define
\[
 \rho_r(x,v)=\left(|x|^2+(|v|^2+r^2)^q\right)^{1/(2q)},
 \qquad
 \rho_0(x,v)=\left(|x|^2+|v|^{2q}\right)^{1/(2q)}.
 \tag{KRL3}
\]
For each \(r>0\), \(\rho_r\) is smooth, including at \(v=0\).
It satisfies
\[
 |v|,r\le\rho_r,\qquad |x|\le\rho_r^q,\qquad
 |D_v\rho_r|\le C,\qquad |D_v^2\rho_r|\le C/\rho_r,
 \qquad |\nabla_x\rho_r|\le C\rho_r^{1-q}.
 \tag{KRL4}
\]
For example, writing \(s=|v|^2+r^2\), a first velocity derivative
is a constant multiple of
\(\rho_r^{1-2q}s^{q-1}v\). Each differentiated term is bounded
by \(C/\rho_r\), since \(s\le\rho_r^2\) and \(|v|^2\le s\).
The spatial bound follows directly from
\(\partial_x\rho_r=q^{-1}x\rho_r^{1-2q}\).

Let \(A(L)=\exp(c(\log L)^2)\) for \(L\ge2\), with a fixed
positive smooth extension below two, and set \(L_\rho=\log(e/\rho)\).
Choose fixed product cutoffs \(\chi_x,\chi_v\), equal to one
on \(B_{1/4}\) and supported in \(B_{1/2}\). Put
\[
 F_r(x,v)=\rho_r(x,v)^\sigma A(L_{\rho_r(x,v)})
          \sin(\log(1/\rho_r(x,v)))\chi_x(x)\chi_v(v).
 \tag{KRL5}
\]
The family is uniformly bounded. On a small kinetic core,
\[
 |D_v^jF_r|\le C\rho_r^{\sigma-j}A(L_{\rho_r}),
                                          \quad j=0,1,2.
 \tag{KRL6}
\]
Choose that core small enough that \(A'/A\le\sigma/2\).
Then \(\rho^\sigma A(\log(e/\rho))\) increases with \(\rho\)
there, paying the receiving-amplitude estimates as in SKE.

The physical transport term is also paid:
\[
 |v\cdot\nabla_xF_r|
  \le C\,|v|\,\rho_r^{\sigma-1}A(L_{\rho_r})
                                \rho_r^{1-q}
  \le C A(L_{\rho_r}),
 \tag{KRL7}
\]
because \(q=1+\sigma\). This is the reason to use this kinetic
radius. The cutoff derivative terms vanish on the core and are
uniformly bounded away from it.

## KRL3. Localized spatial oscillation and the complete residual

Take a fixed bump \(\varphi\in C_c^\infty(B_1)\), with
\(\varphi(0)=1\), and a fixed smooth compactly supported
\(\psi\) in position, with
\[
                         \psi(0)=1,\qquad\psi(e_1)=-1 .
\]
Its support may lie in \(B_2\). Let \(C_b>0\) be a fixed
constant chosen in KRL8, and define
\[
 O_r(x,v)=C_b r^\sigma A(L_r)\varphi(v/r)\psi(x/r^q),
 \qquad f_r=F_r+O_r,\qquad L_r=\log(e/r).
 \tag{KRL8}
\]
Every \(f_r\) is smooth, stationary, bounded globally in
position and velocity, and has complete exterior values.

For the constant additive reference write
\[
                        G_r=v\cdot\nabla_xf_r-L_{a_0}f_r.
\]
Then on a fixed sufficiently small kinetic core,
\[
                         |G_r(x,v)|\le C A(L_{\rho_r(x,v)}).
 \tag{KRL9}
\]
For the bump, transport and small-velocity generator terms
are \(O(A(L_r))\) on its kinetic support, where \(\rho_r\)
is comparable to \(r\). The exact stable generator is
\(C_b A(L_r)(L_1\varphi)(v/r)\psi(x/r^q)\).
If this is nonzero and \(|v|>2r\), then \(|x|\le2r^q\),
so \(\rho_r\asymp|v|\), and the compact bump tail
\((r/|v|)^{d+\sigma}\) pays the ratio
\(A(L_r)/A(L_{\rho_r})\), using \(A'/A\le\sigma/2\).
Thus the bump obeys (KRL9). The background stable-generator
calculation is detailed next.

## KRL4. The signed background generator still costs only A

At a fixed \((x,v)\) in the core, put \(\rho=\rho_r(x,v)\).
Small marks \(|w|\le c\rho\) are paid by the local Hessian
(KRL6); middle marks up to \(C\rho\) are paid by the increasing
amplitude. Both integrals are bounded by \(CA(L_\rho)\).

For \(|w|>C\rho\), compare \(F_r(x,w)\) with
\[
 F_{\rm rad}(w)=|w|^\sigma A(\log(e/|w|))
                 \sin(\log(1/|w|))\chi_v(w).
\]
The position cutoff is one on the core. The difference of the
radii is bounded by
\[
 |\rho_r(x,w)-|w||
                 \le C\big(r^2|w|^{-1}
                           +|x|^2|w|^{1-2q}\big).
\]
Consequently
\[
 |F_r(x,w)-F_{\rm rad}(w)|
 \le C\big(r^2|w|^{\sigma-2}
                 +|x|^2|w|^{\sigma-2q}\big)A(L_{|w|})
\]
on the nontransition region. Its stable integral from \(C\rho\)
is at most
\[
 C\big(r^2\rho^{-2}+|x|^2\rho^{-2q}\big)A(L_\rho)
                                  \le C A(L_\rho).
 \tag{KRL10}
\]
Fixed cutoff transitions cost a fixed constant.

The symmetric translation around \(w\),
\(F_r(x,w+v)+F_r(x,w-v)-2F_r(x,w)\),
costs \(C|v|^2\rho^{-2}A(L_\rho)\).
The departure term costs
\(\rho^\sigma A(L_\rho)\rho^{-\sigma}\).
The remaining SIGNED radial leading integral is
\(\int A(1+y)\sin y\,dy\), bounded by \(CA(L_\rho)\)
by SKE's integration-by-parts argument. This proves the
background part of (KRL9), retaining all exact signs.

Outside a fixed kinetic core the complete residual \(G_r\)
is uniformly bounded, independently of \(r\). Indeed
\(\rho_r\) is then bounded below, so a fixed small-mark
derivative split and the global amplitude pay \(L_{a_0}F_r\).
The background transport is uniformly bounded by its fixed
cutoffs. For the bump, if its position support is active
outside that core then \(|v|\) is bounded below, and its
stable receiving tail is uniformly bounded. Its transport
support lies inside the core for all sufficiently small \(r\).

## KRL5. Full even annular response and exact row

Fix \(R_0=1/16\). On a FIXED core
\(\Omega=\{\rho_0(x,v)<\varepsilon\}\), with \(\varepsilon\)
small and \(0<r<\varepsilon/4\), all actual \(\rho_r\) are
bounded above by a fixed multiple of \(\varepsilon\).
Choose \(\varepsilon\) so small that
\[
                          8\rho_r\le\rho_r^a<R_0/2 .
\]
Set
\[
 H_{r,x,v}(w)=
 \operatorname{sgn}(\sin(\log(1/|w|)))
                         1_{\{\rho_r(x,v)^a<|w|<R_0\}},
\qquad
 J_r(x,v)=\frac12\int H_{r,x,v}(w)
                               \delta_w^2f_r(x,v)\nu(dw).
 \tag{KRL11}
\]
This sign is Borel and even in the mark. Its mean is NOT
assumed zero, and the denominator is the FULL response.

The leading positive radial response is exactly as in SKE:
\[
                 J_{\rm lead}\ge
 c_a\frac{L_\rho}{\log L_\rho}A(aL_\rho+1-a).
 \tag{KRL12}
\]
The errors are bounded by
\[
 C\left[
    \rho^{2(1-a)}+\rho^{2q(1-a)}
                      +\rho^{\sigma(1-a)}
        \right] A(L_\rho).
 \tag{KRL13}
\]
The first two terms include the velocity translation and the
\(r^2\), \(|x|^2\) regularization errors from KRL10, now
integrated from \(\rho^a\).
Every bump receiver vanishes because \(|v\pm w|>r\).
Its TRUE departure contribution remains and is paid together
with the background by the last term: whenever the bump at
\((x,v)\) is nonzero, \(\rho_r\asymp r\), hence
\(|f_r(x,v)|\le C\rho^\sigma A(L_\rho)\).
Multiplication by the annular rate \(\rho^{-a\sigma}\)
gives that error. No source or mark has been deleted.

Since
\[
 \frac{A(L)}{A(aL+1-a)}
                \le C_a L^{2c|\log a|},\qquad
                         2c|\log a|<1,
\]
(KRL13) is negligible relative to (KRL12). Thus \(J_r>0\) and
\[
       |G_r|/J_r\le C_a(\log L_\rho)
                                L_\rho^{2c|\log a|-1}
                                      \longrightarrow0 .
 \tag{KRL14}
\]
Make the fixed \(\varepsilon\) smaller so this ratio is at most
\((\Lambda-\lambda)/2\).

On \(\Omega\) define
\[
 k_r(x,v,w)=a_0+[G_r(x,v)/J_r(x,v)]H_{r,x,v}(w),
\]
and put \(k_r=a_0\) outside \(\Omega\). This is one exact
measurable increment-even stable-comparable row. Inside
\(\Omega\),
\[
                         L_{k_r}f_r=L_{a_0}f_r+G_r
                                          =v\cdot\nabla_xf_r .
\]
Set \(h_r=0\) there and \(h_r=G_r\) outside, with the exterior
branch on the boundary. The forcing is uniformly bounded by
KRL4, and the equation holds exactly for the original smooth
profile. For each \(r>0\) the perturbation has finite mark rate
because \(\rho_r\ge r\).

## KRL6. Joint kinetic density pays the action in every dimension

The quadratic action obeys
\[
 b_r(x,v)\le C\rho_r(x,v)^{-a\sigma}1_\Omega
                     \le C\rho_0(x,v)^{-a\sigma}.
 \tag{KRL15}
\]
The kinetic radius is homogeneous:
\[
                   \rho_0(s^q x,sv)=s\rho_0(x,v).
\]
Its ball volume is a fixed constant times \(R^Q\), where
\[
                            Q=d(q+1)=d(2+\sigma).
\]
For every \(p<Q\),
\[
           \int_{\rho_0<R}\rho_0^{-p}\,dx\,dv
                            =C_{p,d,\sigma}R^{Q-p}.
 \tag{KRL16}
\]

The constant additive kinetic reference has joint phase density
bounded by \(Cs^{-Q/\sigma}\), uniformly over every starting
phase. To verify the bound directly, the normalized joint
characteristic exponent is
\[
 c\int_0^1|\eta+u\xi|^\sigma du
                         \ge c'(|\eta|^\sigma+|\xi|^\sigma).
\]
Its characteristic function is integrable, giving a bounded
normalized density. The exact kinetic dilation yields the
stated power. An initial phase and its ballistic shift only
translate that density.

Split the expectation of \(\rho_0(X_s,V_s)^{-p}\) at
\(\rho_0=s^{1/\sigma}\). The inner part uses the density bound
and (KRL16); the outer part uses the pointwise bound
\(s^{-p/\sigma}\). Consequently
\[
             \sup_zE_{\mathsf R^z}\rho_0(X_s,V_s)^{-p}
                                     \le C s^{-p/\sigma}.
 \tag{KRL17}
\]
Take \(p=a\sigma\). It is ALWAYS less than \(Q\), since
\(a<1\) and \(Q=d(2+\sigma)>\sigma\). Therefore
\[
 \sup_{(t,z)}E_{\mathsf R^{t,z}}\int_0^u b_r(X_s,V_s)ds
       \le C\int_0^u s^{-a}ds
                      =B u^{1-a}=B u^\theta .
 \tag{KRL18}
\]
This is uniform in \(r\) and in every initial position and
velocity. The same estimate holds for the backward reference;
the sign change in the integrated position increment does
not alter its density bound or scaling.
Setting the row equal to the reference outside the original
equation domain can only decrease this positive action.

## KRL7. Classical and exterior scope

The radius is smooth for every \(r>0\), so the constructed
profiles satisfy even stronger regularity than the admitted
local \(C^1_{t,x}C^2_v\) classical convention. The row is only
measurable, as permitted; all receiver values are the actual
global profile values. The forcing is the genuine exact
residual, zero on the core and uniformly bounded elsewhere.
The fixed cutoffs keep the full exterior profile bounded.

All parameters except \(r\) are fixed before taking the family
limit. The small core may depend on the prescribed contrast,
\(\theta,\sigma,d,c\) and the fixed bump amplitude; it does not
shrink along the sequence. No unproved dynamics, stopping law,
or conditional density is needed to verify the PDE family.

## KRL8. Spatial endpoint lower bound and all-dimensional sharpness

At \(v=0,t=3/4\), compare \(x=0\) and \(x=r^q e_1\).
Their background radii are \(r\) and \(2^{1/(2q)}r\).
Therefore the background difference has magnitude at most
\(C_q r^\sigma A(L_r)\), uniformly in the oscillatory phase.
The bump difference is exactly
\(2C_b r^\sigma A(L_r)\).
Choose the fixed \(C_b\) large enough that it dominates the
background bound. Then
\[
          |f_r(3/4,0,0)-f_r(3/4,r^qe_1,0)|
                            \ge c_b r^\sigma A(L_r).
 \tag{KRL19}
\]
The distance is \(r^q\), and \(q\alpha_*=\sigma\).
Thus its endpoint quotient is at least \(c_bA(L_r)\).
The two points are interior for small \(r\).

The family is globally defined with uniformly bounded forcing,
so SKE5's one fixed kinetic dilation and amplitude normalization
make the action budget and bounded-data norm at most one.
They change neither the leading squared-logarithmic coefficient
nor its divergence.

Since \(a=1-\theta\), the construction admits EVERY
\(c<c_\theta=1/[2|\log(1-\theta)|]\) in EVERY dimension.
For any proposed modulus coefficient below \(c_\theta\),
choose the construction's \(c\) strictly larger than that
proposed coefficient. The ratio to the proposed modulus
diverges. Together with SLM's upper estimate for every
coefficient above \(c_\theta\), this proves the sharp leading
threshold without condition (SLM4).

The critical lower-order modulus at exactly \(c_\theta\)
remains open. No conclusion against the unrestricted target's
some-positive-exponent assertion is drawn.

## Exact dependencies and priority

- SKE, `communication_superlog_kato_endpoint_counterfamily.md`,
  `6e345b837e1a343e6c58819641a36d34bfab201c`;
  independent audit
  `ede28f764edf4c68094a8403a1cd8e838c065a98`.
- SLM, `communication_sharp_leading_kato_modulus.md`,
  `a5f7a40c9a48854db4cb92f3ca12b0ea196fcfb5`;
  independent audit
  `alternative_audit_sharp_leading_kato_modulus.md`,
  `269cf5ff1f55dd3db94ea453ba007cbd9958c9e7`.
- The exact authoritative target remains
  `../../launch_message.txt`,
  `524f80602f92cc3a7529e4dff5a6d3a849de0c50`.

The new mechanism, proposed by root, is joint kinetic
concentration of the action and the matching joint-density
estimate. This note supplies its differential, generator,
response, exact-PDE, and endpoint verifications.

