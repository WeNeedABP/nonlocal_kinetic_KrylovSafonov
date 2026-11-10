# Independent audit: bounded-reference live field and literal source

Date: 2026-11-10 UTC. Auditor: /root/repository_recovery.
Source: notes/bounded_reference_live_field_cross_and_source_payment.md,
exact Git blob ac8cd75cd6697e1f0ecc2d3b5ca778bdd5cd1a46.
Verdict: **NO_GAP_FOUND in the stated live-field interface and
native error-estimate scope.**

The full source and exact BRP source
eac97c5503aef4ae3a4c8e34e9c179c865c9896e were read. The actual
extended field and stopping interfaces were reconstructed against
LFC v2 df1a5eba2e069c9084e513f7fdac5e80701ea37e, independently
audited immediately beforehand. This is a written mathematical
review, not formal verification or a target resolution.

## 1. Same live-field posterior and reference derivative

At each fixed physical/copy age the live success and failure
populations are positive:
\[
 P_1=E[W_h F k_\tau],\qquad P_0=E[W_h(1-F)k_\tau].
\]
The field is the actual stopped clipped F on the extended
natural-law record. It is frozen after the original true exit.
No auxiliary Bernoulli variable is propagated through physical
time. A fixed-age completion is sufficient for the positive-copy
posterior algebra.

The reference is Q=Kcal P, where P=P_0+P_1 and
Kcal=c_0 Id+(1-c_0)K acts by a fixed probability convolution in
each revealed birth fiber. Therefore Q>=c_0P and
Kcal* is an L-infinity contraction. Its composite raw-color
derivatives are precisely
\[
 A_i=\partial_{P_i}\Psi_\eta+
             Kcal^*(\partial_Q\Psi_\eta).
\]
Since a field-only variation changes P_1 and P_0 by opposite
amounts, P and Q do not change. The adjoint reference term
cancels in A_1-A_0, leaving
\[
 D=H_\eta'(u)f(Q/P).
\]
This verifies BLF2. It does not remove Q's physical/output
evolution from the rest of the ledger.

BRP's bounded derivative estimates give
|A_i|<=C eta^(p-1), including when Q/P is arbitrarily large.
There is no implicit two-sided comparison assumption.

## 2. The regularized second derivative and relative score

Write U=u(1-u) and
U_eta=(1-eta)^2U+eta(2-eta)/4. For eta<=1/2,
U_eta is bounded below by a fixed positive multiple of eta.
The exact second derivative is
\[
 -H_\eta''=(1-\eta)^2
 \{p(1-p)U_\eta^{p-2}(1-2u_\eta)^2
                  +2pU_\eta^{p-1}\}.
\]
Multiplication by U and
(1-eta)^2U<=U_eta pay one inverse power in the first term.
The second term is harmless as well. Consequently
\[
 |H_\eta'|\le C\eta^{p-1},\qquad
 U|H_\eta''|\le C\eta^{p-1}.
\]
The improved exponent in BLF4 is correct; using only the
unweighted H_eta'' bound would unnecessarily lose a power of eta.

TBC's relative kernel derivatives imply
|grad P_i|<=C a_tau^(-1)P_i and
|grad u|<=C a_tau^(-1)U. Positivity and fixed convolution give
\[
 |\nabla Q|
 \le c_0|\nabla P|+(1-c_0)K|\nabla P|
 \le C a_\tau^{-1}Q.
\]
Hence |grad log(Q/P)|<=C/a_tau. This proof applies fiberwise
without dividing by the fiber mass. A zero-mass fiber contributes
nothing.

Differentiate D=H_eta'(u)f(r):
\[
 \nabla D=H_\eta''f\,\nabla u+
                  H_\eta' r f'\,\nabla\log r.
\]
Since f and r f' are uniformly bounded on r>=c_0, the preceding
bounds prove
\[
 |D|\le C\eta^{p-1},\qquad
 |\nabla D|\le C\eta^{p-1}/a_\tau.
\]
Combining the derivative bound with the supremum bound, and using
a_tau=tau^(1+1/sigma), gives exactly BLF5:
\[
 |\Delta_{\tau w}D|
 \le C\eta^{p-1}\min(1,|w|/\tau^{1/\sigma}).
\]

## 3. Full-mark square and the actual jump-cross sign

For small marks the natural changed row Q_row is uniformly
bounded. For large marks its COMPLETE integrated rate is uniformly
bounded by DOP/GSR. Thus
\[
 \int Q_{\rm row}(V,w)|\Delta_{\tau w}D|^2\nu(dw)
 \le C\eta^{2p-2}/\tau,\qquad 0<\tau\le1.
\]
Indeed the small-mark integral of
min(1,|w|^2/ell^2) is bounded by C ell^(-sigma),
ell=tau^(1/sigma). The full large-mark rate adds a bounded
quantity, which is also at most C/tau on this range.
No first absolute velocity moment of the original stable measure
is required.

The actual product rule for F times an observed test has the
common-jump term Q_row Delta F times the test's output difference.
It changes the success population by that term and the failure
population by its negative; it leaves uncolored P and Q unchanged.
Pairing with A_1-A_0=D, and then reversing physical time, gives
\[
 -E\int Q_{\rm row}\Delta F\,
                   \Delta_{\tau w}D\,\nu(dw).
\]
This is BLF7. In the Brier case D=1-2u it becomes
+2E int Q_row Delta F Delta u, agreeing with the independently
reconstructed LFC sign.

Delta F is the true receiving increment before the original
exit, including a jump which causes that exit. It is zero
afterward, while the physical phase continues. The drift of
the stopped field is already its ACTUAL natural-law drift.
There is no extra old compensator being relabeled or counted twice.

