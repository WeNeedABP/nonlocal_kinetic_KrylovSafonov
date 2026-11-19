# A genuine compensator-clock stop pays the receiving-weight cross term

**CST31 v1, 18 November 2026.** Author: `/root`.
Status: proposed auxiliary entropy-transfer and cross-term estimate;
independent audit requested. This does not establish the full signed
observation inequality or the target. In particular a singular age
weight cannot be omitted from a proposed application.

Use DBC31 v1 (`c0d1bd246570511502885160fdc1ba1c81bde8e1`) and its
independent audit (`48076fef6b1af61a1f5e0c1b47930e051668c79c`). Its
original common-law positive submartingale, kept at its literal true
box receiver, satisfies

\[
 0<H_t\le1,\quad H=H_0+M+A,\quad dA\ge0,
 \quad m_0=E_P H_0,
 \quad C_t=\int_0^t {dA_s\over H_{s-}},
 \quad D_t={H_t\over m_0}e^{-C_t},\quad dQ=D_HdP.         \tag{CST1}
\]

Here `A,C` are continuous and predictable, and the original bit is
retained. The original row `q` is common and lies in the stated stable
bounds. At a true pre-exit mark the density ratio is `r=H'/H`; under
`Q` the actual mark row is `qr`, with its changed drift retained.
Write `Psi(r)=r log r-r+1` and

\[
 K_Q=E_Q\int_0^{H\wedge\tau_j}\!\int q\Psi(r)\nu(dw)dt
                          \le-\log m_0.                 \tag{CST2}
\]

## 1. The stop and its literal receiving cost

For a fixed `L>0`, define the honest own stopping time

\[
                 \zeta_L=\inf\{t:C_t\ge L\}.            \tag{CST3}
\]

This is a stop in the actual original filtration. It is not conditioning
the future on a small entropy event. The field and original row are
unchanged before this stop. The original true box exit is still retained
and simultaneous exits are charged once.

Predictable Bayes gives

\[
 E_Q C_H={1\over m_0}E_P\int_0^H e^{-C_s}\,dA_s
       \le{E_P A_H\over m_0}
       \le{1-m_0\over m_0}.                             \tag{CST4}
\]

Continuity gives `C_(zeta_L)=L` on a finite crossing. Optional sampling
of the bounded density in CST1 therefore yields

\[
\begin{split}
 E_P[H_{\zeta_L}1_{\zeta_L\le H}]
 &=m_0e^L Q(\zeta_L\le H)\\
 &\le {e^L\over L}(1-m_0).                              \tag{CST5}
\end{split}
\]

This is a bound for the **weighted receiving mass**. No small bound
for `P(zeta_L<=H)` is asserted or required. Because the Brier first
variations are at most one and every observation kernel is normalized,
CST5 pays the complete finite-removal secant at this actual clock stop,
including diffuse stop times. It does not sum square roots of stop mass.

DBC gives `-log m_0<=C_H theta+o_j(1)`, so the cost is `O_L(theta)`
after the fixed-alpha classical limit when theta is small.

## 2. Forward entropy on the original live weighted population

At a predictable time before `zeta_L`,

\[
                     H_{t-}=m_0e^{C_t}D_{t-}.
\]

Thus the original live weighted forward entropy is paid:

\[
\begin{split}
 K_{P,L}
 &:=E_P\int_0^{H\wedge\tau_j\wedge\zeta_L}\!\int
            H_{t-}q\Psi(r)\nu(dw)dt\\
 &=m_0E_Q\int_0^{H\wedge\tau_j\wedge\zeta_L}\!\int
            e^{C_t}q\Psi(r)\nu(dw)dt\\
 &\le m_0e^L K_Q\le m_0e^L(-\log m_0).                 \tag{CST6}
\end{split}
\]

This transfer retains the exact positive finite-variation factor; it
works because an actual stop bounds that factor. It does not identify
the original and transformed characteristics. The two original color
submeasures may be summed inside CST6 since the field and clock are
common and the bit is in the initial sigma field.

## 3. A sender-only cross estimate

Let `a_i(t,z)` be any predictable bounded phase test taking values in
`[0,1]`, and write `Delta a_i=a_i(t,z+(0,w))-a_i(t,z)`. Use the actual
original live color measures before both stops. Define

