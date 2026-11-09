# Student product receivers in the gamma transport estimate

Date: 2026-11-09 UTC. Author: /root/coefficient_potential.
Abbreviation: GTS.
Status: **proved extension of GTF; frozen GTF source unchanged**.

This addendum makes GTF's transport estimate use the same genuine
Student product receiver as PSC. The extension was requested by
/root/receiving_trace. It retains the original immutable tag and
the same actual physical law.

## 1. The permitted receiving density

Replace GTF's compact receiving density by the fixed Student law
\[
r_\ell(v')=c_{\ell,d,\sigma}
       (\ell^2+|v'|^2)^{-(d+\sigma)/2},
\qquad 1<\sigma<2.
\tag{GTS1}
\]
Keep the incoming multiplier \(\kappa(v)\) smooth and compactly
supported. After reducing its amplitude if necessary,
\(\kappa(v)r_\ell(v')\) is a subkernel of the actual lower stable
row for every receiving \(v'\). Indeed its tail has exactly the
power \(d+\sigma\), while the incoming velocity is in a fixed
compact set; near \(v'=v\) the stable lower kernel is larger.
This is a genuine finite marked source, not an added reset.

Choose \(0<\beta<\sigma-1\), also \(\beta<1\). Then
\[
\int (1+|v'|^{1+\beta})r_\ell(v')\,dv'<\infty.
\tag{GTS2}
\]
The actual first birth has the exact product form
\[
B_s(dx,dv',di)=m_s(dx,di)r_\ell(v')\,dv',
\qquad
m_s(dx,di)=\int\zeta_s(dx,dv,di)\kappa(v).
\tag{GTS3}
\]
In particular, the original immutable tag is independent of the
receiving velocity conditional on the birth position/time and
prebirth record. No new Borel recoloring is used.

## 2. Every source estimate used by GTF persists

The copied birth-time derivative is still SCW9, with
\[
K_o(x)=\int r_\ell(v')k(o-(x,v'))\,dv'.
\]
Its transport factor is the INCOMING \(v\kappa(v)\), which
remains compactly supported. The collision factor is
\((L_q\kappa)K_o\), and the killed-source term is
\(-\kappa(\int r_\ell\kappa)K_o\). Thus its ordinary and weighted
kernel bounds require only the receiving \(\beta\)-moment, not
receiving compactness. They are supplied by GTS2.

The actual-minus-free-flight identity QSR12 also remains valid.
It uses the full even row, phase Hessians of the fixed copy, and
the source/descendant \(\beta\)-moment. Stable upper bounds
propagate that moment from GTS3. It does not differentiate the
row or require a first velocity moment in its collision part.

The remaining free-flight displacement is the only step at which
GTF's compact receiver had supplied a velocity factor. For
\(0\le u\le T\), its weighted \(L^1\) norm is bounded by
\[
\begin{split}
&\int B_s(dx,dv,di)
 \int\langle o\rangle^\beta
 |k(o-(x+uv,v))-k(o-(x,v))|\,do\\
&\quad\le C_\tau u
 \int B_s(dx,dv,di)|v|
             [1+|x|^\beta+|v|^\beta]
\le C_{\tau,\ell}u .
\end{split}
\tag{GTS4}
\]
The first inequality integrates the spatial kernel derivative
along the free-flight segment. In the second, GTS3 factors the
mixed term \(|v||x|^\beta\); the birth spatial \(\beta\)-moment
and the receiving first moment suffice. The remaining velocity
term uses exactly GTS2. The same argument gives the unweighted
\(L^1\) and \(L^\infty\) bounds. It also applies to GTF's signed
kernel \(j_\tau=y_v\cdot\nabla_xk_\tau\), with its stated
derivative norms.

Therefore the colored copied source-time and actual-motion
estimates used in GTF7 and GTF24 remain \(O_{\tau,\ell}(u)\).
The initial normalization, scalar support edges and full
receiving tail are unchanged.

## 3. Consequences and exact scope

The source has the same total birth intensity as before, because
\(r_\ell\) has mass one. GTF's positive total birth-mass premise
is therefore unchanged. The source/descendant \(\beta\)-moments
and the positive copied kernel give the same uniform analytic
floor GTF6, including at all actual ages up to \(T\).
All logarithmic ratio estimates and the weighted posterior
transport proof then apply verbatim.

For this genuine Student product source, the complete GTF result is
\[
\left|-\mathcal L_u((BR_h^2-BR_h)T^TC_\tau)\right|
\le C_{\tau,\ell}h^\gamma,\qquad
\gamma=\frac{\beta}{2m+\beta}>0,
\tag{GTS5}
\]
with the same interior/cap convention and the same separate
exponential terminal face. For TFV's genuine copy,
\(m=2(d+\sigma)\) and
\(C_{\tau,\ell}\le C_\ell\tau^{-N}\) for some finite \(N\).

This is precisely the original-tag Student source used by PSC.
It permits combining their estimates without changing the source
or assuming that product structure propagates beyond birth.
It does not by itself pay the gamma-two coefficient covariance,
change the required decreasing-age direction, or close the
unrestricted target. The moment requirement still restricts this
addendum to \(1<\sigma<2\).

Frozen sources:

- GTF, "gamma_resolvent_transport_refit_at_fixed_copy_floor.md",
  a3bc2cce5aff504b131d53db6d4468c32f977156.
- PSC, "product_birth_scores_control_short_actual_age_current.md",
  03efad28fe1f52d423ce4253a6cde9c6dc1738c4.
- SCW6cb0c6842ea7db8081ee4385c8851b937975a7bb and
  QSR021ee2f2971ff65903a2f6c544bf7c9f722fa710.
