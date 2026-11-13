# Harmonic product identity for the bounded-predictor residual

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **BTR-H**, version 1.
Status: exact same-U product identity and a native-paid ground-change
forcing term; independent audit requested. The high-pass covariance
remains open.

This note keeps JBP's original population and observation, the SAME
Student-natural harmonic adjoint U of NLA, and every physical receiver.
It does not reveal the row or introduce a new continuation. It identifies
exactly which harmonic terms are paid by native Gamma_U and which term
is not.

## 1. One law, two algebraic ground rows, and the correct envelope

Use the original even q and first-source population M_t of JBP,
with t=T-tau before NLA's future reward support. The observation is
\[
 F=X_t+\tau V_t+\epsilon Z,\qquad D=V_t-Y,
\]
and its finite weight is
\[
 G(v)=g(v)h(x+\tau v+\epsilon Z),\qquad
 d\mathcal N=a_0^{-1}G(V_t)\,d(M_t\otimes\rho\otimes\varphi).
 \tag{BTH1}
\]
As before, g,h are the subexponential weights and
\((\partial_t+v\cdot\nabla_x)G=0\) with tau=T-t.
The noise samples and original first-birth time remain latent in
the prescribed manner.

Write g_S for the old Student ground. Define the two rows
\[
 Q_S(v,w)=q(v,w){g_S(v+w)\over g_S(v)},\qquad
 Q_G(v,w)=q(v,w){G(v+w)\over G(v)}.
 \tag{BTH2}
\]
Both small generators use their TRUE symmetric-PV/canonical drift.
Q_S is NLA's actual conservative natural row. Q_G is only the
algebraic row used in the endpoint-G product calculation; the physical
population M_t continues under the original q.

The same bounded classical NLA field U satisfies
\[
 (\partial_t+v\cdot\nabla_x+L_{Q_S})U=0,\qquad 0\le U\le1
 \tag{BTH3}
\]
on this pre-reward strip. Its full actual Q_S jump energy has native
integrated budget C d_j.

Fix one of BTR-U's finite dictionaries of smooth bounded predictors
Phi(F,D). For the harmonic product calculation minimize the U-loss:
\[
 \mathcal E_U(T,\tau)
    =\min_{\Phi\in\mathcal D}
          E_{\mathcal N}|U(t,X,V)-\Phi(F,D)|^2.             \tag{BTH4}
\]
This is the SAME observation and field, with a different allowed target
inside the finite regression problem. Its envelope is legitimate by
the finite-dictionary argument in BTR/BTR-U.

It is important not to differentiate U-loss through a selector that
minimizes only the bit loss: their switching losses need not agree.
Using BTH4 avoids any such unproved switching-variation term.
All identities below first hold for a fixed dictionary member, and
then hold almost everywhere for an active minimizer of BTH4.

Put
\[
 r(v)=U(t,x,v)-\Phi(x+\tau v+\epsilon Z,v-Y).
\]
The squared error E_U is homogeneous in the finite population mass.
The exact true source loss S_U is the same expression under the
literal original product birth, multiplied by G/a_0.

## 2. Exact original-law product identity

For a fixed dictionary member, ballistic cancellation gives
\[
 (\partial_t+v\cdot\nabla_x)\Phi(F,D)=0.
\]
The forward derivative of G r^2 contains the explicit field term
\(2G r(\partial_t+v\cdot\nabla_x)U\). Using BTH3 and reversing time,
the complete derivative is
\[
 \mathcal E_U'
   =E_{\mathcal N}\!\left[
        2rL_{Q_S}U
          -G(V)^{-1}L_q(G r^2)(V)\right]
       -1_{(a,b)}(T-\tau)\mathcal S_U .
 \tag{BTH5}
\]
There is no reaction or source term missing from this expression.

