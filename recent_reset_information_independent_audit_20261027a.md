# Independent audit of the recent-reset information criterion

Date: 2026-10-27. Reviewer: `/root/final_actual_law`.
Verdict: **NO_GAP_FOUND in the identities and conditional implications.**
The O(h) information estimate itself is unproved.

The complete frozen source
`recent_reset_information_criterion_20261027a.md`, 3876 bytes,
blob `54a08af7c79daa0a9ccea61936072350b0934bb3`, was read.

For 0<h<t0 and U in [t0,T], the event of age less than h is exactly
the event of at least one reset in (U-h,U]. A deterministic rate-q
Poisson reset clock gives p_h=1-exp(-qh) at every conditional time U.
Thus the age indicator is independent of U, and the chain rule gives
I(B_h;U,X_U)=I(B_h;X_U|U). The before-first-reset convention creates
no additional initial term in this range.

Writing a=P(B_h=1|Y), p=p_h and m=p/h, the density of the young-age
conditional base law is a/p=f_h/m. Direct substitution yields

    E_h:=int f_h log(f_h/m)dmu=m D(mu_1||mu).

The binary decomposition is
I(B_h;Y)=p D(mu_1||mu)+(1-p)D(mu_0||mu). The second term is nonnegative
and at most -(1-p)log(1-p)<=p, since its density is bounded by
1/(1-p). Hence the especially transparent equivalent inequalities are

    h E_h <= I(B_h;Y) <= h E_h+p_h.

For h sufficiently small, m_h is bounded above and bounded away from
zero by constants depending only on fixed q. These inequalities prove
exactly that bounded E_h is equivalent to I(B_h;Y)=O(p_h)=O(h).
All quantities are finite for fixed h because the conditional densities
are bounded. The convention 0 log0 is sufficient at their zero sets.

Also int f_h log f_h=E_h+m_h log m_h. The last term is bounded for
fixed q and small h, while the negative part of f_h log f_h is at most
1/e pointwise under the probability measure mu. Thus bounded E_h is
equivalent to bounded int f_h log_+ f_h, including when q<1. This
superlinear bound implies uniform integrability, but the candidate does
not assert its converse from arbitrary uniform integrability.

RPT's weak Palm limit restricts to [t0,T] without an extra boundary term:
its limiting time marginal is absolutely continuous, so the two endpoints
are null. The paid UI therefore permits the stated Borel base tests on
that interval, giving full conditional velocity support and PSH projected
absolute continuity under its hypotheses. This remains a fixed-law result.

Finally H(B_h) is O(h log(1/h)), not O(h), so the elementary information
bound loses precisely the stated logarithm. The source explicitly leaves
its removal to an estimate using the retained original stable dynamics.
Neither this identity nor the conditional fixed-law conclusion establishes
changing-law noisy trace, conserved-tag overlap, or the unrestricted target.
