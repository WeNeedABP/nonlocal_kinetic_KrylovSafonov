# Independent audit: product posterior scores and the pure-recent current

Date: 2026-11-13 UTC. Auditor: /root/native_communication.
Verdict: **NO_GAP_FOUND in the auxiliary physical-current/fine-budget
reduction, with the source gate explicitly open.**

Exact source: RPI version 1,
`research/2026-11-13-continuation/notes/product_posterior_scores_and_actual_pure_recent_current.md`,
blob `c97e547dc218923932421673fae4909986dfd7c8`.

This audit checks all of RPI, including its actual sender row, the complete
posterior refit, the finite-tail debit, the product fine budget, and the
pure-recent source normalization. It does not prove RPI24.

## 1. Exact inputs and population chronology

The relevant exact BSC, CWF, LFB, BRCI, TBC, and GAC passages were
independently inspected in this run, including for the preceding VCF
audit. Their exact hashes are listed in RPI. TGL
`e667ac43b34b61b50d2e313fbb5fff8040d355d8` was additionally read
for its pointwise absolute small-mark sender estimate. Its independent
root audit is `723968ea603e80ce7c9e381fa7f827ec5cfe0ae8`.
This audit uses that specific TGL estimate, not an unproved absolute
comparison of the full natural tail.

The ordinary source is
\(\mathcal B_c=m_c\otimes\eta\), where \(m_c\) is the ordinary
spatial/tag/original-birth marginal. The pure recent law is the seeded
population
\[
 \nu_h(c)=e^{-c/h}\mu_c+
 \int_0^c h^{-1}e^{-u/h}\mathcal B_{c-u}Q^g_{c-u,c}\,du.
\]
The physical continuation is unchanged and includes every later
reset and residual jump. In particular, this is not the last-reset
population obtained by excluding all later resets.

The seed uses \(\mu_0=\mathcal B_0\). The exact phase equation is
\[
 (\partial_c-\mathcal A^*)\nu_h=(\mathcal B_c-\nu_h)/h.
\]
Its factor \(1/h\) is retained throughout RPI. The original birth
coordinate is observed on both sides; the later reset timestamp is
not revealed.

BSC17 compares the two colored *output* measures after the same
ballistic TBC observation:
\[
 \|P-R\|_{\mathrm{col},1}\le Ch/\tau,\qquad h\le\tau.
\]
It is not a comparison of full phase priors, nor of coefficient-weighted
sender measures. RPI does not need either stronger assertion.

## 2. Product posterior relative scores

On each original birth fiber the true product output is
\[
 R_i=m_{c,i}*(\eta_\tau*k_\tau),\qquad
 \eta_\tau(y)=\tau^{-d}\eta(y/\tau).
\]
The fixed Student receiver satisfies
\[
 |D\eta_\tau|\le C\tau^{-1}\eta_\tau,\qquad
 |D^2\eta_\tau|\le C\tau^{-2}\eta_\tau.
\]
Differentiate this factor before convolving. The resulting kernel and
both colored output densities inherit the same relative bounds,
independently of the regularity, mass, or concentration of \(m_{c,i}\).

For \(v=R_1/(R_0+R_1)\), put
\(b=\log R_1-\log R_0\) on a fiber carrying both colors.
The derivative bounds give \(|Db|\le C/\tau\) and
\(|D^2b|\le C/\tau^2\). Since
\(Dv=v(1-v)Db\), differentiating once more proves
\[
 |Dv|\le C\tau^{-1}v(1-v),\qquad
 |D^2v|\le C\tau^{-2}v(1-v).
\]
Moreover \(|D\log(v(1-v))|\le C/\tau\), so the factor
\(v(1-v)\) is uniformly comparable along shifts of length at most
\(\tau\). This proves RPI7. A single-color fiber has constant posterior
and contributes no difficulty. No positive lower bound on each fiber's
color mass is used.

The score scale is \(\tau\), furnished by the actual reset receiver.
It is not the smaller kinetic noise scale
\(\tau^{1+1/\sigma}\).

## 3. A pointwise test bound for arbitrary actual senders

