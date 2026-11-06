# Actual OEG cohorts retain their own phase deficit before spatial decoding

Date: 2026-11-06. Author: /root/kjn_audit.
Abbreviation: QOC.
Status: auxiliary actual-law estimate; independent reconstruction requested.
No affine velocity carrier or overlap theorem is asserted.

This uses the literal OEG jump law and its own envelope. It does not
import NUP/NTR's selected Brownian-center energy into that law. The
source-sensitive argument removes the generic inverse-age loss from
the time-integrated **own phase deficit**. The recent cohort's
curvature, and hence the common spatial decoder obtained by receiving
averages, retain an inverse-age coefficient.

## 1. Exact law, field, source, and orders

Read completely:

- [OEG](../../2026-11-04-window/regularization_upper_core_ordered_envelopes.md),
  071c35ad2341df54ff0f8a12f5eabbf892149953, and its audit
  773db4293cc75a30f91356ff98d740dc1dbdb43f;
- [QPS](krylov_actual_core_palm_final_block_comparison.md),
  cce1a32869d96a2932e4f4aefadfd079130d4699, for the exact source split;
- [QPD](krylov_actual_core_palm_native_decoder_gate.md),
  4a6b337eb1df522ac9150b041a67d0f05e910099, for the affine-carrier gate;
- CBT, ../../2026-11-02-evening/copy_pure_cohort_likelihood_and_ballistic_transfer.md,
  239c508d0cffbe2ac68c96eef6e21a68cfe696ff, and its complete audit
  d0fb3d94026b375fedb41b5c630eb2d3a3840745.

Fix OEG's horizon \(T\), \(b\ge1\), core radius \(0<r\le1\),
small native exponent \(\alpha\), and a sufficiently large native
index \(n\). Put \(\kappa_0=2-\sigma\).
For tag \(i\in\{0,1\}\), let \(P_i\) be its own literal conservative
OEG law, let \(\zeta_n\) be the true validity exit, and write

\[
 F_0=H_n,\quad F_1=G_n,\quad
 Y_i=(1-2i)F_i+i,\qquad
 W_i(t,z)=\int|\delta_w^2F_i(t,z)|\,\nu(dw).
 \tag{QOC1}
\]

The tag is static. No terminal conditioning or common-row assumption
is made. Formula OEG10 gives, before \(\zeta_n\),

\[
 (T+L_i)Y_i+c_0 W_i
       \le C_T\alpha b r^{\kappa_0}+\eta_n,
       \qquad c_0=\lambda/4.
 \tag{QOC2}
\]

The two rows differ. Their bounds and constant core are those of OEG.
Their actual full receivers, Borel exterior, and true jump exit are
retained exactly as in its weak Dynkin argument.

Split the actual finite independent source channel
\(\kappa g(w)dw\,dt\) from the lower floor, as in QPS1--2.
Here \(g\) is an even smooth compactly supported probability density.
In particular

\[
          g(w)\le C_g|w|^{-d-\sigma},
 \tag{QOC3}
\]

with finite \(C_g\). Each source proposal is an actual jump.
At a source time \(s\), attach any causal post-mark weight
\(0\le a_s\le a_*\); impose \(s<\zeta_n\), so the receiver is still
valid. Source selection need not be even: only the dominating full
source channel used in the upper bound has even density \(g\).

For exponential ages, define the alive actual cohort

\[
 \nu_{i,h}(t)=E_i\sum_{s<t,\ s\text{ source}}
   a_s1_{\{s<\zeta_n,\ t<\zeta_n\}}
       k_h(t-s)\,\delta_{Z_t},
 \qquad k_h(u)=h^{-1}e^{-u/h},\quad h>0.
 \tag{QOC4}
\]

All claims below are for the actual original continuation after each
source jump. The construction is not a changed postbirth row.

## 2. A nonnegative own deficit and its conditional budget

Choose fixed \(0<\beta<\min(1,\sigma)\) as in OEG and put

