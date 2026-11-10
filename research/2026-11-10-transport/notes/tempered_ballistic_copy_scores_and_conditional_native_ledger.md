# Tempered ballistic copy: uniform scores and a legal Doob current

Date: 2026-11-10 UTC. Author: /root/old_prior_current.
Abbreviation: **TBC**.
Status: auxiliary kernel proof and conditional native ledger; audit requested.

This supplies the copy-kernel obligation left explicit in DOP. It assumes
the actual conservative natural-Doob cohort and its native bounds stated
in Section 4; construction and transfer of that cohort are separate.
The even covariance of the original physical row is still unbounded by an
integrable clock. No target resolution is claimed.

## 1. The exact independent noise

Fix \(0<\sigma<2\), \(m=d+\sigma\), and
\[
 \nu(dw)=|w|^{-d-\sigma}dw,\qquad \ell(w)=\langle w\rangle^{-m}.
\]
Let \(S\) be the symmetric Lévy process with measure
\(A_0\ell(w)\nu(dw)\), where \(A_0>0\) is fixed. Define
\[
 W_\tau=\int_0^\tau r\,dS_r,\qquad
 a_\tau=\tau^{1+1/\sigma},\qquad 0<\tau\le1.
 \tag{TBC1}
\]
This stochastic integral has no drift under symmetric truncation. Its
law has characteristic exponent
\[
 \Psi_\tau(\xi)=A_0\int_0^\tau dr\int
       [1-\cos(r\xi\cdot w)]\ell(w)\nu(dw).
 \tag{TBC2}
\]
In particular its law is not the isotropic stable law of BPS10.

The Lévy density of \(W_\tau/a_\tau\) is
\[
 n_\tau(z)=A_0|z|^{-m}
       \int_0^1 t^\sigma
          \left\langle \frac{\tau^{1/\sigma}z}{t}\right\rangle^{-m}dt.
 \tag{TBC3}
\]
There are positive constants independent of \(\tau\in(0,1]\) with
\[
 c |z|^{-m}\langle z\rangle^{-m}\le n_\tau(z)
           \le C|z|^{-m}.
 \tag{TBC4}
\]
For the lower bound restrict \(t\) to \([1/2,1]\), use
\(\tau^{1/\sigma}\le1\), and compare \(\langle2z\rangle\) to
\(\langle z\rangle\). On \(|z|\ge1\), differentiation of the integrand
also gives, for \(j=1,2\),
\[
 |D^j n_\tau(z)|\le C |z|^{-j}n_\tau(z).
 \tag{TBC5}
\]
Indeed each logarithmic first derivative of
\(\langle\epsilon z/t\rangle^{-m}\) is at most \(m/|z|\), and its
second derivative divided by that factor is at most \(C_m/|z|^2\).
The factor \(|z|^{-m}\) has the same estimates.

## 2. Uniform relative scores after kinetic scaling

**Kernel lemma.** The law of \(W_\tau\) has a positive smooth density
\(k_\tau\), and
\[
 |D k_\tau(y)|\le C a_\tau^{-1}k_\tau(y),\qquad
 |D^2 k_\tau(y)|\le C a_\tau^{-2}k_\tau(y),
 \tag{TBC6}
\]
uniformly in \(0<\tau\le1\). The same bounds hold after convolution
with any finite positive measure, separately for each color.

Here is a direct proof. Choose one positive smooth density
\(g(z)=c_1\langle z\rangle^{-2m}\), with \(c_1\) small enough that
\(g\le n_\tau\) for every \(\tau,z\), using (TBC4). Let \(\chi\) be a
fixed smooth radial cutoff equal to zero on \(|z|\le1\), equal to
one on \(|z|\ge2\), with \(0\le\chi\le1\). Put
\[
 f_\tau=\chi n_\tau+(1-\chi)g,\qquad
 b_\tau=n_\tau-f_\tau=(1-\chi)(n_\tau-g).
 \tag{TBC7}
\]
Both are nonnegative, even Lévy densities. The first has a finite
positive mass \(\lambda_\tau\), uniformly bounded above and below.
Its normalized density \(\rho_\tau=f_\tau/\lambda_\tau\) satisfies
\[
 \rho_\tau(z)\ge c\langle z\rangle^{-2m},\qquad
 |D^j\rho_\tau|\le C\rho_\tau,\quad j=1,2.
 \tag{TBC8}
\]
On the compact transition annulus this follows from (TBC4),(TBC5)
and a uniform positive lower bound; outside it follows directly
from (TBC5). Inside the unit ball it follows from the fixed \(g\).

