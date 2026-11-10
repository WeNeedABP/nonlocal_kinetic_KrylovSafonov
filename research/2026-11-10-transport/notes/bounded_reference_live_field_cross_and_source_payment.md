# The bounded reference potential has a paid full live-field completion

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **BLF**. Status: exact live-field interface and native
error estimate; independent audit requested.
The heterogeneous physical coefficient current and the reference
population's evolution remain to be estimated.

This extends BRP's field-only BV statement to the actual simultaneous
field/output jumps and the literal extended source. It uses LFC's
own live-field posterior and a fixed convolution reference. No frozen
Bernoulli completion is carried through physical time.

## 1. Exact law, field and reference

Use precisely the natural GSR/BSC law and LFC's original stopped
clipped field F, original true exit, immutable bit I, and extended
record. The physical phase continues after the original exit;
F is frozen there. Every exiting receiving value is retained.

Let W_h be the actual ordinary/recent weight, Xi_h its extended
population, and use the same ballistic observation at c=L-tau:
\[
O=X_c+\tau V_c+W_\tau^{\rm copy},\qquad
P=\Xi_h{\cal H}_\tau,\quad n=E_{\Xi_h}[F_c\mid O]P,\quad u=n/P.
\]

Write P_1=n, P_0=P-n. Fix a probability convolution kernel K in
the spatial output, acting separately in each revealed original
birth-coordinate fiber. It is independent of h and tau. Define

\[
{\cal K}=c_0{\rm Id}+(1-c_0)K,\qquad
Q={\cal K}P,\qquad 0<c_0\le1.
\tag{BLF1}
\]

The symbol c_0 here is the reference domination constant, not
physical age. The parameter c_0 is fixed. Other reference maps
require their own derivative estimates; this note uses convolution.

Choose BRP's fixed p,a,gamma satisfying its concavity threshold
with c=c_0. Hold the color regularizer 0<eta<=1/2 CONSTANT on
the differentiated characteristic. Set

\[
H_\eta(u)=[u_\eta(1-u_\eta)]^p,\quad
u_\eta=(1-\eta)u+\eta/2,\quad
f(r)=1+\gamma-\gamma r^{-a},\quad r=Q/P,
\]
\[
\Psi_\eta=P H_\eta(u)f(r).
\]

All references, posteriors, and coefficients below belong to this
same extended ordinary/recent law.

## 2. The success-minus-failure derivative has a sharper score

The derivative that couples to a change of F alone is

\[
D(o)=\partial_{P_1}\Psi_\eta-\partial_{P_0}\Psi_\eta
       =H_\eta'(u(o))f(r(o)).
\tag{BLF2}
\]

The adjoint reference term is identical in the two color derivatives
and cancels from their difference, since total P is unchanged.

TBC's positive-copy relative scores give

\[
|\nabla P_i|\le C a_\tau^{-1}P_i,\qquad
|\nabla u|\le C a_\tau^{-1}u(1-u),
\quad a_\tau=\tau^{1+1/\sigma}.
\tag{BLF3}
\]

They apply to the live success and failure densities because each
is the positive convolution of a nonnegative population, with
weights F and 1-F. No temporal immutability of a Bernoulli
completion is used.

Convolution and positivity imply
|grad Q|<=C a_tau^(-1)Q, and hence
|grad log(Q/P)|<=C/a_tau. The useful regularized-power bounds are

\[
|H_\eta'|\le C\eta^{p-1},\qquad
U\,|H_\eta''|\le C\eta^{p-1},\quad U=u(1-u).
\tag{BLF4}
\]

For the second, use
U_eta=(1-eta)^2U+eta(2-eta)/4 and
\[
-H_\eta''
=(1-\eta)^2\{p(1-p)U_\eta^{p-2}(1-2u_\eta)^2
                              +2pU_\eta^{p-1}\}.
\]
The inequality (1-eta)^2U<=U_eta pays one inverse power of
U_eta. Its remaining negative exponent is bounded by
C eta^(p-1). Thus the relevant score is sharper than the crude
bound |H_eta''|<=C eta^(p-2).