\[
       q(x,v)=(1+|x|^2+|v|^2)^{\beta/4}.
\]

Then \(|v\cdot\nabla_xq|\le Cq\), and every stable-upper row obeys

\[
              \int|\delta_w^2q(z)|\,\nu(dw)\le Cq(z).
 \tag{QOC5}
\]

For small marks this follows from the local second-derivative bound
after splitting \(|w|\) at a fixed fraction of \(1+|z|\); for the
remaining marks use \(q(z+(0,w))\le C[q(z)+|w|^{\beta/2}]\).
The powers are integrable because \(\beta/2<\sigma<2\).
These estimates also prove the stopped conditional Lyapunov bound

\[
 E_i[q(Z_{t\wedge\zeta_n})\mid\mathcal F_s]
           \le C_Tq(Z_s),\qquad s<\zeta_n,\ s\le t\le T.
 \tag{QOC6}
\]

OEG12 supplies a deterministic error \(\epsilon_n\to0\), at the
fixed preceding parameters, such that
\(Y_i\ge-C_T\alpha q-\epsilon_n\) globally for its cutoff envelope.
Choose the coefficient \(K_T\) once large enough and set

\[
       U_i=Y_i+K_T\alpha q+\epsilon_n\ge0.
 \tag{QOC7}
\]

From QOC2 and QOC5,

\[
 (T+L_i)U_i+c_0 W_i
  \le d_n(t,z):=C_T\alpha(q(z)+b r^{\kappa_0})+\eta_n .
 \tag{QOC8}
\]

This is a stopped linear weak-generator inequality for the already
chosen law. Its conditional Dynkin form is legitimate. Indeed,
multiply the smooth approximation used by OEG4 by any bounded
nonnegative \(\mathcal F_s\)-measurable factor, apply ordinary
conditional stopped Dynkin, and pass to the limit as there.
At positive age, the conditional continuation still has the additive
core and finitely many potential outer proposals. Hence its phase
occupation ignores exceptional source sets. Uniform endpoint
convergence and Fatou retain the nonnegative curvature. Localizing
first makes all displayed integrals finite. This proves

\[
 \begin{split}
 E_i[1_{\{t<\zeta_n\}}U_i(t,Z_t)
       +c_0\int_s^{t\wedge\zeta_n}W_i(u,Z_u)du
            \mid\mathcal F_s]
 \le U_i(s,Z_s)+
 E_i[\int_s^{t\wedge\zeta_n}d_n(u,Z_u)du\mid\mathcal F_s].
 \end{split}
 \tag{QOC9}
\]

Dropping the nonnegative true exit value only weakens the inequality.
The same statement holds at genuine source stopping times, with their
actual postjump phase.

Let
\[
       D_n=\alpha(1+b r^{\kappa_0})+\epsilon_n+\eta_n+o_n(1),
 \tag{QOC10}
\]
where the nonnegative \(o_n(1)\) collects the precise native endpoint
and exit allowances from OEG14. It may be replaced by a sufficiently
large chosen deterministic sequence tending to zero.
OEG14, QOC6 and compact initial data imply

\[
 \int_0^T E_i[1_{\{t<\zeta_n\}}U_i(t,Z_t)]dt
       +E_i\int_0^{T\wedge\zeta_n}W_i(t,Z_t)dt
                             \le C_TD_n .
 \tag{QOC11}
\]

## 3. Source births have a small postjump deficit

Define the actual cumulative birth deficit

\[
       B_i=E_i\sum_{s\le T,\ s\text{ source}}
                   a_s1_{\{s<\zeta_n\}}U_i(s,Z_s).
\]

Its upper bound uses the nonnegativity of \(U_i\): discard the
postjump validity restriction and replace \(a_s\) by \(a_*\).
Compensation of the fixed independent source channel gives

\[
 B_i\le\kappa a_*\int_0^T E_i\left[
 1_{\{t<\zeta_n\}}\int g(w)U_i(t,X_t,V_t+w)dw\right]dt.
 \tag{QOC12}
\]