At each fixed classical stage all operations are legal. U has the
individual bounded phase derivative norms supplied by NLA, while the
finite dictionary and the two subexponential factors bound the complete
original test and its first two velocity derivatives by a polynomial
in Y. The original large-mark measure is finite. One differentiates
the COMPLETE original expression before taking native limits.

Split at |w|=1. Write
\[
 \mathcal V_{G,sm}=G^{-1}L_q^{sm}G,\qquad
 \lambda_{q,lg}=\int_{|w|>1}q(v,w)\nu(dw).
\]
Both are uniformly bounded. The small product identity gives
\[
 2rL_{Q_S}^{sm}U-G^{-1}L_q^{sm}(G r^2)
 =
 2rL_{Q_G}^{sm}\widehat\Phi
   -\Gamma_{Q_G,sm}r-\mathcal V_{G,sm}r^2
   +2r(L_{Q_S}^{sm}-L_{Q_G}^{sm})U.                      \tag{BTH6}
\]
Here \(\widehat\Phi(v)=\Phi(x+\tau v+\epsilon Z,v-Y)\).
The full large-mark identity is
\[
 2rL_{Q_S}^{lg}U-G^{-1}L_q^{lg}(G r^2)
 =
 2rL_{Q_S}^{lg}U
  -\mathcal R_{Q_G,lg}(r)
  +\lambda_{q,lg}r^2,                                  \tag{BTH7}
\]
where the RECEIVING residual is literally
\[
 \mathcal R_{Q_G,lg}(r;v)
   =\int_{|w|>1}Q_G(v,w)
       |U(t,x,v+w)-\Phi(F+\tau w,D+w)|^2\nu(dw).         \tag{BTH8}
\]
The natural outgoing rate and reaction have already canceled.
Replacing U(v+w) in BTH8 by U(v) is not part of this formula.

## 3. Separate the frozen reproducer from its true residual

Let H_v be SPC's frozen Gevrey kernel for the product ground G.
Define
\[
 A_H f(v)=\int[f(v+w)-f(v)]H_v(w)\,dw,\qquad
 \mathfrak D_G f=L_{Q_G}^{sm}f-A_Hf.                    \tag{BTH9}
\]
BTR uses exactly this residual; its definition is not changed here.

Since \(\widehat\Phi=U-r\),
\[
 L_{Q_G}^{sm}\widehat\Phi
       =\mathfrak D_G\widehat\Phi+A_HU-A_Hr.
\]
Substitute in BTH6--7. The exact pointwise integrand of BTH5 is
\[
 2r\mathfrak D_G\widehat\Phi
       +\mathfrak L_G(r)+2r\mathfrak K_U,                \tag{BTH10}
\]
where
\[
 \mathfrak L_G(r)
  =-2rA_Hr-\Gamma_{Q_G,sm}r-\mathcal R_{Q_G,lg}(r)
       +(\lambda_{q,lg}-\mathcal V_{G,sm})r^2,           \tag{BTH11}
\]
\[
 \mathfrak K_U
   =A_HU+(L_{Q_S}^{sm}-L_{Q_G}^{sm})U
                       +L_{Q_S}^{lg}U.                 \tag{BTH12}
\]
Thus
\[
 \boxed{\quad
 \mathcal E_U'
   =2E_{\mathcal N}[r\mathfrak D_G\widehat\Phi]
       +E_{\mathcal N}\mathfrak L_G(r)
       +2E_{\mathcal N}[r\mathfrak K_U]
       -1_{(a,b)}(T-\tau)\mathcal S_U .
 \quad}                                                  \tag{BTH13}
\]
Every row and receiving value in this identity has been specified.
In particular the original-to-Student harmonic change is not
silently treated as equality of generators.

## 4. The low-frequency part keeps the true small and large residual forms

