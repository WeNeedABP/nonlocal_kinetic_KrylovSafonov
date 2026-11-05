# Exact logarithmic source cancellation on the ancient native family

Date: 2026-11-04. Author: `/root/core_challenge`.
Abbreviation: LSCN. Status: proved contact identities and barrier estimates;
the temporal contact obligation remains open.

Inputs: AHB3's pointwise sharp range, NCI's native classical diagonal,
and IWB (`challenge_transport_invariant_weighted_barrier.md`). The time
variable below is the native actual time \(s\ge0\), so
\(T=\partial_s+v\cdot\nabla_x\) and \(TW+L_kW=g\). An original-forward
earliest-time boundary is a native-future boundary in this convention.

## LSCN1. A horizon-explicit positive pair

Choose
\[
0<\beta<\min(1,\sigma),\qquad
\max(1,\sigma)<M<\min(2,d+\beta),\qquad m=M-\beta>0.
\tag{LSCN1}
\]
The additional choice \(\beta>\max(0,\sigma-d)\) makes this possible.
Take \(0<\alpha\le\beta/8\). Put
\[
\ell_\alpha(s)=[1+\log(2+s)](2+s)^{\alpha/\sigma},
\quad y=x-sv,\quad V=\langle v\rangle,\quad Y=\langle y\rangle,
\quad \Psi=Y^M V^{-m}+V^\beta.
\tag{LSCN2}
\]

AHB3 gives a pointwise nonnegative function \(Q_\alpha\) such that
\(W_0:=U_\alpha\ge-\alpha Q_\alpha\),
\(W_1:=1-U_\alpha\ge-\alpha Q_\alpha\), and
\[
Q_\alpha(s,x,v)\le C[1+\log\mathcal R]\mathcal R^\alpha,
\quad
\mathcal R\le C\{1+s^{1/\sigma}+V+(|x|+sV+s)^{1/(1+\sigma)}\}.
\tag{LSCN3}
\]
Constants are structural, rather than unspecified functions of a horizon.
Weighted arithmetic-geometric mean and \(x=y+sv\) imply
\[
\mathcal R\le C(2+s)^{1/\sigma}(Y+V).
\]
Since \(\Psi\ge c(Y+V)^\beta\), it follows that
\[
Q_\alpha\le C\ell_\alpha(s)\Psi.
\tag{LSCN4}
\]
Here \(r^\alpha(1+\log r)\le C_\beta r^\beta\) for \(r\ge1\)
was used with the displayed range of alpha.

Fix a structural \(K\) larger than the constant in LSCN4. On every
fixed native horizon, the NCI diagonal gives positive fields
\[
u_i=W_i+K\alpha\ell_\alpha\Psi\ge\alpha\ell_\alpha\Psi,
\qquad i=0,1,
\tag{LSCN5}
\]
on all actual receivers. The same \(K\) works on all finite horizons;
the native realization index may depend on the horizon and alpha.
Outside the convergence region, the original polynomial envelope and
the slower native diagonal give the same positivity as in NPL/IWB.
No global classical realization on all horizons is assumed here.

## LSCN2. Keep the exact barrier cancellation before estimating