Since f and rf' are bounded on r>=c_0, BLF2--4 prove

\[
|D|\le C\eta^{p-1},\qquad
|\nabla D|\le C\eta^{p-1}/a_\tau,
\]
\[
|\Delta_{\tau w}D|
\le C\eta^{p-1}\min(1,|w|/\tau^{1/\sigma}).
\tag{BLF5}
\]

These estimates are uniform in the actual prior and its birth
fiber, without a lower mass bound on that fiber.

## 3. Full actual mark energy and the live-field jump cross

The natural physical row has a bounded small-mark coefficient
and a uniformly bounded COMPLETE large-mark rate. Therefore,
at every actual incoming record and every output,

\[
\int Q_{\rm row}(V,w)|\Delta_{\tau w}D|^2\nu(dw)
\le C\eta^{2p-2}/\tau,\qquad 0<\tau\le1.
\tag{BLF6}
\]

Indeed the small-mark integral is bounded by
C int min(1,|w|^2/ell^2)nu=C ell^(-sigma), with
ell=tau^(1/sigma). The full |w|>1 rate adds only a constant.
No large mark is discarded, and no first moment of the original
stable measure is assumed.

The product rule for the actual field and the observed test gives
the additional reverse-physical jump term

\[
{\cal C}_{\Psi,F}
=-E_{\Xi_h,\,{\rm copy}}\int
       Q_{\rm row}(V,w)\Delta F\,\Delta_{\tau w}D\,\nu(dw).
\tag{BLF7}
\]

This has the correct LFC sign: for the Brier perspective
D=1-2u, so BLF7 is +2E Q_row Delta F Delta u. The field
increment is its true stopped receiving increment; it is zero
after the original exit. The q-drift already included in the
actual field BV part is not counted again here.

Let tau_f>0 and average the original horizon
L in [L_0,2L_0]. NCJ/LFC's actual jump bracket, uniformly under
the count-dominated W_(h(tau)), and Cauchy--Schwarz on the full
L,tau,path,output,mark measure give

\[
\boxed{\quad
\int_{L_0}^{2L_0}\int_{\tau_f}^{L}
       |{\cal C}_{\Psi,F}|\,d\tau\,dL
\le C\eta^{p-1}
       \sqrt{D_j(\alpha)\log(e/\tau_f)}.
\quad}
\tag{BLF8}
\]

The first quadratic factor is the actual full stopped field bracket
O(D_j), not an original-law compensator renamed under the new law.
For each L its physical-time integral is bounded by the same
native budget; the prescribed age schedule is harmless by the
pointwise count domination. The second factor follows from
BLF6 and the unit mass of Xi_h, then int_(tau_f)^L d tau/tau.
The original birth masses merely scale the formula linearly.

This payment uses native error and a logarithmic copy-floor loss.
It consumes NONE of the potential's common-flow nonnegative
supporting-plane defect. Its heterogeneous-row counterpart is
still a separate term.

## 4. Actual BV and the literal extended source

The field-only BV pairing uses D(o). Thus NMS and BLF5 give

\[
|{\cal B}_{\Psi,F}|
\le C\eta^{p-1}\alpha\Phi_\sigma(\alpha)+o_j(1)
\tag{BLF9}
\]

after the prescribed fixed-alpha limit, uniformly in the chosen
positive age schedule. This includes the actual changed-field
drift and original true-stop convention.

For the source, let the current composite raw-color derivatives be
\[
A_i(o)=\partial_{P_i}\Psi_\eta
                +{\cal K}^*(\partial_Q\Psi_\eta).
\]
They satisfy |A_i|<=C eta^(p-1) and A_1-A_0=D.
At a source phase a field value F contributes
F A_1+(1-F)A_0. Replacing it by the immutable bit changes that
value by exactly (F-I)D. At the actual reset birth use its
literal receiving field F_post, including exiting receivers.

Consequently the complete reverse extended source is bounded by

\[
\begin{split}
|{\cal S}_{\Psi,F}|
\le C\eta^{p-1}\bigg[
 {h\over\tau}
 +\int|F-I|\,d\boldsymbol\nu_h(c)
 +\int|F_{\rm post}-I|\,d\boldsymbol B_c
 \bigg].
\end{split}
\tag{BLF10}
\]