SPC's kernel bound gives, uniformly in the hidden parent and samples,
\[
 \int{|H_v(w)|^2\over Q_G(v,w)|w|^{-n-\sigma}}\,dw\le C,
 \qquad \int H_v=0.
\]
Split A_Hr into |w|<=1 and |w|>1. On the first part use Delta r;
on the second write the receiving r(v+w) and the current r(v)
separately. Cauchy--Schwarz and Young give
\[
 -2rA_Hr
     \le\tfrac12\Gamma_{Q_G,sm}r
            +\tfrac12\mathcal R_{Q_G,lg}(r)+C r^2.
\]
This argument applies to any bounded smooth r; it does not require
r to be a polynomial. Therefore
\[
 \boxed{\quad
 \mathfrak L_G(r)
    \le C r^2-\tfrac12\Gamma_{Q_G,sm}r
                  -\tfrac12\mathcal R_{Q_G,lg}(r).
 \quad}                                                  \tag{BTH14}
\]
The retained receiving square is the TRUE U receiving square from
BTH8. There is no large-tail or sender/receiver substitution.

## 5. Every term in the harmonic forcing is paid by Gamma_U

There is a structural pointwise estimate
\[
 \boxed{\quad
 |\mathfrak K_U|^2\le C\Gamma_{Q_S}U .
 \quad}                                                  \tag{BTH15}
\]
It uses the FULL native jump energy, including all large receivers,
but no derivative bound of U or q.

For A_HU, the Student natural row has the global lower bound
\[
 Q_S(v,w)\ge c\langle w\rangle^{-n-\sigma}.
\]
H_v has the uniform Gevrey tail from SPC/JBP. Hence
\[
 \sup_v\int {|H_v(w)|^2\over Q_S(v,w)|w|^{-n-\sigma}}dw<C,
\]
and weighted Cauchy--Schwarz gives
\(|A_HU|^2\le C\Gamma_{Q_S}U\).

For the small difference of the rows, the logarithmic derivatives
of G and g_S are uniformly bounded on the fixed horizon.
Consequently
\[
 |Q_S(v,w)-Q_G(v,w)|\le C|w|,\qquad |w|\le1,
\]
and Q_S is uniformly positive there. Thus
\[
 \int_{|w|\le1}{|Q_S-Q_G|^2\over Q_S}\nu(dw)
     \le C\int_{|w|\le1}|w|^2\nu(dw)<\infty.
\]
The difference of the two symmetric-PV small generators is the
absolutely convergent paired expression
\(\int_{|w|\le1}(Q_S-Q_G)\Delta_w U\,\nu(dw)\).
The canonical drift is INCLUDED in that expression. Cauchy--Schwarz
bounds its square by \(C\Gamma_{Q_S,sm}U\).

Finally GSR/NLA gives the complete large-rate bound
\[
 \int_{|w|>1}Q_S(v,w)\nu(dw)\le C .
\]
Therefore
\[
 |L_{Q_S}^{lg}U|^2\le C\Gamma_{Q_S,lg}U.
\]
These three estimates prove BTH15. They are uniform in epsilon,
the finite dictionary, and the native classical derivative norms;
the fixed structural horizon and ground exponents determine C.

The actual population comparison also keeps its correct direction.
Since G(v)<=g(v)<=C g_S(v), NLA's bounded-potential product-start
change of law yields
\[
 \int E_{\mathcal N}\Gamma_{Q_S}U\,d\tau\,dT\le C d_j.    \tag{BTH16}
\]
This uses Q_S energy on the original parent, multiplied by G; it
does not identify Q_G with Q_S. The same exact source cohort and
the bounded physical/horizon integration multiplicity are used.

For any fixed eta>0, Young's inequality now gives
\[
 2E_{\mathcal N}[r\mathfrak K_U]
       \le\eta\,\mathcal E_U
               +C_\eta E_{\mathcal N}\Gamma_{Q_S}U.      \tag{BTH17}
\]
Thus the upper ledger pays this term LINEARLY in d_j, at the cost
of an additional bounded clock eta. Its signed integrated absolute
value is also at most C sqrt(d_j), since |r|<=1 and total mass is bounded.
Neither version uses a new native trace.