Write \(F=-\log u\) for either label and temporarily suppress the index.
Because \(T\Psi=0\), the exact native identity is
\[
TF=\frac{L_kW}{u}-\frac{g}{u}
       -\frac{K\alpha\ell_\alpha'\Psi}{u}.
\tag{LSCN6}
\]
The term \(L_k\Psi\) has canceled. It must not be paid again if one
estimates the right side of LSCN6 directly.

Suppose \(v\) is a global velocity contact for
\(F(s,x,v)-B|v-c|^2\), and write \(q=v-c\). Then
\[
u(v+w)+u(v-w)
\ge2u(v)e^{-B|w|^2}\cosh(2Bq\cdot w).
\]
Combining this with \(W(v\pm w)\ge-\alpha Q_\alpha(v\pm w)\) gives
the exact pointwise upper bound
\[
-\frac{\delta_w^2W}{2u}
\le\min\left\{
1-e^{-B|w|^2}\cosh(2Bq\cdot w)
 +\frac{K\alpha\ell_\alpha}{2u}\delta_w^2\Psi,
\quad
\frac{W(v)}{u}
 +\frac{\alpha[Q_\alpha(v+w)+Q_\alpha(v-w)]}{2u}
\right\}.
\tag{LSCN7}
\]
The literal original row multiplies this minimum. The second entry
caps the artificial barrier receiver contribution using the ORIGINAL
sharp range. It is not a new kernel or an old-law budget transfer.

For an upper estimate one may replace the first entry by
\(1-e^{-B|w|^2}+C(\delta_w^2\Psi)_+/\Psi\), and the second by
\(1+C[Q_\alpha(v+w)+Q_\alpha(v-w)]/(\ell_\alpha\Psi)\).
This weakens LSCN7 but preserves its cap. Keeping its negative part
could be useful in a future argument; it is not used below.

## LSCN3. A capped barrier estimate with no hidden horizon constant

For \(S=Y+V\),
\[
\int\min\left\{\frac{(\delta_w^2\Psi)_+}{\Psi},1\right\}\nu(dw)
\le C\left[V^{-\sigma}+\left(\frac{s}{S}\right)^\sigma\right].
\tag{LSCN8}
\]
The constant is independent of \(s\), alpha, and any time horizon.

Here is the direct proof. On \(|w|\le cV\), the denominator weights
\(\langle v\pm w\rangle^{-m}\) are comparable to \(V^{-m}\), and their
relative first and second differences are bounded by \(C|w|/V\) and
\(C|w|^2/V^2\). For \(a(y)=\langle y\rangle^M\), \(1<M<2\) gives
\[
|\delta_z^2a|\le C|z|^M,
\qquad |a(y+z)-a(y)|\le C|z|(Y+|z|)^{M-1}.
\]
Use the exact product second-difference expansion and
\(\Psi=V^{-m}(Y^M+V^M)\). If \(s|w|\le S\), the cross term is bounded
by \(C(|w|/V)(s|w|/S)\), which is at most a constant times
\((|w|/V)^2+(s|w|/S)^M\). If \(s|w|>S\), the same conclusion follows
from \(|w|/V\le c\). Consequently
\[
\frac{|\delta_w^2\Psi|}{\Psi}
\le C\left[\left(\frac{|w|}{V}\right)^2
                +\left(\frac{s|w|}{S}\right)^M\right]
\qquad(|w|\le cV).
\tag{LSCN9}
\]
Integrating the capped terms uses \(\sigma<2\) and \(\sigma<M\), and
gives \(C V^{-\sigma}+C(s/S)^\sigma\). For \(|w|>cV\), the cap itself
costs only \(C V^{-\sigma}\). This proves LSCN8.

The native range terms in LSCN7 have a uniform cap as well. For
\(|w|\le cV\), LSCN3 implies
\[
\frac{Q_\alpha(s,x,v\pm w)}{\ell_\alpha\Psi}
\le C S^{\alpha-\beta}(1+\log S)\le C.
\tag{LSCN10}
\]
For the exterior, split at \(|w|=S\), use
\(\mathcal R(s,x,v+w)\le C(2+s)^{1/\sigma}(S+|w|)\), and integrate:
\[
\frac1{\ell_\alpha\Psi}
 \int_{|w|>cV}Q_\alpha(s,x,v+w)\nu(dw)
\le C V^{-\sigma}.
\tag{LSCN11}
\]
The logarithmic tail is integrable because \(\alpha<\sigma\); the
factor \(S^{\alpha-\beta}(1+\log S)\) is uniformly bounded.

Equations LSCN6--11 prove, at the contact,
\[
TF\ge-C\left[B^{\sigma/2}+V^{-\sigma}
             +\left(\frac{s}{Y+V}\right)^\sigma
             +\frac{\ell_\alpha'}{\ell_\alpha}\right]
       -\frac{|g|}{u},
\tag{LSCN12}
\]
where
\[
\frac{\ell_\alpha'}{\ell_\alpha}
=\frac1{(2+s)[1+\log(2+s)]}+\frac{\alpha}{\sigma(2+s)}.
\tag{LSCN13}
\]
Thus the focal geometry \(x\approx sv\), \(|v|\approx A\) costs
\(C(s/A)^\sigma\), not the crude \(C s^M A^{-\sigma}\) from estimating
the uncanceled absolute barrier source. Essential source bounds pass
through finite receiving Pucci expressions; the exterior upper bound
uses LSCN11 and then tends to zero. No exceptional row is selected.

## LSCN4. A normalized barrier has a favorable transport derivative

An alternative is even simpler for controlling long-horizon constants.
Set
\[
\widehat y=\frac{x-sv}{1+s},\quad
\widehat Y=\langle\widehat y\rangle,\quad
\widehat\Psi=\widehat Y^M V^{-m}+V^\beta.
\tag{LSCN14}
\]
The same AHB calculation gives
\(Q_\alpha\le C\ell_\alpha\widehat\Psi\): indeed
\(\mathcal R\le C(2+s)^{1/\sigma}(\widehat Y+V)\).
The velocity shift coefficient \(s/(1+s)\) is bounded by one, so IWB4
applied in these variables gives
\[
|L_k\widehat\Psi|\le C\widehat\Psi V^{-\sigma},
\tag{LSCN15}
\]
with a structural constant independent of the horizon. Moreover
\[
T\widehat\Psi
=-\frac{M}{1+s}
 \frac{|x-sv|^2}{(1+s)^2+|x-sv|^2}
 \widehat Y^M V^{-m}\le0.
\tag{LSCN16}
\]

Use \(u=W+K\alpha\ell_\alpha\widehat\Psi\), and define
\[
\vartheta=\frac{K\alpha\ell_\alpha\widehat\Psi}{u},\quad
f=\frac{\widehat Y^M V^{-m}}{\widehat\Psi},\quad
\chi=\frac{|x-sv|^2}{(1+s)^2+|x-sv|^2}.
\]
These are nonnegative, \(0\le f,\chi\le1\), and \(\vartheta\) has a
structural upper bound by positivity. The contact estimate retaining
the SIGN of transport is
\[
TF\ge-C B^{\sigma/2}-C\vartheta V^{-\sigma}
       -\vartheta\frac{\ell_\alpha'}{\ell_\alpha}
       +\vartheta\frac{M}{1+s}\chi f-\frac{|g|}{u}.
\tag{LSCN17}
\]
The last displayed positive term is genuine. Treating
\(|T\widehat\Psi|\) as an adverse source would discard it. Dropping
this favorable term, if necessary, leaves a bound with no unspecified
long-horizon constant and no focal factor \(s^\sigma\).

## LSCN5. What the ancient characteristic geometry still allows

In native time the useful fixed centers are OUTWARD:
\(v_0\approx Ae\), \(v_1\approx-Ae\). For
\[
P=B(|v_0-Ae|^2+|v_1+Ae|^2)-C_0\log R,
\]
the spatial transport of \(P\) is nonpositive, giving a favorable
increase of the high spatial score. The near-characteristic geometry
\(x_i\approx s v_i\) has \(R\approx2As\),
\(\widehat\Psi_i\approx A^\beta\), and \(\chi_i f_i\) small. The upper
score permitted by the barrier then behaves like
\[
2\log(1/\alpha)-2\log\ell_\alpha(s)-2\beta\log A
                     +C_0\log(2As)+O(1).
\tag{LSCN18}
\]
Its logarithmic growth matches the favorable transport
\(C_0/s\), while the time-factor term is of size
\(2/(s\log s)+2\alpha/(\sigma s)\) when the barriers dominate the
positive fields. This calculation is a permitted boundary geometry,
not a claim that one complementary native pair realizes it for all s.

At FIXED alpha, taking \(C_0<2\alpha/\sigma\) makes the general
barrier upper bound coercive in time: because \(C_0<\beta\),
\[
F_0+F_1-P\le2\log(1/\alpha)
 +(C_0-2\alpha/\sigma)\log(2+s)-2\log[1+\log(2+s)]+C_{A,B}.
\tag{LSCN19}
\]
This legitimately gives a finite future maximum at fixed alpha. It
does NOT pay that maximum: the velocity collision cost remains
\(B^{\sigma/2}+A^{-\sigma}\), while the favorable radial rate tends
to zero. At the near-characteristic geometry, the competing
\(\alpha/s\) coefficients also have the same coercivity-versus-source
orientation. The alpha and infinite-horizon limits cannot be exchanged.

## LSCN6. Moving centers have an explicit, potentially large price

Let \(A=A(s)\) increase and let
\(B(s)=K_1\log A(s)/A(s)^2\). Write
\(q_0=v_0-Ae\), \(q_1=v_1+Ae\),
\(E=|q_0|^2+|q_1|^2\), \(Q=q_0-q_1\). The exact extra time derivative is
\[
\partial_s P_v=B'E-2BA'Q\cdot e,
\qquad \frac{B'}B=\frac{A'}A\left(\frac1{\log A}-2\right).
\tag{LSCN20}
\]
It has no fixed favorable sign. Even inside a prescribed small relative
velocity error, put \(q_0=-\varepsilon Ae\),
\(q_1=+\varepsilon Ae\), \(0<\varepsilon<1\). Then
\[
\partial_sP_v
=BA^2\frac{A'}A
 \left[4\varepsilon-4\varepsilon^2
                    +\frac{2\varepsilon^2}{\log A}\right]>0.
\tag{LSCN21}
\]
It is an adverse loss in the score evolution, of order
\(\log A\,A'/A\). Relative contact placement alone does not eliminate
it. A power-law center \(A(s)\asymp(1+s)^\kappa\), which can make the
constant velocity source decay at least as \(1/s\), therefore leaves
a possible \(\log s/s\) loss. This is larger than the radial
\(C_0/s\) gain. The calculation does not assert that a native contact
must have these errors; a further source or contact condition could
still exclude them.

As another scale check, in IWB's fixed-strip placement write
\(\gamma=(M-2\beta+2\sigma+\varepsilon)/(M-C_0)\) and
\(\delta=1+\sigma-\gamma<\sigma\). If \(C_0=O(\alpha)\), dominance
of the crude receiving allowance requires
\(\alpha A^\delta\gg(\log A)^{\sigma/2}\). This forces
\(\alpha A^\sigma\to\infty\), so the large-velocity anchor bound
\(u_i\lesssim\alpha A^\sigma\) is no longer a near-zero statement.
This does not contradict its weaker logarithmic score bound; it records
why a near-bit interpretation at those growing centers would be invalid.

## Remaining executable obligation

The barrier source is now paid with explicit horizon-independent
constants and with its favorable transport term retained. What remains
is a native geometric statement forcing enough high contacts away from
the cheap near-characteristic region, or controlling the moving-center
error in LSCN20 using the original source and opposite-anchor structure.
No unrestricted contact theorem, occupation overlap, or target
resolution follows merely from the bounds proved here.