Incoming left values may replace the displayed deterministic-time
values without changing this \(dt\) integral.

Evenness, unit mass, and QOC3 yield

\[
 \begin{split}
 \int g(w)U_i(z+(0,w))dw
 &=U_i(z)+\tfrac12\int g(w)\delta_w^2U_i(z)dw\\
 &\le U_i(z)+\tfrac12 C_g W_i(z)+C_{T,g}\alpha q(z).
 \end{split}
 \tag{QOC13}
\]

Here \(\delta^2Y_i=(1-2i)\delta^2F_i\), and the polynomial corrector
is paid by QOC5. This is the extra native source information absent
from a bare old-law fidelity premise. QOC11 therefore proves

\[
                              B_i\le C_{T,g,\kappa,a_*}D_n.
 \tag{QOC14}
\]

There is no age factor in the integrated birth measure.

The source-weighted \(q\) birth moment is uniformly bounded:

\[
 E_i\sum_{s\le T,\ s\text{ source}}
       a_s1_{\{s<\zeta_n\}}q(Z_s)\le C_{T,g,\kappa,a_*}.
 \tag{QOC15}
\]

This follows from compensation, compact support of \(g\), QOC6,
and the initial compact support.

## 4. The actual recent phase deficit has no inverse-age loss

Apply QOC9 after each source birth, multiply by the causal \(a_s\),
then by \(k_h(t-s)\), and integrate over \(t\).
By QOC6, the drift allowance after a source over duration \(u\) is at
most

\[
 C_T\alpha u[q(Z_s)+b r^{\kappa_0}]+\eta_n u.
\]

Tonelli, \(\int_0^\infty k_h=1\), and
\(\int_0^\infty u k_h(u)du=h\) now give

\[
 \boxed{\quad
  \int_0^T\int U_i(t,z)\,\nu_{i,h}(t,dz)dt
                  \le C_{T,g,\kappa,a_*}(1+h)D_n.
       \quad}
 \tag{QOC16}
\]

In particular the constant is uniform for \(0<h\le T\).
Since the clipped own-color error is bounded by \(U_i\),

\[
 \int_0^T\int
      |\operatorname{clip}F_i(t,z)-i|\,\nu_{i,h}(t,dz)dt
                          \le C_{T,g,\kappa,a_*}D_n.
 \tag{QOC17}
\]

Unlike a generic Poisson likelihood estimate, this conclusion
uses the actual postbirth source deficit QOC13 and the native
conditional generator inequality. CBT's calibration of a generic
\(O(\varepsilon/h)\) fidelity transfer does not contradict it.

The same proof works for uniform ages
\(k_h=h^{-1}1_{(0,h)}\), or for any nonnegative probability age
density of mean at most \(h\). No comparison with a coarse velocity
observation is needed for QOC16--17.

Thus a **current own-color** phase bad set
\(\{|\operatorname{clip}F_i-i|>\delta\}\) has cohort mass at most
\(C D_n/\delta\). At fixed \(b,r,h,\delta\), the permitted native
index and then exponent choices can make this \(o(h)\).
This is a statement about this specific envelope observable,
not about an arbitrary affine velocity slab.

## 5. The cohort curvature retains its inverse-age injection

For exponential ages apply the stopped product formula to
\(e^{-u/h}U_i(s+u,Z_{s+u})\) after each source. Both the terminal
and the damping contributions of \(U_i\) are nonnegative.
After multiplication by \(a_s/h\), summation and expectation,

\[
 c_0\int_0^T\int W_i\,d\nu_{i,h}\,dt
       +h^{-1}\int_0^T\int U_i\,d\nu_{i,h}\,dt
 \le h^{-1}B_i+\int_0^T\int d_n\,d\nu_{i,h}\,dt .
 \tag{QOC18}
\]

The source-weighted conditional \(q\) estimate QOC15--6 bounds
the last term by \(C_{T,g,\kappa,a_*}D_n\). Consequently