\[
 \mathfrak C=\sum_i\int_0^H\!\int\mu_{i,t}(dz)
     \int q(t,z,w)(h'-h)\Delta a_i\,\nu(dw)dt,
\]

\[
 \mathfrak D_a=\sum_i\int_0^H\!\int\mu_{i,t}(dz)
     \int hq(t,z,w)|\Delta a_i|^2\nu(dw)dt.              \tag{CST7}
\]

Here `h=H_(t-)=h_j(t,z)` on the live source; every primed value is the
literal full receiving field. For any `eta>=1`, convex duality gives

\[
 |(r-1)u|\le\eta\Psi(r)
       +\eta(e^{|u|/\eta}-1-|u|/\eta)
 \le\eta\Psi(r)+{e\over2\eta}|u|^2
                       \quad(|u|\le1).                 \tag{CST8}
\]

Consequently

\[
 \boxed{\quad
 |\mathfrak C|\le\eta K_{P,L}
                            +{e\over2\eta}\mathfrak D_a.
 \quad}                                                   \tag{CST9}
\]

The right side contains only sender weight `h`. The receiving weight
`h'` that appears in the direct Hellinger/Cauchy bound has been removed
through the correctly oriented forward entropy, with the real clock
stop and its receiving cost paid. No source-receiver symmetry is used.
The formula first holds on finite annuli; its nonnegative bounds give
the full integral whenever the displayed sender energy is finite.

## 4. Brier backprojections and genuine posterior Dirichlet energy

For any normalized convolution observation in the free chart, let

\[
 P_i(y)=\int G(y-\Xi_r(z))h(z)\mu_i(dz),\quad
 P=P_0+P_1,\quad u=P_1/P.
\]

Use the actual Brier derivatives

\[
 \beta_0=u^2,\quad\beta_1=(1-u)^2,
 \quad a_i(z)=\int G(y-\Xi_r(z))\beta_i(y)dy.             \tag{CST10}
\]

A physical velocity mark shifts the free chart by `D_r w=(rw,w)`.
Translation of the integration variable and Jensen give

\[
 |\Delta a_i(z)|^2
 \le\int G(y-\Xi_r(z))|\beta_i(y+D_rw)-\beta_i(y)|^2dy
 \le4\int G(y-\Xi_r(z))|u(y+D_rw)-u(y)|^2dy.            \tag{CST11}
\]

With `q<=Lambda'`, this proves

\[
 \mathfrak D_a\le4\Lambda'\mathfrak D_{\rm post},
 \quad
 \mathfrak D_{\rm post}
 =\int_0^H\!\int\nu(dw)\int P(y)
                    |u(y+D_rw)-u(y)|^2dy\,dt.           \tag{CST12}
\]

For comparison, a translation-invariant output jump operator of
intensity `a>0` produces exactly `a D_post` in the Brier risk. The
pointwise concave Bregman identity is

\[
 Q(p')-Q(p)-\nabla Q(p)\cdot(p'-p)
       =-(p_0'+p_1')(u'-u)^2.
\]

Integrating the generator and using the even mark measure moves its
receiving population weight back to `P(y)`, giving the claimed positive
production. This last symmetry is that of the **translation-invariant
output operator**, not an invented base-variable symmetry of the
physical row `q(t,z,w)`.

If an exact proposed native ledger contains a positive term
`a D_post` and the cross CST7, choosing
`eta>=max(1,4e Lambda'/a)` absorbs at most half that production and leaves
the paid error `eta K_(P,L)`. The actual clock face contributes CST5.
This is a concrete conditional cross-term payment. It does not assert
that all other terms in that ledger have already been priced.

## 5. Limits of the payment and the exact next obligation

All the preceding estimates are unweighted in physical time. For a
nonnegative time/horizon weight bounded by `W_max`, the immediate bound
multiplies the entropy and clock errors by `W_max`. In particular the
crude bound with age weight `r^(-gamma)` is `O(theta r_f^(-gamma))`;
it need not vanish as the fine floor tends to zero at fixed theta.

If an exact stable-observation ledger has no remaining singular age
clock after the cross is absorbed, the new errors can be made small
by choosing theta small before alpha tends to zero. If a positive
`gamma/r` loss remains, that issue is still open. It cannot be removed
by calling the present entropy budget native or by dropping the clock
factor. The next action is therefore to retain the complete common-law
stable-observation current and identify every remaining term.
