# Product-posterior scores control the actual pure-recent physical current

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: **RPI**.
Status: proved auxiliary current/fine-face reduction using TGL and BSC;
independent audit requested. The exact pure-recent SOURCE current remains
open. No target theorem is claimed.

The full retained-half physical Brier current is bounded by C times risk
on an instantaneous product prior. A very short actual recent population
inherits this bound with a quantitative posterior-refit error. Its fine
face also follows directly from the same observed product comparison.
All postarrival jumps and the true birth/death source are retained.

## 1. The same native source and observations

Use BSC's original natural law, immutable bit I, observed original birth
s, ordinary tagged phase law mu_c, and ordinary spatial marginal m_c.
Its true product reset source is

\[
 {\cal B}_c=m_c\otimes\eta,\qquad
 \eta(v)=c_\eta\langle v\rangle^{-2(d+\sigma)}.
 \tag{RPI1}
\]

The genuine reset rate a is fixed. For one fixed source age h>0, the actual
pure recent law is

\[
 \nu_h(c)=e^{-c/h}\mu_c+
     \int_0^c h^{-1}e^{-u/h}
       {\cal B}_{c-u}Q^g_{c-u,c}\,du ,
 \quad(\partial_c-{\cal A}^*)\nu_h=({\cal B}_c-\nu_h)/h .
 \tag{RPI2}
\]

Every later reset and full physical mark is in the actual continuation
Q^g. The source uses the ordinary m_c, not the spatial marginal of nu_h.
No reset timestamp is added to the observed coordinates.

At c=L-tau observe O=X_c+tau V_c+W_tau^copy, with the original TBC noise.
Let P=nu_h(c) H_tau be the colored recent output and R=B_c H_tau the
colored true product output. Write u=P_1/P, v=R_1/R, and let B(P),B(R)
be their homogeneous binary Brier risks.

The exact source comparison BSC17 is

\[
 \delta_{h,L,\tau}:=\|P-R\|_{\rm col,1}\le C h/\tau,
 \qquad 0<h\le\tau\le1 .
 \tag{RPI3}
\]

The sum norm includes both colors and the revealed original birth fibers.
The estimate includes the seed and the coarse c=0 boundary.

## 2. The product posterior has scale tau, not the smaller kinetic copy scale

Under B_c the reset velocity is independent of X and I on each original
birth fiber. Hence

\[
 R_i=m_{c,i}*K_\tau,\qquad
 K_\tau=\eta_\tau*k_\tau,\quad
 \eta_\tau(y)=\tau^{-d}\eta(y/\tau).
 \tag{RPI4}
\]

The Student relative derivative bounds, differentiated on eta_tau before
convolution, give

\[
 |D K_\tau|\le C\tau^{-1}K_\tau,\qquad
 |D^2K_\tau|\le C\tau^{-2}K_\tau .
 \tag{RPI5}
\]

Thus the product posterior v satisfies

\[
 |D v|\le C\tau^{-1}v(1-v),\qquad
 |D^2v|\le C\tau^{-2}v(1-v).
 \tag{RPI6}
\]

For example apply the logistic identity to log(R_1/R_0): both positive
colored densities inherit RPI5. If a color has zero mass on a birth fiber
the posterior is constant and the claims hold by continuity.

The same relative scores imply local comparability of v(1-v). In
particular, uniformly for |w|<=1,

\[
 |\Delta_{\tau w}v(y)|\le C|w|v(y)(1-v(y)),\quad
 |\delta_{\tau w}^2v(y)|\le C|w|^2v(y)(1-v(y)).
 \tag{RPI7}
\]

Integrate the first and second derivative estimates along the segment,
using |D log(v(1-v))|<=C/tau when both colors are present. No regularity
of m_c, of its conditional color, or of the physical coefficient is used.

## 3. Test the actual full physical row with this product posterior

Let

\[
 \rho(z,w)=Q_{\rm nat}(z,w)-(A_0+a_*/2)\ell(w)>0
 \tag{RPI8}
\]

be exactly the full retained-half residual from BRCI/FRR. The small even
part is bounded, the small odd part is O(|w|), and its complete large-mark
rate is bounded. Define the small-mark operator at an ACTUAL sender z by

\[
 {\cal L}^{z}_{\rm sm}\varphi(y)
 ={\rm PV}\int_{|w|\le1}\rho(z,w)
             [\varphi(y+\tau w)-\varphi(y)]\nu(dw).
\]

Even pairing, its genuine odd part, and RPI7 give

\[
 |{\cal L}^z_{\rm sm}v(y)|\le C v(y)(1-v(y)).
 \tag{RPI9}
\]

The PV is the original symmetric small-mark cutoff; no physical drift is
discarded. For either immutable bit I, the Brier current evaluated at the
test predictor v has small-mark integrand

\[
 2(I-v){\cal L}^z_{\rm sm}v
   -\int_{|w|\le1}\rho(z,w)|\Delta_{\tau w}v|^2\nu(dw).
\]

