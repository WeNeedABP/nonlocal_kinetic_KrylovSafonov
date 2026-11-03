# An explicit lower modulus at the critical leading coefficient

Date: 3 November 2026.
Refinement proposed by `/root`; independently derived by
`/root/communication`. Status: complete companion to KRL.
Abbreviation: CKL.

## CKL1. Statement

Fix every parameter of KRL: \(d\ge1\), \(0<\sigma<2\),
\(0<\theta<1\), and strict contrast \(\lambda<\Lambda\).
Write
\[
 a=1-\theta,\qquad \ell=|\log a|,
 \qquad c_\theta=(2\ell)^{-1},
 \qquad \alpha_*={\sigma\over1+\sigma}.
\]
For every \(\beta>1/\ell\), there is a classical family with
one fixed uniform additive-reference Kato budget of power
\(\theta\), uniformly bounded profile and forcing, and pairs
of interior points at distances \(\delta_r\downarrow0\), such
that, putting \(T_r=\log\log(e^e/\delta_r)\),
\[
 |f_r(z_r)-f_r(z'_r)|
 \ge c\,\delta_r^{\alpha_*}
       \exp\!\left(c_\theta T_r^2
                      -\beta T_r\log T_r-C_\beta T_r\right).
 \tag{CKL1}
\]
As in KRL, one fixed kinetic dilation and amplitude normalization
can make both the reference budget and the bounded-data norm at
most one. This changes only the lower-order constants.

Consequently, for every \(\beta'>1/\ell\), a uniform modulus
\(\delta^{\alpha_*}\exp(c_\theta T^2-\beta'T\log T)\)
fails for this normalized proper class. Choose the construction's
\(\beta\) strictly between \(1/\ell\) and \(\beta'\).
The difference \((\beta'-\beta)T\log T\) dominates the
retained \(O(T)\) cost.

This is a lower bound at the exact leading coefficient, not a
sharp second-order characterization. SLM's upper bound still has
the form \(\exp(c_\theta T^2+C T\log(e+T))\).

## CKL2. Exact envelope ratio

Replace KRL's envelope, for sufficiently large \(L\), by
\[
 A(L)=\exp\!\left(c_\theta(\log L)^2
                         -\beta(\log L)\log\log L\right),
 \tag{CKL2}
\]
and extend it positively and smoothly over smaller arguments.
With \(u=\log L\),
\[
 {A'(L)\over A(L)}
       ={u/\ell-\beta(\log u+1)\over L}.
 \tag{CKL3}
\]
This is eventually positive and at most \(C\log L/L\);
also \(|A''(L)|/A(L)\le C(\log L)^2/L^2\).
It tends to zero, so the same small fixed core ensures
\(A'/A\le\sigma/2\). The amplitude and all differential,
transport, bump-tail and signed-primitive estimates of KRL
therefore remain valid.

Set \(L'=aL+1-a\). Then
\(\log L'=u-\ell+O(L^{-1})\), and direct expansion gives
\[
 \begin{split}
 \log{A(L)\over A(L')}
 &=c_\theta\{u^2-(u-\ell)^2\}\\
 &\quad-\beta\{u\log u-(u-\ell)\log(u-\ell)\}+o(1)\\
 &=u-\beta\ell\log u+O(1).
 \end{split}
\]
Hence, with fixed positive two-sided constants,
\[
             {A(L)\over A(aL+1-a)}
                       \asymp L(\log L)^{-\beta\ell}.
 \tag{CKL4}
\]
The harmless \(1-a\) shift changes only an error tending to
zero; it is not dropped before this expansion.

## CKL3. The complete annular response still dominates the residual

The actual sign annulus and FULL response denominator are exactly
KRL11. The last logarithmic interval of length comparable to
\(L/\log L\) has envelope within a fixed factor of
\(A(aL+1-a)\), by CKL3. It contains a proportional measure
of phases with \(|\sin|\) bounded below. Thus
\[
 J_{\rm lead}\ge c{L\over\log L}A(aL+1-a).
\]
The genuine finite-radius regularization, translation and
departure errors are still bounded by
\[
 C\{\rho^{2(1-a)}+\rho^{2(1+\sigma)(1-a)}
                     +\rho^{\sigma(1-a)}\}A(L),
 \qquad L=\log(e/\rho).
\]
Every such error is negligible relative to the leading term by
CKL4. The complete original residual has magnitude at most
\(CA(L)\), and therefore
\[
                  |G_r|/J_r
                  \le C(\log L)^{1-\beta\ell}
                                      \longrightarrow0.
 \tag{CKL5}
\]
The strict condition \(\beta\ell>1\) is used here.

Choose the fixed core small enough for the same contrast reserve,
and define the row by KRL's exact formula \(k=a_0+(G/J)H\)
on that core and \(k=a_0\) outside. All original receiver and
departure values, including the spatial bump, remain in \(J\).
The genuine forcing vanishes on the core and is uniformly bounded
outside. The smooth kinetic radius makes every profile classical.

The pointwise action is again bounded by
\(C\rho_0^{-a\sigma}\). KRL's joint-density and kinetic-volume
calculation gives the SAME uniform-in-start budget \(Bu^\theta\)
in every dimension. Nothing in that calculation depends on the
old envelope's strict subcritical leading coefficient.

## CKL4. The physical-distance lower-order term is retained

The two kinetic bump points of KRL have distance
\(\delta_r=r^{1+\sigma}\) and profile difference bounded below
by \(c r^\sigma A(L_r)\). Their background difference is paid
by the same fixed large bump amplitude. Since
\[
 \log L_r=T_r-\log(1+\sigma)+o(1),
\]
substitution in CKL2 gives
\[
 \log A(L_r)
     =c_\theta T_r^2-\beta T_r\log T_r+O(T_r).
\]
This proves CKL1. Fixed rescaling or amplitude normalization
preserves its leading and \(T\log T\) coefficients.

No claim is made at \(\beta=1/\ell\), where CKL5 no longer
decays, or about the optimal second-order correction. These
families retain every positive subendpoint Hölder exponent and
do not refute the authoritative unrestricted some-exponent
target.

## Exact dependencies

- KRL, `communication_kinetic_radius_sharp_modulus_lower.md`,
  `8b43eac7a29746953277599d9d362edb363e58a1`;
  independent audit
  `alternative_audit_kinetic_radius_sharp_lower.md`,
  `f1e8bda3a13af120e98fe32de01c83e8b5830286`.
- SLM, `communication_sharp_leading_kato_modulus.md`,
  `a5f7a40c9a48854db4cb92f3ca12b0ea196fcfb5`;
  independent audit `269cf5ff1f55dd3db94ea453ba007cbd9958c9e7`.