Combining BTH13--17 gives
\[
 \boxed{\begin{split}
 \mathcal E_U'
  \le{}&(C+\eta)\mathcal E_U
        -\tfrac12E_{\mathcal N}\Gamma_{Q_G,sm}r
        -\tfrac12E_{\mathcal N}\mathcal R_{Q_G,lg}(r)\\
      &+2E_{\mathcal N}[r\mathfrak D_G\widehat\Phi]
        +C_\eta E_{\mathcal N}\Gamma_{Q_S}U
        -1_{(a,b)}(T-\tau)\mathcal S_U .
 \end{split}}                                             \tag{BTH18}
\]

## 6. The field, fine face and source do not acquire a new gap

The same finite dictionary approximation proof applies with target U
instead of I. In BTU4, replace the colored numerator by the integral
of the bounded variable U against the SAME observation kernel.
Its compact derivative bounds and positive total denominator are
unchanged. Thus a dictionary fixed before the native limit approximates
the unrestricted U posterior uniformly on each fixed fine strip.

Moreover boundedness gives, for EVERY predictor 0<=Phi<=1,
\[
 \left|E_{\mathcal N}(U-\Phi)^2
       -E_{\mathcal N}(I-\Phi)^2\right|
       \le2E_{\mathcal N}|U-I|.                          \tag{BTH19}
\]
NLA16--18 and the same Student comparison pay this error at ordinary
times and on the corresponding horizon integrals. Thus the native
immutable fine classifier still gives the U fine face; no sharp
modulus is transferred from theta to U.

At the first birth, M_a=0, so E_U(T,T-a)=0. At each literal product
birth the same elementary squared-loss comparison gives
\[
 \mathcal S_U\ge\mathcal S_I-2\,{\rm SourceError}_{|U-I|}.
\]
The true first-source U value is the conditional expectation of the
ONE future reward of NLA. Its aggregate initial absolute error is
at most C d_j by NLA16--17, including the transformed product receiver.
The weights G<=C g_S preserve this estimate. Therefore the integrated
positive binary source floor of JBP remains positive for S_U after
the native passage.

The dictionary U-risk selector is the same in its source and current.
The binary source lower bound is valid for any predictor, so no
identification of bit and U minimizers is needed.

## 7. The exact remaining same-U obligation

After multiplication by e^(-(C+eta)tau), BTH18 leaves only one term
outside the true negative forms, the positive source obligation,
and native-paid forcing:
\[
 \mathcal C_{\rm hp}
    =2E_{\mathcal N}
          [(U-\Phi)\mathfrak D_G\widehat\Phi].             \tag{BTH20}
\]
This is precisely the same-law high-pass covariance, now with every
harmonic and ground-change term accounted for.

An o(1) upper bound on its integrated positive part, or a signed
bound by the retained forms plus vanishing native work, would close
the finite-dictionary route in the fixed-model order described in
BTR-U. No such estimate is proved here.

In particular BTH15 does NOT apply to D_G Phi. It controls only
the actual harmonic forcing K_U. Replacing Phi by U inside D_G
would add a new residual, and posterior orthogonality does not
make BTH20 zero because the operator is tied to the hidden physical
parent. The original target remains unresolved.

Exact sources:
- JBP v1: 8435117a14ed78899841d99957ccb64c3d01d5e1.
- BTR v1: 701e3a868a5ce6d18a5b363f59aeb35094ea7d26 and audit
  a2c06557263fedd9c5e48bff948b64dbc97479ad.
- BTR-U v1: b965ec43a5ee8f53ea12e429c5f7c73ece36f049 and audit
  f99f6fa0ac86e20ae8987cdc5d18b2244a001d04.
- SPC v1: 1e1b06e24fc87de902e1325ee228a517ba72051d.
- NLA v2: a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, especially
  NLA15--18 and its exact first-source product-start convention.
- GSR: 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4.
