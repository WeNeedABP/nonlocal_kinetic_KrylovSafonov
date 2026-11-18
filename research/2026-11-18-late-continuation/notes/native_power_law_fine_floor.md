# A power-law fine floor for the actual growing-power hinge ledger

Date: 2026-11-18 UTC. Author: `/root/native_current`.
Identifier: **NPF31**, version 1.
Status: auxiliary parameter theorem, written proof; independent audit requested.
This does **not** prove the signed native current criterion FGH26 or the target.

## 1. Exact input and conclusion

Use the same classical folded CPB law, raw field, immutable initial bit,
first-own-gray stop, and true box receiver as RHI28 and FGH30. In particular,
the loss is the actual nonnegative linear hinge

\[
A_a(W)=\delta^{-1}\operatorname{dist}(W,[a,a+1-\delta]),
\qquad a\in[-\eta,\delta+\eta],
\]

raised to the power \(q\) and normalized by \(c_q=2^{q-1}\). No raw-field
martingale premise is inserted. Keep every full receiving mark and the
nonnegative reserve FGH23. All parameters below are fixed before the
classical limit \(j\to\infty\), which precedes \(\alpha\downarrow0\).

Fix the outer power \(p\in(0,1)\), the fast exponent
\(0<a<\min(1,\sigma)\), the Student exponent \(m>d\), and the fixed
prospective-horizon interval \([T_1,T_2]\subset(0,H]\). Let
\(\gamma=p C_*\Lambda\), where \(C_*\) is the asymptotic full-mark
constant established in FGH19 (the argument is reconstructed in section 3).

There are fixed positive constants \(K,D,M,c,B,P\) for which the choices

\[
L=\log(1/\alpha),\quad q=\max(3,cL),\quad
\delta=D\alpha L,\quad \eta=C_M\alpha L,
\tag{NPF1}
\]
\[
r_f=\alpha^{\sigma K},\qquad
\varepsilon_{\rm mix}=\alpha^B,\qquad
\varepsilon_{\rm pad}=\alpha^P
\tag{NPF2}
\]

have a uniform positive coarse face, a vanishing weighted fine face, and
vanishing weighted source and true-receiver debits, each at a positive
power of \(\alpha\). Thus FGH26 may be imposed at this genuine power-law
fine floor. Its signed reserve-minus-dilation premise remains unresolved.

## 2. High powers of the genuine raw overshoot

AHB's actual maximal moment and pointwise two-anchor envelope imply, exactly
as in FGH7, for every real \(k\ge1\) with \(k\alpha\le\beta/2\),

\[
\limsup_{j\to\infty}{\mathbb E}O_*^k
 \le (C_\beta\alpha k)^k,
\qquad 0<\beta<\min(1,\sigma).
\tag{NPF3}
\]

The genuine box contribution is \(O(R_j^{k\alpha-\beta})\) at fixed
\(\alpha,k\), so it is removed before making \(k\) large along (NPF1).
The original CPB approximation error has the same fixed-parameter order.

Localize the static fine face to \(R_{\rm kin}\le\alpha^{-M}\). The AHB
envelope gives \(-\eta\le W_j\le1+\eta\) there, after the classical limit,
for a fixed \(C_M\). Put

\[
Z_*=1+\eta/\delta+O_*/\delta.
\]

For fixed \(D,M\), (NPF3) at \(k=q,2q\) shows that there is a function
\(\omega(c)=\omega_{D,M}(c)>0\), with \(\omega(c)\to0\) as \(c\downarrow0\),
such that

\[
\limsup_j c_q({\mathbb E}Z_*^{2q})^{1/2}
 +\limsup_j c_q{\mathbb E}Z_*^q
 \le C\alpha^{-\omega(c)}.
\tag{NPF4}
\]