\[
 \boxed{\quad
  \int_0^T\int W_i\,d\nu_{i,h}\,dt
                 \le C_{T,g,\kappa,a_*}(1+h^{-1})D_n .
       \quad}
 \tag{QOC19}
\]

Uniform ages obey the same bound directly from QOC9 at age \(h\),
dividing the cumulative curvature integral by \(h\). The damping
identity is not asserted for arbitrary age densities.

For comparison with OEG's spatial decoder, even receiving pairing
can be repeated on this cohort. QOC17 pays its own deficit,
QOC19 its absolute curvature, and QOC15--6 its polynomial overshoot.
For the fixed receiving kernel \(J\) of OEG18,

\[
 \int_0^T\int\!\int J(w)
 |\operatorname{clip}F_i(t,x,v+w)-i|dw\,d\nu_{i,h}(t)\,dt
                       \le C(1+h^{-1})D_n.
 \tag{QOC20}
\]

The cohort velocity tail is also uniform for \(h\le T\):
\[
       \int_0^T\nu_{i,h}(t)\{|v|>R\}dt\le C_TR^{-\sigma},
                     \qquad R\ge R_{0,g}.
 \tag{QOC21}
\]
Under Palm insertion the old incoming velocity has OEG13's tail,
the source mark is bounded, and the actual postbirth increment
satisfies the stable-upper maximal tail for its retained future.
Integrating over births and probability ages proves QOC21.
A bounded source weight and the alive restriction only decrease it.

Use exactly OEG's common receiving-ball decoder \(A_{n,b,R}\);
its disjointness is a deterministic consequence of \(H_n\le G_n\)
and the sharp envelope gap \(\Delta_{\alpha,b}\).
The same comparison as OEG19--20 yields

\[
 \sum_i\int_0^T\int |A_{n,b,R}(t,x)-i|\,d\nu_{i,h}(t)dt
 \le C_T\left[
       \frac{R^\sigma(1+h^{-1})D_n}{\Delta_{\alpha,b}}
                       +R^{-\sigma}\right].
 \tag{QOC22}
\]

At each fixed \(b,r,h,R\), first take the native-index limit and
then the small-exponent limit as in OEG. Since
\(\Delta_{\alpha,b}/\alpha\to D_{b,T}\asymp\log b\), the right side is

\[
 C_T\left[
   \frac{R^\sigma(1+h^{-1})(1+b r^{\kappa_0})}{D_{b,T}}
                    +R^{-\sigma}\right].
 \tag{QOC23}
\]

For each fixed positive \(h\), \(r=b^{-a}\) with
\(a>1/\kappa_0\), and optimized \(R\), this tends to zero like
\(C_h(\log b)^{-1/2}\). This conclusion concerns fixed positive-age
cohorts and is independent of QPE's much shorter permitted age.

For \(h=r^B\), however, QOC23 does not improve QPD3:
\((1+h^{-1})/\log b\) diverges.
That inverse-age curvature cost is retained explicitly.

## 6. The exact remaining affine-carrier obligation

QOC17 does supply a velocity-dependent current-color observable
whose error can be made \(o(h)\) in the native \(\alpha\) order.
It does **not** supply QPD5's error
\[
 \beta_r\{(t,x)\in E_r,\ |n(t,x)\cdot v-b(t,x)|\ge\delta_*/2\}.
\]
No inequality identifying this affine slab with the own-color bad
set has been proved.

Indeed receiving flatness at a current-color fiber says that many
different velocities have the same small deficit. A transverse
source mark can stay in that same color. The affine-carrier
argument needs instead a receiving velocity separated from a
normal relation satisfied by the old phase occupation.
These are different mathematical conditions.

The needed next input is therefore concrete: either derive such
an affine relation, with its quantitative \(o(h)\) error, from the
joint native law and a source-paid base geometry; or replace the
affine-carrier escape step by a source/transport identity that uses
QOC17's color observable directly. The phase estimate here removes
a generic fidelity loss for that observable. It does not silently
turn a spatial binary decoder into a velocity hyperplane.

