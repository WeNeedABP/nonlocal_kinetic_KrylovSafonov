# Full-mark centering of a common information deficit, with its exact source

**Identifier:** ISC26.  **Version:** 2, frozen for independent audit. Version 1 is preserved in the sibling `versions/` directory.
**Date:** 2026-11-17.  **Status:** proved auxiliary sector estimate for an
existing common-row law; not a resolution of the unrestricted target.

## 1. Scope and the point of the calculation

Let \(0<\sigma<2\), let \(\nu(dw)=c_{d,\sigma}|w|^{-d-\sigma}dw\),
and normalize its even generator to have Fourier symbol \(-|\xi|^\sigma\).
An existing conservative kinetic law has \(dX_t=V_tdt\) and an original
increment-even row

\[
 \lambda\le q(t,\omega,w)\le\Lambda,
 \qquad q(t,\omega,-w)=q(t,\omega,w).                 \tag{ISC1}
\]

Here \(\omega\) can be the actual state, or an explicitly retained latent
history.  All measures below use the **same** such law and row.  Let
\(0\le F\le L<\infty\) be an immutable latent label measurable at the
original birth. More generally, one may explicitly assume that the same
common-row martingale problem holds in the filtration enlarged by \(F\).
An arbitrary future random variable frozen as a label does not satisfy
this hypothesis automatically. Weighting the joint law by \(F\), or by
\(F+s\), then preserves its forward common-row equations;
it does not assert that different projected marginals have one common
projected coefficient.

Observe only the spatial variable

\[
 O_{t,\tau}=X_t+\tau V_t+W_\tau.                     \tag{ISC2}
\]

The auxiliary copy is independent of the full latent law.  With its positive
spatial density \(k_\tau\), put

\[
 K_y=k_\tau(y-X_t-\tau V_t),\quad
 m(y)=\mathbb E K_y,\quad n(y)=\mathbb E(FK_y),\quad u=n/m,
\]
\[
 P_\gamma=\int m u^\gamma dy,\quad
 H_\gamma^*=\mathbb E F^\gamma,\quad
 G_\gamma=H_\gamma^*-P_\gamma\ge0,
 \qquad 1<\gamma\le2.                               \tag{ISC3}
\]

In particular \(G_2=\mathbb E(F-u(O))^2\).  For an immutable bit it is
exactly its observed Brier risk.  It is the **full-minus-observed** gap,
not an adjacent-copy-scale gap.

The calculation below integrates the signed mark covariance in the output
variable **before** Young's inequality.  A kernel increment then pays the
infinite small-mark activity.  It gives a retained negative dissipation and
a quadratic original-contrast cost, but leaves the critical clock
\(G_\gamma/\tau\).  It supplies no integrable telescope or native source
sign.

## 2. Original bounded row: statement

Choose \(0<\theta<\lambda\), set \(\beta=\lambda-\theta\) and
\(R=\Lambda-\lambda\).  Let \(S\) be the symmetric stable process with
Lévy measure \(\theta\nu\), and take

\[
 W_\tau=\int_0^\tau r\,dS_r,\qquad
 k_\tau=p_{a(\tau)},\qquad
 a(\tau)=\frac{\theta\tau^{1+\sigma}}{1+\sigma}.
                                                               \tag{ISC4}
\]

Here \(p_a\) is the density of \(e^{aL_0}\).  Write

\[
 \ell_\tau=a(\tau)^{1/\sigma},\qquad
 b_\tau=\ell_\tau/\tau,
 \qquad b_\tau^{-\sigma}=\frac{1+\sigma}{\theta\tau}.
                                                               \tag{ISC5}
\]

For \(D_\gamma(a,b)=a^\gamma-b^\gamma-
\gamma b^{\gamma-1}(a-b)\), define the nonnegative directed dissipation

\[
 \mathcal D_\gamma
 =\int_{\mathbb R^d}\int_{\mathbb R^d}
 m(y)D_\gamma\big(u(y),u(y+\tau w)\big)\,dy\,\nu(dw).
                                                               \tag{ISC6}
\]

The following inequality holds on every positive-age strip, in the
integrated weak sense and hence at almost every diagonal time:

\[
 \boxed{\quad
 (\partial_t-\partial_\tau)P_\gamma
 \le -\frac\beta2\mathcal D_\gamma
 +C_{d,\sigma}\frac{R^2}{\beta\theta\tau}G_\gamma.
 \quad}                                                        \tag{ISC7}
\]