For example, enlarging a fixed structural constant, one may take
\(\omega(c)=2c\log[C(2+C_M/D+c/D)]\). Minkowski's inequality gives
\(\|O_*/\delta\|_{2q}\le Ccq/(cDL)=2Cc/D\); raising a fixed bound for
\(\|Z_*\|_{2q}\) to \(q=cL\) and multiplying by \(2^{q-1}\) proves (NPF4).
The harmless factor two in \(\omega\) absorbs constants and the eventually
inactive maximum in \(q=\max(3,cL)\). Also \(2q\alpha\to0\), as required.

## 3. The full-mark constant is independent of the later power exponents

For the normalized fast-plus-Student mixture, the positive log shift ratio
\(\ell_+(z,h)\) satisfies uniformly in the center

\[
\ell_+(z,h)\le C|h|^a,\qquad
\ell_+(z,h)\le BL+C+2m\log(1+|h|),\quad |h|\ge1.
\tag{NPF5}
\]

The first two logarithmic derivatives of the mixture are uniformly bounded.
For \(\theta=(q-1)^{-1}\), pair the two original even marks. On every
fixed annulus the paired inverse-power increment, multiplied by \(q-1\),
converges uniformly in the center to its paired logarithmic increment.
The latter has the integrable majorant \(C|h|^2\) at zero and
\(C|h|^a\) at infinity.

For the complementary large tail and all sufficiently small \(\alpha\),

\[
(q-1)(e^{\theta\ell_+}-1)
 \le C e^{2B/c+C}|h|^{(a+\sigma)/2}.
\tag{NPF6}
\]

First choose the fixed annulus radius so the stable integral of this tail
is at most one, then choose \(\alpha\) so the fixed-annulus expansion error
is at most one. This proves

\[
(q-1)\frac{L_{\rm crow}(G_r^{-1/(q-1)})}{G_r^{-1/(q-1)}}
 \le C_*\Lambda/r.
\tag{NPF7}
\]

Here \(C_*\) is structural and independent of \(B,c\); the threshold
\(\alpha_0(B,c)\) can be extremely small. This order of choices is legal:
\(B,c\) are fixed before \(\alpha\downarrow0\). No limiting actual law,
output minimizer, or label is used in this uniform kernel calculation.

## 4. The actual coarse, source, and receiving terms

The original compact initial law contains fixed positive submasses of both
colors with \(|W-I|\le M_0\alpha\), by its \(L^1\) near-bit estimate.
They are live for small \(\alpha\). On a fixed compact output set the
coarse mixture assigns both submasses uniformly positive densities.
The exact two-hinge minimization therefore gives

\[
B_q(0,y)\ge c_0(1-2M_0/(DL))^{cL}\ge c_1>0.
\tag{NPF8}
\]

The constant may depend on \(c/D\), which is fixed. This argument uses
the actual good submasses, not a Lipschitz estimate with a growing power.

The actual source is \(c_qq A^{q-1}e_j/\delta\), where
\(e_j=h_j+O(\alpha^2)\). Since \(q/\delta\le C/\alpha\), (NPF4) and
the padded first variation give, after \(j\to\infty\),

\[
S\le C\alpha^{1-\omega-(1-p)P}.
\tag{NPF9}
\]

All continuous gray receivers and all jump receivers in RHI's common middle
interval have literally zero loss. Every remaining first-gray receiver is
an actual opposite-endpoint jump; its probability is \(O(\alpha)+o_j(1)\).
Cauchy--Schwarz and (NPF4), with the one true receiving measure, give

\[
D\le C\alpha^{1/2-\omega-(1-p)P}.
\tag{NPF10}
\]

No fractional powers of separately split cohorts are summed. True box
receivers vanish first at fixed \(\alpha,q\), since their bound contains
\(R_j^{q\alpha-\beta}\). Simultaneous box/gray exits are charged once.
Multiplication by the maximum weight \(r_f^{-\gamma}\) costs
\(\alpha^{-\sigma K\gamma}\) in both (NPF9) and (NPF10). This avoids any
restriction \(\gamma<1\), and uses the same original stop for every horizon.

## 5. The actual fine face