BSC17 supplies the first term at the SAME bounded test A_i of
the current live-field posterior. The reference source is
Kcal applied to the same uncolored source, so its field-only
difference cancels in D; no different reference source is inserted.

The last two terms are paid after the SAME horizon averaging as
LFC18. In particular h=h(tau) is fixed in the inner L integral.
Tonelli then changes c=L-tau into an interval at that one fixed
source age and uses DCF's uniform fixed-h integrated phase fidelity.
No uniform estimate along an arbitrary varying-h physical diagonal
is inferred from that fixed-h statement.

BSC's E|partial_h W_h|<=2 and the composite derivative bound
also give the age-work payment
C eta^(p-1)int |h'(tau)|d tau. Thus for

\[
h(\tau)=\epsilon_*\tau^M,\qquad M\ge1,\quad
0<\epsilon_*\le1/2,
\]

the total extended source and explicit source-age work, averaged
in L, are at most

\[
C_M\eta^{p-1}[\epsilon_*+D_j(\alpha)].
\tag{BLF11}
\]

## 5. A concrete simultaneous native limit

After fixing alpha, eta, epsilon_*, and the positive copy floor,
perform the original classical/true-exit passage. Combining
BLF8--11 leaves the native error

\[
C_M\eta^{p-1}
 \left[
 \epsilon_*+\alpha\Phi_\sigma(\alpha)
           +\sqrt{\alpha\log(e/\tau_f)}
 \right].
\tag{BLF12}
\]

No coefficient-covariance or reference-generator term is included
in this error.

Take a polynomial floor tau_f=alpha^beta with fixed beta>0,
and choose eta=alpha^k, epsilon_*=alpha^b with

\[
0<k<{1\over2(1-p)},\qquad b>k(1-p).
\tag{BLF13}
\]

Every term in BLF12 tends to zero. For example
k=1/[4(1-p)] and b=1/2 give a leading upper bound
C alpha^(1/4)sqrt(log(e/alpha)), up to the smaller NMS term.

The live-field Brier face differs from the immutable-bit face by
O(alpha), as in LFC9. BRP therefore gives an averaged fine
potential bounded by

\[
C[\log(1/\alpha)^{-p}+\alpha^p+\alpha^{kp}]
\longrightarrow0,
\tag{BLF14}
\]

and its positive coarse face survives. Eta is constant when
differentiating tau, so no eta'-term has been omitted.

## 6. Exact residual and provenance

BLF pays the live-field jump cross, actual BV work, literal
extended source, and explicit source-age derivative for the
bounded reference family. It does not prove that the physical
and reference conditional rows coincide after observation.
The heterogeneous sender remainder of ODP15/BRP remains,
with its common-flow defect retained. The physical/copy
evolution of Q=Kcal P is also part of the exact ledger, even
though a fixed K has no separate explicit K'-term.

The natural-law large-mark bound is used in BLF6. A fast ground
state with an unbounded pointwise tail rate is not silently
substituted; extending that case requires its own averaged
mark-energy estimate.

Exact sources read:
- BRP eac97c5503aef4ae3a4c8e34e9c179c865c9896e, and independent
  audit 2e53881f19054c0486183929a91fc4583939f371.
- LFC v2 df1a5eba2e069c9084e513f7fdac5e80701ea37e.
- BSC v2 88882729ae4723847f06e644d59d3a4c33dbae9e.
- NMS dd50b8948b8b2512961c1e24f83f2c74c042882b and audit
  7046edaa8e95cac95fa1aa56986cde156482ef55.
- NCJ 224316496e8306991e45c30dd9b261adbc79bb2b.
- DCF 8fcbbfec4c3cc6521ca3dd6c6aede7837c5d5002.
- TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc, DOP
  998d6c31f1610640cf7a01d08b6c8466d52ad052, and CBF
  938529b7a5bb5f0cd8a5a514b8c591de0e652fa2.

Written and preserved through the functioning GitHub connector
after the local runtime outage. No local execution is claimed.