The constant is independent of \(F,L,\gamma\in(1,2]\), and the particular
law.  The coefficients are the original bounded row; there is no full-tail
bound \(Q\le\Lambda\) for the natural ground row.  That distinct case is
proved in Section 7.

## 3. Exact centered square identity

First keep a symmetric finite mark annulus.  Set \(h=\tau w\),
\(\Delta u=u(y+h)-u(y)\), and write

\[
 A(y,w)=\mathbb E[q_w\mid O=y],\qquad
 C_w(y)=m(y)\operatorname{Cov}(F,q_w\mid O=y).
\]

The original physical current of \(P_2\), minus the exact reverse copy,
is

\[
 \mathcal C_2
 =-\int m(A-\theta)|\Delta u|^2,dy\,\nu(dw)
       +2\int C_w\Delta u,dy\,\nu(dw).              \tag{ISC8}
\]

This follows directly from
\(2u\,\partial n-u^2\partial m\), or from
\(\mathbb E\int(q_w-\theta)[2(F-u)\Delta u-(\Delta u)^2]\).
The subtraction of the constant copy changes no covariance.

Let \(a_0=(\lambda+\Lambda)/2\), \(c=a_0-\theta\), and
\(B_w(y)=\mathbb E[(q_w-a_0)K_y]\).  Conditional centering gives

\[
 C_w(y)=\mathbb E[(F-u(y))(q_w-a_0)K_y].
\]

Evenness in \(w\), followed by translation in \(y\), yields

\[
 2\int C_w\Delta u
   =\int C_w\delta_h^2u
   =-\int \Delta C_w\,\Delta u,
\]
\[
 \Delta C_w
 =\mathbb E[(F-u(y))(q_w-a_0)\Delta K_y]
                 -\Delta u\,B_w(y+h).              \tag{ISC9}
\]

The change \((y,w)\mapsto(y+h,-w)\) preserves the mark annulus and
shows
\(\int B_w(y+h)(\Delta u)^2=\int B_w(y)(\Delta u)^2\).
Thus the coefficient part of the square cancels **exactly**, leaving

\[
 \boxed{\quad
 \mathcal C_2=-c\int m|\Delta u|^2
 -\int\Delta u\,
     \mathbb E[(F-u(y))(q_w-a_0)\Delta K_y].\quad}     \tag{ISC10}
\]

The same formula holds on any symmetric mark region and with an even
mark-dependent copy coefficient \(\theta\ell(w)\): replace \(c\) by
\(a_0-\theta\ell(w)\).  The deviation remains \(q_w-a_0\).
No independent absolute square of \(q_w\) has been introduced.

## 4. Paying the full stable measure

The stable density satisfies

\[
 |\nabla k_\tau|\le C\ell_\tau^{-1}k_\tau.
                                                               \tag{ISC11}
\]

Integrating its logarithmic derivative along a displacement of size at
most \(\ell_\tau\) gives, for \(|w|\le b_\tau\),

\[
 |K_{y+\tau w}-K_y|
 \le C\frac{|w|}{b_\tau}K_y.
                                                               \tag{ISC12}
\]

Consequently the last expectation in ISC10 has absolute value at most

\[
 C R\frac{|w|}{b_\tau},
 m(y)\sqrt{\operatorname{Var}(F\mid O=y)}.
\]

Since \(c\ge\beta\), Cauchy--Young and
\(\int_{|w|\le b}|w|^2\nu(dw)=C_{d,\sigma}b^{2-\sigma}\) imply

\[
 \mathcal C_{2,\,|w|\le b_\tau}
 \le-\frac\beta2\mathcal D_{2,\,|w|\le b_\tau}
   +C\frac{R^2}{\beta}b_\tau^{-\sigma}G_2.
                                                               \tag{ISC13}
\]

For \(|w|>b_\tau\), use ISC8 itself.  The elementary covariance bound

\[
 |\operatorname{Cov}(F,q_w\mid O)|^2
       \le\frac{R^2}{4}\operatorname{Var}(F\mid O)
\]

and \(A-\theta\ge\beta\) give

\[
 \mathcal C_{2,\,|w|>b_\tau}
 \le-\frac\beta2\mathcal D_{2,\,|w|>b_\tau}
 +\frac{R^2}{2\beta}\nu(|w|>b_\tau)G_2.             \tag{ISC14}
\]

The tail rate is \(C_{d,\sigma}b_\tau^{-\sigma}\).  Combining ISC13--14
with ISC5 proves ISC7 for \(\gamma=2\).  The integration includes all
physical marks and all receiving tails.

## 5. All relative powers by a positive mixture