Use Cauchy--Schwarz on the one nonnegative measure over L, tau,
actual weighted path, copy output and all marks. The first square
factor is the full actual stopped field bracket, bounded by
C D_j for each L under every count-dominated schedule. The second
is bounded by
C eta^(2p-2) int_(tau_f)^L d tau/tau, since Xi_h has unit mass.
Integration over the structural L interval yields
\[
 \int\!\!\int |{\cal C}_{\Psi,F}|
 \le C\eta^{p-1}
             \sqrt{D_j\log(e/\tau_f)}.
\]
This proves BLF8 without consuming any part of the potential's
common-flow supporting-plane defect. It does not estimate a
heterogeneous-row remainder by concavity.

The argument is specific to the natural row's pointwise
integrated tail bound. The note correctly does not substitute a
fast ground state with an unbounded pointwise large-mark rate.

## 4. Actual BV and the full extended source

For the continuous actual field BV measure the derivative is D.
Its supremum bound and the audited NMS work give the total
variation payment
C eta^(p-1) alpha Phi_sigma(alpha)+o_j(1),
with eta fixed before the classical limit. The old true exit
and all changed-law drift terms remain present.

For the source, a field value F contributes
F A_1+(1-F)A_0 at its actual observed phase. Replacing F by I
changes this test by exactly (F-I)D. At a reset birth, the same
statement uses the literal F_post: before exit it is the actual
receiving f(c,X,y), including an exiting receiver; afterward it
is the already frozen stopped field.

After this replacement, the remaining bit source is exactly
BSC's observed recent death minus literal product birth, tested
against the CURRENT bounded A_i. Its colored full variation
norm is at most C h/tau. BSC applies to any bounded tests of
that current output, so no refit to a bit posterior is needed.
The reference source is Kcal applied to the same uncolored
source, already included through the adjoint derivative.
These identities prove BLF10.

The two extended-field deficits have the integrated fixed-h
bounds established in LFC6/DCF. BLF uses them with the legal
L-first order: at a fixed tau, h(tau) is fixed, and c=L-tau
ranges through a subset of [0,T]. Tonelli permits applying the
fixed-h physical-time estimate on that interval before
integrating in tau. It would be invalid to infer an arbitrary
pointwise h(c) diagonal solely from uniform fixed-h integrals;
no such inference is made.

The actual record and F do not depend on the auxiliary h.
The bounded composite derivatives and
E|partial_h W_h|<=2 therefore pay the explicit age derivative.
With h(tau)=epsilon_* tau^M, the integrated Ch/tau and age terms
are C_M eta^(p-1)epsilon_*; the averaged field deficits cost
C eta^(p-1)D_j. This is the complete source/age bound BLF11.

A fixed K has no separate K'-term. The physical/copy evolution
of its population Q=Kcal P is nevertheless distinct and remains
in the main current, exactly as the note states.

## 5. Native diagonal and faces

With the original fixed-alpha, positive-floor classical/true-exit
passage performed first, the displayed additional error is
\[
 C\eta^{p-1}\{
  \epsilon_*+\alpha\Phi_\sigma(\alpha)
                    +\sqrt{\alpha\log(e/\tau_f)}\}.
\]
The C alpha source deficit is absorbed since Phi_sigma>=1.
Any constants multiplying o_j(1) are fixed at that passage.

For tau_f=alpha^beta, eta=alpha^k and epsilon_*=alpha^b,
the conditions
\[
 k<1/[2(1-p)],\qquad b>k(1-p)
\]
make all terms vanish. In particular the cross term has power
alpha^(1/2-k(1-p)) times a square root logarithm. The NMS term
has a strictly larger positive power. The example in BLF13 is
therefore valid.

BRP bounds the potential above by a constant times the pth power
of the live Brier risk plus eta^p. LFC's same-prior risk comparison
and the averaged fine Brier face, followed by concavity/Jensen
in the finite L interval, give
C[(log(1/alpha))^(-p)+alpha^p+alpha^(kp)].
No fiber mass is divided out. The positive coarse Brier face
and BRP's positive lower bound preserve a positive coarse
potential under the original product-birth premises.

Eta remains CONSTANT while differentiating the characteristic.
Its later choice as a function of alpha produces no missing
eta'-term.

## 6. Exact scope

BLF completes the live-field jump cross, actual BV, literal
extended source and explicit source-age payment for BRP's
bounded reference family. These payments are on the same
actual extended natural-law population and its own posterior.

The full heterogeneous physical sender remainder and the
reference population's actual evolution remain separate.
Joint concavity gives the common-flow defect but does not
identify the observed conditional rows. Neither this audit
nor BLF proves an integrable current bound, actual occupation
regularity, a literal Borel normal trace, or the target estimate.

Exact principal sources checked:
- BLF ac8cd75cd6697e1f0ecc2d3b5ca778bdd5cd1a46.
- BRP eac97c5503aef4ae3a4c8e34e9c179c865c9896e.
- LFC v2 df1a5eba2e069c9084e513f7fdac5e80701ea37e and
  matching independent audit 0270b5d8be6a8075dc6d4dfbaed2235b016c2cb0.
- BSC v2 88882729ae4723847f06e644d59d3a4c33dbae9e.
- NMS dd50b8948b8b2512961c1e24f83f2c74c042882b and
  matching audit 7046edaa8e95cac95fa1aa56986cde156482ef55.
- NCJ 224316496e8306991e45c30dd9b261adbc79bb2b,
  DCF 8fcbbfec4c3cc6521ca3dd6c6aede7837c5d5002,
  TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc and
  DOP 998d6c31f1610640cf7a01d08b6c8466d52ad052 retain
  their exact same-law and all-mark scopes.

Written and uploaded through the functioning GitHub connector
while the local executor remains unavailable. No local execution
or numerical test is claimed.