Use exactly
\[
 \rho(z,w)=Q_{\rm nat}(z,w)-(A_0+a_*/2)\ell(w)\ge0.
\]
The FRR/BRCI identification of this row with the retained-half residual
has already been checked separately. Its even small-mark part is
bounded, its odd small-mark part is \(O(|w|)\), and its complete
large-mark rate is bounded uniformly in the sender.

Pair the even part against the product posterior's second difference.
Pair the odd part against its first difference. RPI7 then gives
\[
 |\mathcal L_{\rm sm}^{z}v(y)|
 \le C v(y)(1-v(y))
       \int_{|w|\le1}|w|^2|w|^{-d-\sigma}\,dw
 \le C v(y)(1-v(y)).
\]
The compensated odd action is included in this symmetric-PV calculation.
It has not been set to zero by treating the natural row as even.

For a binary bit \(i\),
\[
 |i-v|v(1-v)\le |i-v|^2.
\]
The complete small-mark test current is
\[
 2(i-v)\mathcal L_{\rm sm}^{z}v
       -\int_{|w|\le1}\rho(z,w)|\Delta_{\tau w}v|^2\,\nu(dw).
\]
Its second term is nonpositive, and the first is bounded above by
\(C|i-v|^2\). This is pointwise in the actual latent sender and
does not require that its distribution be the product prior.

The large-mark term has the exact loss form
\[
 \int_{|w|>1}\rho(z,w)
   \bigl[(i-v(y))^2-(i-v(y+\tau w))^2\bigr]\,\nu(dw).
\]
Dropping only its nonpositive receiving loss and using the uniform
full-tail rate bounds it above by \(C(i-v(y))^2\). Thus, on the
product prior with its own posterior, the retained-half current is
at most \(CB(R)\), as in RPI11.

## 4. The recent-law refit is complete and needs only output variation

Retain the actual recent sender densities. For a test predictor \(g\),
the small-mark current is exactly
\[
 T_{\rm sm}^{\nu_h}(g)
       =\int [2gA_1^{\nu_h}-g^2A^{\nu_h}]\,dy.
\]
TGL gives, on this same prior and row,
\[
 |A_1^{\nu_h}|\le CP_1/\tau,\qquad
 |A^{\nu_h}|\le CP/\tau .
\]
Consequently
\[
 |T_{\rm sm}^{\nu_h}(u)-T_{\rm sm}^{\nu_h}(v)|
       \le {C\over\tau}\int P|u-v|.
\]
There is no coefficient-weighted comparison between \(\nu_h\) and
\(\mathcal B_c\) here. The current's sender density is held fixed
while its predictor is changed.

Writing \(u=P_1/P\), \(v=R_1/R\), the exact relation
\[
 P(u-v)=(P_1-R_1)-v(P-R)
\]
gives \(\int P|u-v|\le2\|P-R\|_{\mathrm{col},1}\).
This linear variation estimate, rather than an unjustified derivative
of a posterior, pays the refit by \(C\delta/\tau\).

Binary least squares also gives
\[
 {\rm Loss}_v(P)=B(P)+\int P(u-v)^2
                \le B(P)+2\delta.
\]
The pointwise test bound in Section 3 therefore controls the recent
small-mark current evaluated at \(v\) by \(C[B(P)+\delta]\).
For the full large tail one must use the recent law's own posterior
\(u\), and its exact receiving-loss debit yields \(CB(P)\).
An absolute full-tail difference is neither needed nor claimed.

Combining these inequalities, \(\delta\le Ch/\tau\), and
\(\tau\le1\), proves
\[
 H(\nu_h(c))\le CB(P)+Ch/\tau^2.
\]
Every physical mark is retained. The half common defect not included in
\(H\) remains favorable in the full ledger.

## 5. The product fine budget and its exact recent range

The product output is the ordinary spatial/tag population plus the
independent displacement \(\tau Y+W_\tau^{\rm copy}\), \(Y\sim\eta\).
For some fixed positive \(\beta\), its \(\beta\)-moment is at most
\(C\tau^\beta\). The ordinary spatial decoder has the original
normalized spatial modulus and integrated \(O(\alpha)\) bit deficit.