The remaining density \(b_\tau\) is supported on \(|z|\le2\), is
bounded above by \(C|z|^{-m}\), and satisfies
\(b_\tau(z)\ge c|z|^{-m}\) on one fixed small ball. The last statement
follows by reducing that ball so the bounded \(g\) is at most half
the small-mark lower bound in (TBC4).

Let \(q_\tau\) be the time-one density of this bounded-jump component.
Its characteristic exponent, extended to complex arguments, is
\[
 B_\tau(\zeta)=\int [1-\cos(\zeta\cdot z)]b_\tau(z)\,dz.
\]
The bounded jump support and finite second moment make it entire.
For every fixed real vector \(\eta\),
\[
 \operatorname{Re}B_\tau(\xi+i\eta)
       \ge c|\xi|^\sigma-C_\eta
 \tag{TBC9}
\]
uniformly in \(\tau\). The real-axis lower bound comes from the fixed
small stable ball. The complex correction is bounded by
\(\int(\cosh(\eta\cdot z)-1)b_\tau(z)dz\), which is uniformly finite.

Fourier inversion and contour shift in one coordinate consequently
give, for every fixed derivative order \(j\),
\[
 |D^j q_\tau(y)|\le C_j e^{-c_j|y|}.
 \tag{TBC10}
\]
To spell out the contour step, \(\exp[-B_\tau(\zeta)]\) is entire and,
on every fixed imaginary strip, its polynomial multiples are bounded
by an integrable \(C(1+|\operatorname{Re}\zeta|)^j
e^{-c|\operatorname{Re}\zeta|^\sigma}\). Rectangular contours therefore
have vanishing outer edges. Shift by \(+\eta e_l\) or \(-\eta e_l\)
according to the sign of a coordinate of largest magnitude in \(y\).
This supplies the stated exponential bound with uniform constants.
Bochner's theorem identifies the inverse transform as a probability
density, and all its derivatives exist by the same integrable majorant.

Also \(q_\tau\) puts at least half its mass in one fixed ball:
its uniformly bounded jump second moment gives a uniform variance,
so Chebyshev suffices.

The full scaled density \(\widehat k_\tau\) has the compound-Poisson
expansion
\[
 \widehat k_\tau
 =e^{-\lambda_\tau}q_\tau+
   e^{-\lambda_\tau}\sum_{n\ge1}
       \frac{\lambda_\tau^n}{n!}\,
            q_\tau*\rho_\tau^{*n}.
 \tag{TBC11}
\]
The one-jump term, (TBC8), and the fixed mass ball of \(q_\tau\) imply
\[
 \widehat k_\tau(y)\ge c\langle y\rangle^{-2m}.
 \tag{TBC12}
\]
For each \(n\ge1\), place one or two derivatives on the first
\(\rho_\tau\) factor. Positivity and (TBC8) bound its absolute
derivative by \(Cq_\tau*\rho_\tau^{*n}\), uniformly in \(n\).
The remaining \(n=0\) derivative is bounded by (TBC10), hence by
\(C\widehat k_\tau\) using (TBC12). Summing proves
\(|D^j\widehat k_\tau|\le C\widehat k_\tau\), \(j=1,2\).
Rescaling by \(a_\tau\) proves (TBC6).

The same argument supplies all finite derivative orders on positive
parameter strips, although only the first two relative scores are used
below. No external heat-kernel comparison theorem is invoked.

## 3. Copy derivative and its positive-floor legality

Because \(W_\tau\) is the additive process in (TBC1), its density satisfies
\[
 \partial_\tau k_\tau(y)
 =\frac{A_0}{2}\int
      [k_\tau(y+\tau w)+k_\tau(y-\tau w)-2k_\tau(y)]
                         \ell(w)\nu(dw).
 \tag{TBC13}
\]
One may first prove this by characteristic functions and then pass
to \(L^1\). Indeed (TBC6) gives
\[
 \|\delta_{\tau w}^2 k_\tau\|_1
 \le C\min\{1,|w|^2\tau^{-2/\sigma}\},
\]
whose \(\ell\nu\)-integral is at most \(C/\tau\).
Thus (TBC13) is locally an \(L^1\) derivative at every positive
copy floor.