Because rho>=0 and
|I-v|v(1-v)<=|I-v|^2 for I in {0,1}, its upper bound is C|I-v|^2.
The full large-mark part has the exact squared-loss form

\[
 \int_{|w|>1}\rho(z,w)
   \{|I-v(y)|^2-|I-v(y+\tau w)|^2\}\nu(dw)
 \le C|I-v(y)|^2 .
 \tag{RPI10}
\]

Therefore the complete retained-half current on the TRUE product source,
with its own posterior, satisfies

\[
 \boxed{\qquad H({\cal B}_c)\le C B(R).\qquad}
 \tag{RPI11}
\]

This is valid for arbitrary measurable native q within the stated row
bounds. The coefficient inside the sender expectation may depend on X,V,
the tag through the state, and the physical time. Its covariance has not
been frozen or replaced by an averaged constant row.

## 4. Refit on the actual recent law, with all physical marks retained

RPI9 remains true when tested under nu_h, because it is pointwise in the
actual sender. It gives

\[
 {\cal T}^{\nu_h}_{\rm sm}(v)\le C\,{\rm Loss}_{v}(P).
 \tag{RPI12}
\]

Here the left is a test-predictor current, not the current at u. The exact
small-mark density formula is
T_sm^nu(g)=int[2g A_1^nu-g^2 A^nu], with the same actual sender densities
for every test g. TGL's audited relative generator estimate gives
|A_i^nu|<=C P_i/tau and |A^nu|<=C P/tau. Consequently

\[
 |{\cal T}^{\nu_h}_{\rm sm}(u)
       -{\cal T}^{\nu_h}_{\rm sm}(v)|
 \le {C\over\tau}\int P|u-v|
 \le {C\over\tau}\delta_{h,L,\tau}.
 \tag{RPI13}
\]

The last inequality follows from
P(u-v)=(P_1-R_1)-v(P-R). In particular it accounts for the entire posterior
refit without differentiating it.

Conditional least squares and |u-v|<=1 also give

\[
 {\rm Loss}_v(P)=B(P)+\int P|u-v|^2
                    \le B(P)+C\delta_{h,L,\tau}.
 \tag{RPI14}
\]

For the large marks use the own-posterior version of RPI10 directly:
T_tail^nu(u)<=C B(P). No absolute comparison of tail currents under
different posteriors is asserted. Combining RPI12--14 with RPI3,

\[
 \boxed{\qquad
 H(\nu_h(c))\le C B(P)+C h/\tau^2 ,
 \qquad 0<h\le\tau\le1 .\qquad}
 \tag{RPI15}
\]

This is an ACTUAL pure-recent retained-half current bound. It is not
merely a frozen-prior test: nu_h contains the complete unchanged native
postarrival law, and RPI3 compares its genuine output to its true source.
The additional half common square remains favorable in the exact ledger.

## 5. Product and pure-recent integrated fine budgets

The ordinary spatial law m_c has the original deterministic theta_alpha
and linear spatial fidelity, after the prescribed native classical/exit
passage. Under RPI4 the additional displacement is
tau V_new+W_tau^copy, with V_new~eta independent of the tagged position.
It has the same O(tau) positive moment used by CBF/LFB.

The LFB separated-level classifier and layer cake therefore apply
directly to this ONE ordinary spatial population:

\[
 \int_{z0}^{c_*/\alpha}
   \int_{L0}^{2L0}
       B({\cal B}_{L-e^{-z}}H_{e^{-z}})\,dL\,dz\le C .
 \tag{RPI16}
\]

This proof uses only the original spatial modulus. It uses neither a
temporal modulus nor a modulus of a different Bellman value field.

Fix a deterministic Z_alpha<=c_*/alpha and tau_min=e^{-Z_alpha} BEFORE
the classical/exit passage. Use ONE source age, constant along each whole
characteristic:

\[
 h_\alpha=\sqrt\alpha\,\tau_{\min}^{\,2}.
 \tag{RPI17}
\]

For small alpha, h_alpha<=tau_min and RPI3 applies on the entire interval
tau_min<=tau<=L. Brier risk is 1-Lipschitz in colored total variation:
this follows by comparing the same bounded squared-loss predictor and
then taking each infimum. Thus

\[
 \begin{split}
 \int_{z0}^{Z_\alpha}\int_{L0}^{2L0}B(P_{h_\alpha,L,e^{-z}})\,dL\,dz
 &\le C+C h_\alpha\int_{z0}^{Z_\alpha}e^z dz\\
 &\le C+C h_\alpha/\tau_{\min}\le C .
 \end{split}
 \tag{RPI18}
\]

The pure-recent bound is stated on [z0,Z_alpha], not automatically on the
larger full LFB range once h_alpha has been fixed from Z_alpha.
The product budget RPI16 itself has the full range.

At c=0, nu_h(0)=mu_0=B_0 exactly, so the original positive product-birth
coarse face is unchanged. No source timestamp is revealed and no cohort
is selected after inspecting a trajectory.