For \(1<\gamma<2\), set
\(c_\gamma=\sin(\pi(\gamma-1))/\pi\).  The exact identity

\[
 x^\gamma=c_\gamma\int_0^\infty
                 \frac{x^2}{x+s}s^{\gamma-2}ds       \tag{ISC15}
\]

allows a uniform reduction to the square theorem.  At each \(s>0\),
use the same joint latent row with base measure \((F+s)d\mu\), numerator
measure \(F d\mu\), and immutable base-label \(F/(F+s)\in[0,1]\).
Its observed base is \(m(u+s)\), its posterior is \(u/(u+s)\), and its
full and observed squares are respectively

\[
 \mathbb E\frac{F^2}{F+s},\qquad
 \int m\frac{u^2}{u+s}.
\]

ISC7 is homogeneous in base mass; its constant does not depend on \(s\).
Moreover, with \(h_s(x)=x^2/(x+s)\),

\[
 D_{h_s}(a,b)=\frac{s^2(a-b)^2}{(a+s)(b+s)^2}
 =(a+s)\left|\frac a{a+s}-\frac b{b+s}\right|^2.
                                                               \tag{ISC16}
\]

Positive integration of ISC16 gives exactly the directed dissipation
ISC6, and positive integration of the full-minus-observed square gaps
gives \(G_\gamma\).  This proves ISC7 for every \(1<\gamma<2\), with
the same constant.  Initially take \(F\ge\delta>0\), integrate the
time-integrated inequalities and ISC15, then let \(\delta\downarrow0\)
by dominated convergence for the finite gaps and Fatou for dissipation.

After division by \(\gamma-1\), the limit \(\gamma\downarrow1\)
likewise yields the conditional entropy gap
\(\mathbb E(F\log F)-\int m u\log u\), with directed dissipation
\(a\log(a/b)-a+b\).  The coefficient of the gap does **not** acquire
an additional small factor \(\gamma-1\).

## 6. Diagonal time, full-tail legality, and exact source

For the copy ISC4,

\[
 \partial_\tau k_\tau
  =\frac\theta2\int\delta_{\tau w}^2k_\tau\,\nu(dw).
                                                               \tag{ISC17}
\]

At a fixed terminal horizon \(T\), the path
\(X_t+(T-t)V_t\) has zero transport drift.  This gives the diagonal
equation without separately requiring a velocity first moment.  On
\(\tau\in[\tau_-,\tau_+]\subset(0,\infty)\), the paired generator
of its convolved densities is bounded in \(L^1\): use second kernel
derivatives for small marks and its \(L^1\) mass for large marks.  The
densities are therefore absolutely continuous in diagonal time with
values in \(L^1\).  The perspective \(n^\gamma m^{1-\gamma}\) has bounded
first derivatives on \(0\le n\le Lm\).  Its integrated chain rule follows
by positive denominator regularization and an output cutoff.  Stable
relative first and second derivative bounds justify removing the cutoff.

For \(\sigma\ge1\), an unpaired first increment in ISC8 need not be
absolutely integrable.  It means the symmetric principal value.  The
centered expression ISC10 has two first increments and is absolutely
integrable at small marks.  One can first use symmetric finite annuli
in the weak generator of the **same actual law**, prove ISC9--14 there,
and pass to full marks.  No approximate law is identified with the actual
one, and no mark-dependent coefficient regularity is used.

Since \(H_\gamma^*\) is constant for a conservative immutable label,
along \(t=T-\tau\) the sign is

\[
 \frac d{d\tau}G_\gamma(T-\tau,\tau)
   =(\partial_t-\partial_\tau)P_\gamma.              \tag{ISC18}
\]

Now include an actual common source/reset equation of rate \(h^{-1}\).
Let the incoming observed total and weighted densities be \(b\) and
\(bv\); its full label moment is \(H_\gamma^*(B)\).  For the observed
power the exact physical-time source is

\[
 h^{-1}\left[P_\gamma(B)-P_\gamma(\mu)
                  -\int bD_\gamma(v,u)\right].       \tag{ISC19}
\]

Subtracting it from the full-label-moment source and reversing time gives
the exact additional term in ISC18:

\[
 \boxed{\quad
 h^{-1}\left[G_\gamma(\mu)-G_\gamma(B)
                   -\int bD_\gamma(v,u)\right].\quad} \tag{ISC20}
\]

For an immutable bit and \(\gamma=2\), the last two terms combine to
\(-\mathbb E_B(I-u(O))^2\).  This is the literal incoming risk evaluated
at the **current** predictor.  It has not been replaced by the incoming
law's own risk or assigned a favorable sign.  Genuine initial/coarse
faces and any exit measures remain in their original equations.