For a finite colored measure \(\mu\), let \(P_i=\mu_i*k_\tau\) and
\(u=P_1/(P_0+P_1)\). The relative scores imply
\[
 |\nabla u|\le C a_\tau^{-1}u(1-u),\qquad
 |D^2u|\le C a_\tau^{-2}u(1-u).
 \tag{TBC14}
\]
These follow by differentiating the log odds and the logistic map.
The same calculation gives
\(|\nabla\log(u(1-u))|\le C a_\tau^{-1}\).
These estimates ensure all symmetric second-difference and
negative-square terms below are integrable at a positive floor.

## 4. Conditional native inputs for the conservative Doob law

Suppose an actual conservative cohort \(N_c\), \(0\le c\le A\), is
already constructed with immutable bit, observed birth time, and
kinematic transport \(X'=V\). Its velocity generator in symmetric
principal-value form is
\[
 L^h F(v)=\operatorname{P.V.}\int
       [F(v+w)-F(v)]q(t,x,v,w)\frac{h(v+w)}{h(v)}\,\nu(dw),
 \quad h(v)=c_h\langle v\rangle^{-m},
 \tag{TBC15}
\]
where the original \(q\) is increment-even and in \([\lambda,\Lambda]\).
The odd small-mark part in (TBC15) already includes the compensated
drift of this generator; it must not be discarded.

Assume the ordinary native risk is at most \(C D\), the full ordinary
posterior receiving energy integrated in \(c\) is at most \(C D\),
and the SAME actual generator contains a constant-rate product reset
\[
 J_*F=a_*\int r_*(v')F(x,v')\,dv',
 \qquad a_*>0,
 \tag{TBC16}
\]
with positive smooth probability density \(r_*\).
Assume a product birth with this density and the same fixed
per-color spatial mass/moment inputs used in BPS3.
All these are explicit inputs here, not proved by the kernel lemma.

The exact reset/source test then gives
\[
 \int_0^A r(\pi_xN_c)\,dc\le C D.
 \tag{TBC17}
\]
To verify it, condition at the true incoming state, refresh velocity
with \(r_*\), and use the ordinary receiving posterior as a candidate
estimator. Its loss is ordinary incoming risk plus the actual reset
receiving energy divided by the fixed rate \(a_*\). The optimal
risk of the refreshed product measure is the full spatial-marginal
risk. This is the unweighted version of BPS5 with no tail truncation.

Fix \(L\in[L_0,2L_0]\), \(2L_0\le\min(A,1)\), and observe
\[
 O_\tau=X_{L-\tau}+\tau V_{L-\tau}+W_\tau,
 \qquad \mathcal R_L(\tau)=r(N_{L-\tau}\mathcal H_\tau),
 \quad
 \mathcal H_\tau\phi=(k_\tau*\phi)(x+\tau v).
 \tag{TBC18}
\]
The original birth coordinate remains observed. Exactly as in BPS,
pathwise cancellation precedes expectation, and
\[
 \limsup_{\tau\downarrow0}\mathcal R_L(\tau)
        \le r(\pi_xN_L),\qquad
 \int_{L_0}^{2L_0}r(\pi_xN_L)dL\le CD,
 \tag{TBC19}
\]
while the product birth gives a fixed positive coarse floor
\[
 \lim_{\tau\uparrow L}\mathcal R_L(\tau)
       =r(B^h\mathcal H_L)\ge c_0>0.
 \tag{TBC20}
\]
The coarse lower bound already follows from the product velocity
spread in \(X+LV\); independent tempered convolution cannot reduce
the risk. Its positive density gives the same total-variation
endpoint passage used in BPS.

## 5. Exact same-prior current and the paid pieces

Choose the copy coefficient \(A_0\) below the global tempered
comparison constant in DOP2; the unrelated reset rate in (TBC16)
was denoted \(a_*\), and is not that comparison constant.
Let \(P=N_{L-\tau}\mathcal H_\tau\), \(u=P_1/P\), and condition
\[
 Q(V,w)=q(t,X,V,w)\frac{h(V+w)}{h(V)},\qquad
 a=E[Q(V,w)\mid O],\quad c=\operatorname{Cov}(I,Q(V,w)\mid O).
\]
Then
\[
 \boxed{\quad
 \mathcal R_L'(\tau)
 =\int P(do)\int
       \{2c(o,w)[u(o+\tau w)-u(o)]
       -[a(o,w)-A_0\ell(w)]
                |u(o+\tau w)-u(o)|^2\}\nu(dw).
 \quad}
 \tag{TBC21}
\]
There is no additional reaction term: (TBC15) is assumed to be the
conservative Doob generator, with its potential already compensated
in the path change of law.

The proof uses the product rule for \(X_c+(L-c)V_c\), (TBC13), and
the Brier perspective derivative. On positive parameter strips the
even small-mark part is controlled in \(L^1\) by the second kernel
difference. The odd small-mark part is \(O(|w|)\) times a first
difference, hence integrable at zero for every \(\sigma<2\). The
full large-mark physical rate is uniformly bounded as in DOP5.
Thus the combined density derivative is locally \(L^1\), and the
chain rule and symmetric-cutoff passages are justified without
differentiating a coefficient or a propagator.

DOP applies directly to (TBC21): the entire large-mark action and the
odd small-mark covariance cost at most \(C\mathcal R_L\), after
absorbing at most half of its full negative square.

There is a further bounded-cost refinement. At \(|w|\le1\),
\[
 \frac{h(v+w)+h(v-w)}{2h(v)}=1+E_h(v,w),
 \qquad |E_h(v,w)|\le C|w|^2.
 \tag{TBC22}
\]
This uses the bounded relative Hessian of the natural Student and
bounded relative translations over the unit ball. Hence the even
conditional covariance of \(Q\) is
\[
 c^{\rm e}(o,w)
 =\operatorname{Cov}(I,q(t,X,V,w)\mid O=o)
     +\operatorname{Cov}(I,qE_h\mid O=o),
\]
and the second term has absolute value at most
\(C|w|^2u(o)(1-u(o))\). Since the paired posterior second difference
has absolute value at most two, its whole current contributes at
most \(C\mathcal R_L\).

Therefore, with \(N(o,w)\) the exact paired negative quantity from
DOP10 and \(S(o,w)\) its paired half-second difference,
\[
 \boxed{\quad
 \mathcal R_L'(\tau)
 \le C\mathcal R_L(\tau)+
   \int P\int_{|w|\le1}
       \left\{2\operatorname{Cov}(I,q(t,X,V,w)\mid O)S(o,w)
                    -\tfrac12 N(o,w)\right\}\nu(dw).
 \quad}
 \tag{TBC23}
\]
All effects of the natural Doob multiplier in the coefficient
covariance are now paid with a constant clock. The original even
row label under this NEW actual prior remains in (TBC23).

## 6. Exact scope and remaining obligation

The kernel estimates make this a legal same-prior scalar ledger
under Section 4's stated actual-law assumptions. They do not make
the new prior equal to the original law and do not assert that the
conditional original row is independent of the bit.

At the scale \(\rho_\tau=\tau^{1/\sigma}\) in physical velocity
marks, (TBC14) and DOP give only
\[
 \mathcal R_L'(\tau)
        \le C(1+\tau^{-1})\mathcal R_L(\tau).
 \tag{TBC24}
\]
For \(|w|\le\rho_\tau\), the paired curvature is at most
\(C u(1-u)|w|^2/\rho_\tau^2\); the stable integral has size
\(\rho_\tau^{-\sigma}=1/\tau\).
For \(\rho_\tau<|w|\le1\), the bound
\(|\operatorname{Cov}(I,q\mid O)|\le C u(1-u)\) and bounded
posterior increments give the same order. The clock is critical
and not integrable at the fine face.

Thus a sharper estimate is still required for the remaining
original-row covariance in (TBC23), or for that term together with
its retained half-square and a signed potential. NOC would close
(TBC19)--(TBC20) once an integrable linear/Osgood estimate with a
vanishing age-averaged positive error is proved. No such estimate
has been established here.

Exact dependencies:
- DOP, natural_doob_odd_and_tail_scalar_current_payment.md,
  blob 998d6c31f1610640cf7a01d08b6c8466d52ad052.
- BPS, unweighted_ballistic_projection_native_faces_and_scalar_current.md,
  blob d636cb0366a843dbf1820ea8e55afec6abc6eed7, for the explicit
  endpoint and pathwise-cancellation arguments.
- NOC, research/2026-11-09-signed-current/notes/native_characteristic_osgood_closing_criterion.md,
  blob 560e5bbde0ca2be5cb3c47d942c5b3647661ec6f, only for the final
  conditional comparison.
- The actual conservative Doob realization and its native-budget
  transfer are explicit Section 4 premises. Their source/audit must
  be added to any application; they are not certified by this note.

