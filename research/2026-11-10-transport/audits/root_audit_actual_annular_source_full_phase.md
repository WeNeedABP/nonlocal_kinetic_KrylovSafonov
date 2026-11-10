# Independent audit: actual annular source and full phase refit

Date: 2026-11-10 UTC. Auditor: /root.
Source: NAS version 2, notes/actual_annular_jump_source_and_full_phase_refit.md.
Exact source blob: 4f1a24150d2e38d6c73bddc33854e0d3f0b4718b.
Verdict: **NO_GAP_FOUND in the explicitly stated auxiliary scope.**
This is a written mathematical audit, not formal verification or a target resolution.

The original version f94d710216e1a7839702462371cc76e854f4a473 was read
in full. The audit identified an observation-scope ambiguity in its
Taylor argument. Version 2 was reread through its changed section and
fixes that ambiguity: the birth displacement estimate is for physical
phase and record coordinates unchanged at the selected jump, unless a
Taylor estimate for the complete record update is separately supplied.
The original version is retained in versions/.

## 1. Reconstruction of the actual count and source

On the annulus delta<|w|<=2 delta, bounded relative translations of
the fixed Student weight give c delta^(-sigma)<=lambda_delta<=
C delta^(-sigma). Original increment evenness and the log-gradient
bound give Q_odd=O(|w|), uniformly in the incoming state. These
statements do not require an upper bound on the entire transformed
large-mark rate.

The inverse-intensity shot weight satisfies exactly
\[
d(L-1)=-(L-1)dt/h+(h\lambda_{\delta,t})^{-1}dM_\delta.
\]
Its seed is one. The compensator is predictable even when its rate
depends on the path. The bounded annular rate at each fixed delta
makes the displayed martingale square integrable. Isometry gives
\[
E(L_t-1)^2=h^{-2}\int_0^t e^{-2(t-s)/h}
 E(\lambda_{\delta,s}^{-1})ds\le C\delta^\sigma/h.
\]
The same compensation conditional on the immutable initial tag
preserves each tag's mass.

For a smooth phase test F, the selected jump contributes
\[
F_-\Delta L+\Delta L\Delta F
 =(h\lambda_{\delta,t})^{-1}F_{\rm post}.
\]
Thus the exact immigration measure is the ordinary incoming law
followed by its normalized actual annular receiver, B_delta=mu P_delta.
It is not mu itself and is not a product receiver. This verifies the
full equation (partial_t-A*)nu=(B_delta-nu)/h. For path-dependent
rows, the generator pairing stays on the weighted path/row record;
projection uses that weighted population's own conditional row.
No common-generator identification across projected priors is assumed.

## 2. Statistical and copied receiving estimates

Conditional Jensen for the common observation, separately by tag,
bounds the sum of chi-square integrals by E(L-1)^2. Cauchy--Schwarz
then gives the colored full variation norm
\[
\|\nu C-\mu C\|_{\rm col,1}\le C\delta^{\sigma/2}h^{-1/2}.
\]
This part allows any common observation of the record. It is a
bounded-statistics statement and provides no unbounded-work transfer.

The annulus is symmetric. Therefore its even row contributes zero
to the first receiving moment; its odd row gives
\[
|E_\delta w|\le C\delta^2,\qquad E_\delta|w|^2\le4\delta^2.
\]
The first order term in the L1 Taylor expansion of the copy kernel
is multiplied by E_delta w; the second order remainder is bounded
by the second moment. With the source row held at the sender,
\[
\|B_\delta C_\ell-\mu C_\ell\|_{\rm col,1}
 \le C\delta^2(\ell^{-1}+\ell^{-2})
 \le C\delta^2/\ell^2.
\]
No derivative of q is taken. For the scalar ballistic copy,
D_v gives tau D_x and a_tau=tau^(1+1/sigma), hence the stated
effective scale ell=tau^(1/sigma). If the observation reveals
an updated jump history, velocity scores at fixed history alone
would not prove this estimate; version 2 explicitly excludes that
unsupported use.

## 3. Complete source and scales

At the CURRENT copied posterior U, each squared binary loss is
between zero and one. Inserting the ordinary copied law between
the two literal source populations consequently gives
\[
|S|\le h^{-1}\|B_\delta C_\ell-\nu C_\ell\|_{\rm col,1}
 \le C\left(\delta^{\sigma/2}h^{-3/2}
              +\frac{\delta^2}{h\ell^2}\right).
\]
Both birth and death are retained, and U is not refitted between
these two terms.

For h=delta^gamma with 0<gamma<sigma/3, the first exponent is
(sigma-3 gamma)/2>0. At ell>=ell_min and delta=ell_min^K,
the second exponent is K(2-gamma)-2, positive for the stated
choice K(2-gamma)>2. Since sigma<2, the allowable gamma is
less than 2 and this choice exists. Delta and h stay fixed along
each differentiated characteristic, so no moving-band derivative
is suppressed.

## 4. Scope after audit

The result constructs a high-activity source along the unmodified
actual law. It preserves bounded copied risks and pays the entire
auxiliary source at a positive floor. It does not produce broad
velocity overlap: P_delta tends to the identity. It supplies no
small estimate of the original even coefficient covariance, no
native curvature transfer by total variation, and no regularity
theorem for the target. A closing argument must use precisely this
source equation and separately prove its remaining current estimate.

The audit was written and uploaded through the functioning GitHub
connector after the local executor outage. No new local execution,
numerical check, or unavailable file read is claimed.
