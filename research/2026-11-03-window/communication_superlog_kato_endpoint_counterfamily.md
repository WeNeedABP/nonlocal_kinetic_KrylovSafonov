# Superlogarithmic endpoint loss with a fixed positive power-Kato budget

Date: 3 November 2026. Author: `/root/communication`.
Status: complete refinement of RKE; independent audit requested.
Root independently reconstructed the response estimate and requested
that the near-amplitude monotonicity be retained explicitly.

## SKE1. Strengthened conclusion

Retain any \(d\ge1\), \(0<\sigma<2\), \(0<\theta<1\), and
fixed strict ellipticity contrast \(0<\lambda<\Lambda\).
Use RKE's fixed choice
\[
 0<a<\min(1-\theta,d/\sigma),\qquad \theta_0=1-a>\theta .
\]
There is a single classical family with uniformly bounded data
and one uniform additive-reference Kato budget, for which the
spatial endpoint quotient grows as
\[
 A(\log(e/r)),\qquad
 A(L)=\exp\!\big(c(\log L)^2\big),\quad
                 0<c<\frac1{2|\log a|}.
 \tag{SKE1}
\]
For example \(c=[8(1+|\log a|)]^{-1}\) is admissible.

This exceeds every fixed power of \(\log(e/r)\). Consequently
a uniform endpoint estimate with ANY fixed logarithmic-power
correction also fails in this power-Kato class. The action
budget can be normalized to at most one by one fixed kinetic
dilation, as detailed below. No failure of a strict subendpoint
or of the authoritative some-positive-exponent target follows.

Choose a positive smooth extension of \(A\) to all real \(L\);
only \(L\ge2\) uses the formula in (SKE1), and all transition
values stay in a fixed compact interval.

## SKE2. Profiles and the signed residual