ISC19--20 require that both measures really have the stated common source
equations.  For a different pair the unsimplified source is
\(\int[\gamma u^{\gamma-1}S_n+(1-\gamma)u^\gamma S_m]\).
In particular, this note does not impose a deterministic count cap on a
recent-versus-ordinary likelihood or replace its reference population.

## 7. Natural ground row: the full-tail extension

Let \(m_0=d+\sigma\), \(g(v)=c_g\langle v\rangle^{-m_0}\), and let the
existing conservative natural law have row

\[
 Q(v,w)=q(v,w)\frac{g(v+w)}{g(v)}.                    \tag{ISC21}
\]

Use its canonical symmetric-principal-value ground convention.  Equivalently
near zero its generator is the even \(q\)-generator plus the absolutely
convergent correction
\(\int q(g'/g-1)[f(v+w)-f(v)]\nu(dw)\); this includes the natural drift
that would appear with a different compensation convention.

Put \(\ell(w)=\langle w\rangle^{-m_0}\),
\(c_P=2^{-m_0/2}\).  Peetre's inequality gives
\(Q\ge c_P\lambda\ell\).  Fix
\(0<\theta\le c_P\lambda/2\), and use the genuine tempered ballistic
copy with Lévy measure \(\theta\ell(w)\nu(dw)\).  Thus

\[
 Q_e=Q-\theta\ell\ge(c_P\lambda-\theta)\ell>0
 \quad\hbox{on all marks}.                           \tag{ISC22}
\]

The TBC kernel has relative first and second scores at spatial scale
\(a_\tau=\tau^{1+1/\sigma}\), for \(0<\tau\le1\), with constants
depending on fixed \(\theta\).  Its exact reverse-age generator is
\(\theta\ell(w)\nu(dw)\) shifted by \(\tau w\).  In this subsection
the physical mark scale is \(b_\tau=\tau^{1/\sigma}\).

Set \(\beta=\lambda-\theta>0\).  Choose \(r_0\in(0,1]\), depending
only on the displayed structural parameters, sufficiently small.  On
\(|w|\le r_0\), write

\[
 Q_e=(q-\theta\ell)+d,
 \qquad d=q\left(\frac{g(v+w)}{g(v)}-1\right),
 \qquad |d|\le C_{m_0}\Lambda |w|.                   \tag{ISC23}
\]

The even main part is covered by ISC10 with
\(c(w)=a_0-\theta\ell(w)\ge\beta\).  Split its marks at \(b_\tau\)
when this lies below \(r_0\).  The proof of ISC13--14 gives

\[
 \mathcal C_{2,\mathrm{main},\,|w|\le r_0}
 \le-\frac\beta2\mathcal D_{2,\,|w|\le r_0}
   +C(\theta)\frac{R^2}{\beta\tau}G_2.              \tag{ISC24}
\]

If \(b_\tau\ge r_0\), use ISC12 on the whole small region and
\(b_\tau^{-2}r_0^{2-\sigma}\le b_\tau^{-\sigma}=\tau^{-1}\).

For the signed correction \(d\), its exact square current is

\[
 -\int m\mathbb E[d\mid O](\Delta u)^2
  +2\int m\operatorname{Cov}(F,d\mid O)\Delta u.
\]

The first absolute value is at most
\(C\Lambda r_0\mathcal D_{2,\,|w|\le r_0}\).  The covariance square
is at most \(C\Lambda^2|w|^2\operatorname{Var}(F\mid O)\).
Choose \(r_0\) so that the first cost is at most \(\beta\mathcal D_2/8\),
and use Young for another \(\beta\mathcal D_2/8+C G_2\).  The last
constant is finite because \(\int_{|w|\le r_0}|w|^2\nu(dw)<\infty\).

For \(|w|>r_0\), keep the **whole** nonnegative \(Q_e\), rather than
estimating its unbounded coefficient posterior.  The exact current is

\[
 \mathbb E\int_{|w|>r_0}Q_e
          [2(F-u(O))\Delta u(O)-(\Delta u(O))^2]\,\nu(dw).
\]

The elementary inequality \(2ed-d^2\le2e^2-d^2/2\) and

\[
 \sup_v\int_{|w|>r_0}Q(v,w)\nu(dw)\le C_{r_0}
                                                               \tag{ISC25}
\]

give

\[
 \mathcal C_{2,\,|w|>r_0}
 \le2C_{r_0}G_2
 -\frac12\int_{|w|>r_0}\mathbb E[Q_eK_y]
                         |\Delta u|^2,dy\,\nu(dw). \tag{ISC26}
\]

To check ISC25, for large \(|v|\) split at \(|w|=|v|/2\).  In the
first region \(g(v+w)/g(v)\le C\); in the second
\(|w|^{-m_0}\le C\langle v\rangle^{-m_0}\), and
\(\int\langle v+w\rangle^{-m_0}dw<\infty\) because \(m_0>d\).
Bounded \(v\) is immediate.  This proof keeps the complete receiving tail.

Define

\[
 a_*(w)=\frac\beta4\mathbf1_{|w|\le r_0}
 +\frac{c_P\lambda-\theta}{2}\ell(w)
                              \mathbf1_{|w|>r_0},
\quad
 \mathcal D_{\gamma,a_*}
 =\int a_*(w)m(y)D_\gamma(u(y),u(y+\tau w)),dy\,\nu(dw).
                                                               \tag{ISC27}
\]

ISC24--26 prove, first for the square,

\[
 \boxed{\quad
 (\partial_t-\partial_\tau)P_\gamma
 \le-\mathcal D_{\gamma,a_*}
       +\left(C_0+C_1\frac{R^2}{\tau}\right)G_\gamma,
 \qquad 1<\gamma\le2.\quad}                         \tag{ISC28}
\]

Constants depend only on \(d,\sigma,\lambda,\Lambda,\theta\).
For \(\gamma=2\), ISC26 retains the stronger actual-row large-mark
energy before applying its lower bound.  For general \(\gamma\), ISC28
follows from the same positive mixture as Section 5.  One must **not**
silently identify its mixture of actual-row weighted energies with
\(\mathbb E[Q_e\mid O]D_\gamma(u,u')\): reweighting by \(F+s\) changes
that coefficient posterior.  The deterministic lower weight \(a_*\)
in ISC27 avoids this error.

The small correction has two first-order factors, so its full generator
is integrable for every \(\sigma<2\).  ISC25 pays all large marks.  The
positive-age weak chain and exact source formulas ISC18--20 therefore
apply to this natural law as well, with its actual row and actual source.

## 8. Provenance, surviving obstruction, and next question

The following inherited sources are load-bearing or delimit novelty:

* `research/2026-11-14-continuation/notes/exact_stable_velocity_smoothing_and_native_age_derivative.md`,
  blob `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4` (SVS): stable relative
  kernel derivatives and exact full generator.  Its proof supplies ISC11.
* `research/2026-11-10-transport/notes/tempered_ballistic_copy_scores_and_conditional_native_ledger.md`,
  blob `f23d3bc7796fb18dc49b423d1a43ad40fd456cfc` (TBC): genuine tempered
  copy, relative scores, canonical natural law, exact reverse-age binary
  ledger.  **TBC23--24 already give a binary \(C(1+\tau^{-1})G_2\)
  bound.**  That critical-clock regime is not new here.
* The current-window RGC note
  `fourier_common_kernel_posterior_renyi_gap_and_mark_cost.md`, blob
  `5e4bb67488e2cd36187ecfe573ed54564cb0def0`, and independent audit blob
  `fdccaeebd0e70a98341459e8ac8b890ed58dada1`: common-kernel information
  gap and the unpaid finite-channel rate before small-mark centering.
* The exact QPS/QPE/KSE/NFI/QOC sources reconciled in RGC retain the actual
  reference law and source budget.  In particular a Palm count is not a
  deterministic likelihood cap relative to the conservative old law.

The scoped addition is ISC10's centered output-increment sector identity,
its full-mark quadratic-contrast estimate with retained dissipation, the
positive all-power extension, and their literal source/refit assembly.
The natural extension proves the corresponding statement without pretending
that its ground row is bounded or even.

Even for an immutable bit, \(G_2\) is the entire observed risk.  Thus
\(G_2/\tau\) is an unsmall critical clock.  Neither the source in ISC20
nor the gap in ISC7 has become a two-copy-scale derivative.  This note
does not prove an actual spatial density, an occupation \(L^p\) estimate,
native communication, or the target Hölder estimate.  The next useful test
is whether native chronology gives a **smaller** increment-weighted gap
while preserving the same signed current and exact source; generic
adjacent-scale replacement requires its own proof and can fail even for
a common actual row.

Version 2 makes the birth measurability / enlarged-filtration hypothesis
explicit, following the parent review of v1. No identity or estimate was
changed. The earlier bytes are preserved at blob
`7758c0bf70b2484d99ac0278da584509ac0021f6`.