The LFB low/high level sets therefore give the same classifier estimate
at \(\tau=e^{-z}\). The bad-level integral is on the ordinary
population at age \(c=L-e^{-z}\). Changing from \(L\) to \(c\)
puts every such interval inside \([L_0/2,2L_0]\). Tonelli and
layer cake bound it by \(C/\alpha\) times the ordinary integrated
spatial deficit. The displacement term is exponentially integrable
in \(z\). This proves RPI16 over the full native logarithmic range.

No temporal modulus is used: the classifier uses the current physical
time in both its incoming point and its observed point. No reset
timestamp is added to the observation.

For finite colored measures the homogeneous binary Brier risk is
1-Lipschitz in colored variation. Indeed the loss of any fixed
predictor lies in \([0,1]\) for each color, so its integrals differ
by at most the colored variation; taking the respective infima
in both directions gives the assertion. Hence, for one fixed
\(h_\alpha=\sqrt\alpha\,\tau_{\min}^2\),
\[
 \int_{z_0}^{Z_\alpha}\int_{L_0}^{2L_0}B(P)\,dL\,dz
 \le C+Ch_\alpha\int_{z_0}^{Z_\alpha}e^z\,dz
 \le C+Ch_\alpha/\tau_{\min}.
\]
The pure-recent range is exactly \([z_0,Z_\alpha]\), as stated.
One must not automatically extend it to the smaller
\(e^{-c_*/\alpha}\) floor when \(h_\alpha\) was selected from a
larger \(\tau_{\min}\). RPI makes this distinction explicitly.

The physical-error comparison is equally direct:
\[
 \int_L\int_{\tau_{\min}}^L
       \mathcal G(\tau){Ch_\alpha\over\tau^2}\,d\tau\,dL
 \le C G(Z_\alpha){h_\alpha\over\tau_{\min}}
 \le C\alpha^{1/4}\tau_{\min}.
\]
The coarse extension of \(\mathcal G\) is bounded as in GAC.
All parameters are fixed before the original classical/exit passage,
including the possibly very small \(h_\alpha\). A residual multiplied
by \(1/h_\alpha\) must be removed in that order. RPI does not claim
a uniform classical convergence rate.

At \(c=0\), the seeded recent population equals the original
product birth exactly. The positive coarse face is unchanged.

## 6. The pure-recent source is still the open term

Reverse physical age in the exact phase equation. The source is
\((P-R)/h\), and the Brier perspective derivative at \(P\) is
\((i-u)^2\). Therefore
\[
 S_h={B(P)-{\rm Loss}_u(R)\over h}.
\]
Since \(v\) is the posterior of \(R\),
\[
 {\rm Loss}_u(R)=B(R)+\int R(u-v)^2.
\]
This proves RPI21, including its favorable negative refit square.
It is an auxiliary source debit; it is not a second debit for a
physical reset already present in \(\rho\).

The direct variation estimate yields only
\[
 |S_h|\le \delta/h\le C/\tau.
\]
In particular the mixture's \(O(h/\tau)\) source bound cannot be
transplanted to pure \(\nu_h\). The missing factor \(1/h\) would
invalidate that inference, and RPI retains it.

Thus the rigorous combined inequality is precisely
\[
 dB(P)\le[CB(P)+Ch_\alpha/\tau^2+S_{h_\alpha}]\,d\tau,
\]
up to the original fixed-parameter approximation terms in their
prescribed passage. A new bound on this same \(S_{h_\alpha}\), with
GAC's reciprocal-divergent amplification and correctly weighted error,
would close the displayed route. No such bound is proved in RPI.

## 7. Outcome

The physical heterogeneous-current difficulty is reduced, for this
specified actual pure-recent family, to an explicit source/transport
term. The product-score estimate and recent refit are valid without
spatial density assumptions or coefficient continuity. Its logarithmic
fine budget and positive coarse face are compatible with the same
constant source age and the full native chronology.

The source gate RPI24 remains an exact mathematical obligation.
The reduction supplies no actual spatial occupation theorem and no
resolution of the repository's original Holder target.