Replace RKE's background and spatial bump by
\[
 \begin{split}
 F_r(v)&=\rho_r(v)^\sigma A(L_{\rho_r(v)})
                     \sin(\log(1/\rho_r(v)))\chi(v),\\
 O_r(x,v)&=r^\sigma A(L_r)\varphi(v/r)
                          \cos(x_1/r^{1+\sigma}),\\
 f_r&=F_r+O_r,
 \end{split}
 \tag{SKE2}
\]
with the same radial cutoff, bump, regularized radius
\(\rho_r(v)=\sqrt{|v|^2+r^2}\), and
\(L_\rho=\log(e/\rho)\). These functions are smooth for each
\(r>0\) and uniformly bounded, because
\[
             e^{-\sigma L}A(L)\longrightarrow0
                        \quad(L\to\infty).
\]
The ratios \(A'/A\) and \(A''/A\) are bounded on the relevant
range and tend to zero. Thus
\[
 |D^jF_r(v)|\le C\rho_r(v)^{\sigma-j}A(L_{\rho_r(v)}),
                                      \quad j=0,1,2.
 \tag{SKE3}
\]
Choose the fixed core radius small enough that
\(A'(L)/A(L)\le\sigma/2\) for every \(L\) encountered there.
Then \(\rho^\sigma A(\log(e/\rho))\) is increasing in \(\rho\)
on that small range. This pays the near and middle mark
amplitude estimates, including receiving points closer to zero
than the departure point. It also gives
\[
 q^{-m}A(L+\log q)\le A(L),\qquad q\ge1,\ m\ge\sigma/2,
 \tag{SKE4}
\]
in that range. Hence RKE's tail estimate for the spatial bump
continues to hold with \(L_\rho\) replaced by \(A(L_\rho)\).

The signed radial leading integral in the stable background
generator is now
\[
                 \int A(1+y)\sin y\,dy .
\]
One integration by parts bounds its integral from a fixed point
to \(Y\) by
\[
 A(1+Y)+C+\int^Y A'(1+y)dy
                                      \le C A(1+Y),
\]
because \(A\) is eventually increasing. The regularization and
translation errors are bounded by
\[
 C(r^2+|v|^2)\int_{4\rho}^{c_0}s^{-3}A(L_s)ds
                    \le C\rho^2\rho^{-2}A(L_\rho).
\]
The departure term is paid as in RKE. Therefore the exact
uncorrected residual obeys
\[
 |G_r(x,v)|=|v\cdot\nabla_x f_r-L_{a_0}f_r|
                       \le C A(L_{\rho_r(v)})
                                  \quad(|v|<v_0),
 \tag{SKE5}
\]
and is uniformly bounded outside any fixed core. The latter
uses the same fixed-radius derivative/tail split as RKE and
\(r^{d+\sigma}A(L_r)\le C\).

## SKE3. The positive annular response dominates the residual

Keep the even radial mark sign
\[
 H_{r,v}(w)=\operatorname{sgn}(\sin(\log(1/|w|)))
                1_{\{\rho_r(v)^a<|w|<R_0\}}
\]
and the FULL response
\[
                  J_r(x,v)=\frac12\int H_{r,v}(w)
                                      \delta_w^2f_r(x,v)d\nu.
\]
All bump receivers still vanish because
\(\rho^a\ge8\rho\). The leading positive response is
\[
 C_d\int_{\rho^a}^{R_0}
                   A(\log(e/s))|\sin(\log(1/s))|\frac{ds}{s}.
 \tag{SKE6}
\]

Put \(U=a\log(1/\rho)\), so the upper endpoint in the logarithmic
coordinate is \(U\), and \(1+U=aL_\rho+1-a\).
Use the last interval of length
\[
                     \Delta\asymp U/\log U
\]
before this endpoint. Since
\(A'(L)/A(L)=2c\log L/L\), the ratio of \(A\) anywhere in this
interval to \(A(1+U)\) is bounded below by a fixed positive
constant. For large \(U\), the interval contains many full sine
periods, and its integral of \(|\sin|\) is at least a fixed
constant times \(\Delta\). Hence
\[
 J_{\rm lead}
       \ge c_a \frac{L_\rho}{\log L_\rho}
                         A(aL_\rho+1-a).
 \tag{SKE7}
\]

The translation and regularization errors are at most
\[
 C\rho^{2(1-a)}A(L_\rho),
\]
and the COMPLETE departure term, including the spatial bump,
is at most
\[
 C\rho^{\sigma(1-a)}A(L_\rho).
\]
These are the true nonzero terms; no mean-zero property of
\(H_{r,v}\) is asserted.

For large \(L\),
\[
 \frac{A(L)}{A(aL+1-a)}
           \le C_a L^\gamma,\qquad
                         \gamma=2c|\log a|<1.
 \tag{SKE8}
\]
This follows by expanding the difference of the two squared
logarithms; the \(O(1/L)\) shift inside the second logarithm
changes the ratio by only a bounded factor. Thus the displayed
error terms are negligible compared with (SKE7), and
\[
 J_r(x,v)\ge c_a\frac{L_\rho}{\log L_\rho}
                             A(aL_\rho+1-a)>0.
 \tag{SKE9}
\]
Consequently
\[
          \frac{|G_r(x,v)|}{J_r(x,v)}
                 \le C_a(\log L_\rho)L_\rho^{\gamma-1}
                                      \longrightarrow0 .
 \tag{SKE10}
\]
Choosing the fixed core radius small makes this ratio smaller
than the fixed ellipticity reserve.

## SKE4. Exact PDE and uniform action

Define the actual row by
\[
 k_r=a_0+(G_r/J_r)H_{r,v}\quad(|v|<v_0),\qquad
 k_r=a_0\quad(|v|\ge v_0).
\]
The denominator is the FULL original-profile response, so the
same exact identity as RKE gives \(h_r=0\) inside the core.
Outside the core set \(h_r=G_r\), which is uniformly bounded.
Every row is Borel and increment-even and lies in the same
fixed \([\lambda,\Lambda]\). Every \(f_r\) is classical with
the complete exterior values retained.

The coefficient multiplier is uniformly bounded; therefore
\[
 b_r(x,v)\le C\rho_r(v)^{-a\sigma}1_{\{|v|<v_0\}}
                  \le C|v|^{-p},\qquad p=a\sigma<d .
\]
The exact same additive stable density calculation as RKE gives
\[
       \sup_{(t,z)}E_{\mathsf R^{t,z}}\int_0^u b_r(X_s,V_s)ds
                   \le B u^{1-a}\le B u^\theta .
 \tag{SKE11}
\]
All constants, the core size and the reference are fixed
independently of \(r\). The coefficient correction has finite
mark rate for every fixed \(r>0\).

## SKE5. Growth of the endpoint quotient and normalization

At \(v=0,t=3/4\), the background cancels between the same two
interior positions as RKE. Thus
\[
 \frac{|f_r(3/4,0,0)-
   f_r(3/4,\pi r^{1+\sigma}e_1,0)|}
      {(\pi r^{1+\sigma})^{\sigma/(1+\sigma)}}
       =2\pi^{-\sigma/(1+\sigma)}A(L_r).
 \tag{SKE12}
\]
For every fixed \(m<\infty\),
\(A(L_r)/L_r^m\to\infty\). This rules out a uniform endpoint
modulus with a fixed logarithmic power.

If a common budget at most one and data norm at most one are
desired, they can be imposed without changing this divergence.
The family is defined globally in \(x,v\), with bounded forcing
globally. Choose one fixed kinetic dilation factor
\(\ell\le1\) such that \(B\ell^{\sigma\theta}\le1\), and set
\[
 \widetilde f_r(t,x,v)=f_r(\ell^\sigma t,
                            \ell^{1+\sigma}x,\ell v).
\]
The new coefficient is
\(k_r(\ell^{1+\sigma}x,\ell v,\ell w)\), the reference is still
the same constant \(a_0\), and its discrepancy is
\(\widetilde b_r=\ell^\sigma
 b_r(\ell^{1+\sigma}x,\ell v)\).
Exact reference scaling gives a Kato budget at most one.
The forcing scales by \(\ell^\sigma\). Divide the profile and
forcing by one fixed upper bound for their data norms; the row
does not change.

The two test positions now have separation
\(\pi(r/\ell)^{1+\sigma}\), and the endpoint quotient is the
old one times a fixed positive constant. Fixed logarithmic
shifts do not change its superlogarithmic growth. Therefore,
even with fixed structural parameters, budget at most one,
and bounded-data norm at most one, every fixed logarithmic-power
endpoint modulus fails.

The observed separation \(d_r\) satisfies
\(\log(e/r)\asymp\log(e/d_r)\). In terms of that separation the
extra factor has the growth type
\[
        \exp\!\big(c'[\log\log(e^e/d_r)]^2\big)
\]
for some \(c'>0\), up to fixed lower-order logarithmic factors.
No assertion about an optimal value of \(c'\) is made.

## SKE6. Scope and exact dependencies

The actual construction remains consistent with every strict
subendpoint estimate, because \(A(\log(e/r))\) grows more slowly
than every negative power of \(r\). It does not challenge the
original positive-exponent target. It strengthens the failure
of its LARGEST possible spatial exponent inside the extra
power-Kato class.

- RKE, `communication_radial_power_kato_endpoint_counterfamily.md`,
  `23bd930499faa6e70a13e0231162982dad93a31d`;
  independent audit
  `alternative_audit_radial_endpoint_counterfamily.md`,
  `2b7490434d7d1919da48599c2d249961e59d4deb`.
- KIB, `communication_kato_contrast_interpolation_bootstrap.md`,
  `5c5841ffb8d09a35df417b691290083c14a2ed7b`.
- EHT, `communication_weak_tail_endpoint_holder.md`,
  `4308912ef90a1fefba7e82ff06bc8e6c334bd52b`.

The new work is the explicit growing envelope, the signed
integration-by-parts bound, the last-logarithmic-interval
response, and the normalized superlogarithmic endpoint
divergence. The genuine PDE correction and reference budget
are unchanged in their exact scopes.

