# Independent audit of the conditional-row covariance ballistic current

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Verdict: **NO_GAP_FOUND**, within the stated positive-cutoff scope.

Exact source audited:
research/2026-11-13-continuation/notes/conditional_physical_row_covariance_in_ballistic_bayes_current.md,
PRC v1, blob bcc24c5be9d723a0ef1df376fb913221e30739fc.

I fetched and read the complete source, reconstructed the cutoff algebra
without assuming its conclusion, and checked the product-source consequence
against the complete PDS v1 source 410a970f3391132aad08d2e9c3828f49203097c6.
I also read the relevant complete-current convention in BTR-H v1
45286c29866f9e90c407c830de4563570dc5a5e6, in addition to the previously
read JBP/BTR sources. This audit does not independently re-audit KEC;
PRC's main inequality does not use that countertest.

## 1. Integrability and conditioning are on the stated measure

At ell>0 the original truncated Levy measure is finite. After multiplication
by dN=G(v)dM d(auxiliary), the receiving denominator cancels:
G(v)Q_G(v,w)=q(v,w)G(v+w). Since q and G are bounded and 0<=u<=1,
the full original action, the truncated small square and the entire large
receiving loss are integrable against every finite M. No velocity density
or moment of M is needed for this cutoff statement.

Conditioning is with respect to this same finite measure N and its
pushforward p. Scaling N by a fixed positive constant does not affect
the posterior or conditional row. For a jointly measurable conditional
version, evenness can be enforced by symmetrizing in w; it holds
p times nu almost everywhere, which suffices on every annulus.

For c=E[(I-u)q|O], binary conditioning gives exactly
\[
 c=u(1-u)(q_1-q_0).
\]
Both color-conditioned coefficients lie in [lambda_0,Lambda_0].
Thus PRC7 follows, including the zero-risk fibers. No claim of
conditional independence is hidden in this step.

## 2. Exact small product rule and the two ground errors

On the positive symmetric annulus, expand the original receiving loss.
The identity is
\[
 -G^{-1}L_q(G r^2)
 =2rL_{Q_G}\widehat u-\Gamma_{Q_G}u-\mathcal V_G r^2 .
\]
The algebra is finite and requires no posterior derivative. Pairing the
original even q in the ground potential, and using the first and second
bounded logarithmic derivatives of G, gives
|V_G^(ell,sm)|<=C int_(|w|<=1)|w|^2 nu(dw)<=C.
This constant is uniform in ell and epsilon.

Factor Q_G=q H(1+b), where H=h(F+tau w)/h(F) is a function of the
OBSERVATION and w, whereas b=g_0(v+w)/g_0(v)-1 may depend on the hidden v.
For |w|<=1, q,H,1+b have structural positive lower/upper bounds and
|b|+|H-1|<=C|w|.

For the first error, Cauchy--Schwarz can be written with the exact
small-square weight:
\[
 \left|2r\int qH b\,\Delta u\,d\nu\right|
 \le \varepsilon_1\Gamma_{G,\ell}^{sm}u
       +C_{\varepsilon_1}r^2
          \int qH\,{b^2\over1+b}\,d\nu .
\]
The final integral is uniformly bounded by the truncated second moment.
With epsilon_1=1/4, integration yields PRC11.

For the remaining qH term, H and Delta u are observation-measurable.
Conditioning therefore gives exactly 2 int p int c H Delta u.
For its H-1 part, set a(O,w)=E[Q_G|O], so a>=c_0 on the small annulus.
Cauchy--Schwarz with a|Delta u|^2 gives another quarter of the SAME
small square, while
\[
 \int p\int {c^2(H-1)^2\over a}\,d\nu
 \le C\int u(1-u)\,dp=C R .
\]
This verifies the second error estimate including its risk, rather
than total-mass, dependence.

Finally, c is even and the annulus symmetric:
\[
 2\int c(w)[u(O+A_\tau w)-u(O)]\,d\nu
 =\int c(w)\delta^2_{A_\tau w}u(O)\,d\nu.
\]
This is exactly S_ell, with coefficient and sign as stated. The two
quarter-square payments leave the negative one-half square in PRC9.

## 3. Complete large receiving marks

For every |w|>1, the original expression gives
\[
 -G^{-1}L_q^{lg}(G r^2)
 =\lambda_{q,lg}r^2-\mathcal R_G^{lg}.
\]
The rate here is ORIGINAL and uniformly bounded. The receiving loss is
the literal full Q_G-weighted loss at O+A_tau w. It is not replaced by
an increment or by a sender target. No bound on the full outgoing
Q_G rate is used or needed. Combining this with Section 2 proves
the complete uniform PRC9 inequality.

## 4. Consequences and limits

If the color-conditioned q values agree, c=0 and S_ell=0 exactly.
A coefficient depending only on physical time and w is one sufficient
case. This is a statement about the frozen physical current; it does
not itself remove any transport, source or endpoint term of a complete
evolving problem.

For the literal product-source posterior in PDS, the first two relative
physical-direction derivatives follow by integration by parts onto the
known eta_a(v)g(v). PDS also gives bounded color log scores along the
physical shift. Consequently on |w|<=1 the risk at intermediate points
of that shift is comparable to u(O)(1-u(O)), and the integral form of
Taylor's theorem gives
\[
 |\delta^2_{A_\tau w}u(O)|
       \le C|w|^2u(O)(1-u(O)).
\]
Together with |c|<=C u(1-u), this bounds |S_ell| by C R, uniformly
in ell. This independently validates PRC's product-source consequence.
It does not extend the source score to a genuinely evolved law.

The source carefully restricts the primary theorem to ell>0, with constants
uniform in ell. With c nonzero, S_ell is a signed infinite-activity
quantity as ell decreases. The audit does not infer an independent
PV limit, a derivative bound for a general posterior, or an interchange
of signed infinite integrals. For c=0, the negative square can pass
monotonically when the complete original current has separately been
defined, exactly as the source states.

## 5. Remaining mathematical obligation

PRC has isolated an explicit actual conditional coefficient/color
covariance multiplying the physical symmetric second difference of the
posterior. Evenness provides the pairing, and the ground-score terms
are paid by the retained square. Neither fact signs or estimates the
remaining S_ell on the native continued populations.

A valid continuation must bound that SAME covariance/current, preserving
the complete physical forms and any source terms, or supply sufficient
same-law score regularity with a justified cutoff passage. Replacing q
by its uncolored conditional average would delete precisely the open
term. No material gap was found in the frozen-cutoff result.