Choose \(D=K/4\). Keep only latent points with
\(R_{\rm kin}\le\alpha^{-M}\) and normalized observation noise
\(|N|\le\alpha^{-K/2}\). At a common output their kinetic distance is
at most \(C\alpha^{K/2}\). The sharp modulus then bounds the diameter
of their raw values by

\[
(1+C\alpha)(C\alpha^{K/2})^\alpha+o_j(1)
 =1-(K/2)\alpha L+o(\alpha L)<1-\delta.
\tag{NPF11}
\]

The expanded decision range contains an interval covering all these values.
Its loss on every good input is exactly zero. The actual kinetic moment
gives bad-phase probability \(O(\alpha^{M\beta})\). Cauchy--Schwarz with
(NPF4) prices its integrated loss by
\(C\alpha^{M\beta/2-\omega}\). Independence of the observation noise and
the original latent state gives the separate bad-noise loss bound

\[
C\alpha^{-\omega}\left[
 e^{-c_a\alpha^{-aK/2}}
 +\alpha^{B+(2m-2d)K/2}\right].
\tag{NPF12}
\]

For the fixed probability reference, Holder's inequality gives
\(\int\rho^{1-p}B_q^p\le(\int B_q)^p\). Padding adds at most
\(\alpha^{pP}\). Consequently the weighted fine face tends to zero if

\[
p(M\beta/2-\omega)>\sigma K\gamma,\quad
p(B+(2m-2d)K/2-\omega)>\sigma K\gamma,\quad
pP>\sigma K\gamma.
\tag{NPF13}
\]

## 6. A noncircular parameter order

Let \(W=\sigma K\gamma\). Choose \(K>0\) sufficiently small that

\[
(2/p-1)W<1/4.
\]

Set \(D=K/4\), \(P=B=2W/p\), and choose \(M>4W/(p\beta)\).
These are fixed positive numbers. Now choose \(c>0\) sufficiently small
that

\[
\omega_{D,M}(c)<\min\{W/(2p),1/8\}.
\tag{NPF14}
\]

Then (NPF13) holds with strict margins. The weighted source exponent is
\(1-\omega-W-(1-p)P>0\), and the weighted receiving exponent is
\(1/2-\omega-W-(1-p)P>0\). The RHI drift condition holds because
\(\delta+2\eta=O(\alpha L)\to0\). The full-mark estimate (NPF7) holds
eventually despite the possibly large fixed ratio \(B/c\).

Therefore all faces and paid errors in FGH25 have the required strict
asymptotics under (NPF1)--(NPF2). The remaining condition is exactly

\[
\liminf_{j\to\infty}\int_{T_1}^{T_2}\int_0^{T-r_f}
(T-t)^{-\gamma}(\operatorname{Res}_j^T-
\operatorname{Dil}_j^T)\,dt\,dT\ge-o_\alpha(1).
\tag{NPF15}
\]

No estimate of the left side is proved here. In particular, moving the fine
floor to a power of \(\alpha\) does not create communication or turn the
absolute native transport budget \(O(\alpha)\) into a paid normalized
transport current: \(q/\delta\asymp1/\alpha\) can cancel that gain.

## Provenance and next action

Complete sources read: FGH30 blob `e61dc208dbad20ff12859e70775cae676b2cba4b`;
FNH30 blob `dea844896c405a7027642b6d49dd67c5190eb1f7`; RHI28 blob
`7b8cb6108da54d0dbe763823c233e2c02f381f58` and its independent review
`d8097c88e0ec4f3275ecc2d448f3566360e0f30e`; AHB blob
`1f03dfed40ed048469ae409ca9921d6bc36be82c`; CPB v2 blob
`9c264371414cff9e6206dfe9c9abb6c36147c00d`.

The new content is the strictly feasible power-law fine floor with all
growing-power raw moments, full-mark constants, true receivers, padding,
and weighted endpoints simultaneously priced. The next action is a signed
native estimate for (NPF15), or an exact horizon-averaged identity exposing
its remaining physical transport term. The target remains unresolved.