Under GAC's usual cap G(Z_alpha)<=alpha^{-1/4}, the amplified physical
error in RPI15 is

\[
 \begin{split}
 \int_{L0}^{2L0}\int_{\tau_{\min}}^L
       G(\log(1/\tau)){C h_\alpha\over\tau^2}d\tau\,dL
 &\le C G(Z_\alpha)h_\alpha/\tau_{\min}\\
 &\le C\alpha^{1/4}\tau_{\min}\longrightarrow0 .
 \end{split}
 \tag{RPI19}
\]

All constants in RPI15--19 are independent of h_alpha. An inverse-h
constant in an unremoved classical error is not suppressed; that error
is removed only after fixing alpha, h_alpha and the positive floor.
Because h_alpha is constant along the characteristic, there is no
additional source-age derivative term.

## 6. The exact remaining SOURCE gate

The pure recent phase equation is RPI2, with source divided by h.
The immutable-bit Brier ledger in reverse age is therefore

\[
 dB(P)=T_{\rm full}(\nu_h)\,d\tau+S_h\,d\tau,
 \quad
 S_h={B(P)-{\rm Loss}_{u}(R)\over h}.
 \tag{RPI20}
\]

Here T_full=H(nu_h)-D_common/2. The complete source has both birth and
death. It has the exact decomposition

\[
 \boxed{\qquad
 S_h={B(P)-B(R)-\int R|u-v|^2\over h}.
 \qquad}
 \tag{RPI21}
\]

The refit term has a favorable negative sign. It is retained; it is not
added a second time as a physical reset square.

The direct BSC comparison only gives

\[
 |S_h|\le\delta_{h,L,\tau}/h\le C/\tau.
 \tag{RPI22}
\]

It does not give a risk-sized logarithmic clock. Nor is the favorable
refit automatically large enough to cancel B(P)-B(R). Small h cannot be
used to claim that S_h vanishes: its numerator also has a first-order
age contribution.

Combining the proved physical bound with the exact source,

\[
 dB(P)\le[C B(P)+C h_\alpha/\tau^2+S_{h_\alpha}]\,d\tau .
 \tag{RPI23}
\]

Thus a new SAME-pure-recent bound

\[
 S_{h_\alpha,L}d\tau
 \le[A_{\alpha,L}+\Gamma(\tau)]B(P)d\tau+de_{\alpha,L}
 \tag{RPI24}
\]

with GAC's tight A clocks, reciprocal-divergent amplification, and
vanishing location-weighted error would close the contradiction using
RPI18--19 and the unchanged coarse face. RPI24 is OPEN. The current
bound proved here does not pay it.

The reduction isolates a source/transport question with an explicit
favorable posterior-refit square. It does not identify the present
source with a spatial-only source, and it does not reuse the mixture's
O(h/tau) source bound without its missing prefactor: for pure nu_h that
prefactor is exactly 1/h in RPI20.

## Exact sources and continuation

- TGL, this run:
  notes/tempered_generator_bound_and_native_live_to_bit_current_transfer.md,
  e667ac43b34b61b50d2e313fbb5fff8040d355d8;
  root audit 723968ea603e80ce7c9e381fa7f827ec5cfe0ae8,
  NO_GAP_FOUND in its stated relative-generator/native-transfer scope.
- BSC, original:
  ballistic_recent_source_cancellation_and_full_mixture_current.md,
  88882729ae4723847f06e644d59d3a4c33dbae9e.
  Its exact source representation and observed TV comparison are used,
  while the distinct pure-recent source normalization is displayed here.
- LFB: c70dd6a3dca90da8b3718f11048982872a779bbe.
- CWF: 41e902b8db9f8a77f6255e2abbb16c97e4156c9e.
- BRCI: f2cdcb0798bb547a06b8761f67ddaaaa61b6386a.
- TBC: f23d3bc7796fb18dc49b423d1a43ad40fd456cfc.
- GAC: 369338011ea2f0a62edd4920776cbb9245f73264.
  These originals are under research/2026-11-10-transport/notes/ in
  initial main 0694a20196ec0978d1de913310c95913aa6f8861.

Prior-art scope checked: SCF f7a6b462c9564c8b0380d8ed564c6c55aae382d7
concerns a spatial-only copied source with an unpaid common mean-velocity
term; HST 4f6bd2a92baa18b9baa033985f7d40865440438a concerns a high-rate
actual-law/descendant comparison, not comparison with the literal product
source; DCF 8fcbbfec4c3cc6521ca3dd6c6aede7837c5d5002 proves uniform recent
PHASE fidelity, not the present scalar product-output fine estimate.
None is silently inserted as a new source-current bound.

The next executable mathematical action is to test RPI21 against the
SAME native field/decoder and the actual product-receiver work, retaining
its first-order age contribution and negative refit square. A bound for
a different Bellman law or a different observation is not substituted.
