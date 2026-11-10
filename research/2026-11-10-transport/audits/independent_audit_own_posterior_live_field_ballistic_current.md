# Independent audit: own-posterior live-field ballistic current

Date: 2026-11-10 UTC. Auditor: /root/repository_recovery.
Source: notes/own_posterior_live_field_ballistic_current_with_extended_source.md,
version 2, exact Git blob df1a5eba2e069c9084e513f7fdac5e80701ea37e.
Preserved version 1: a09106895a3872e344cc863bb30d827ec45a8009.
Verdict: **NO_GAP_FOUND in the stated native consolidation and
conditional current-reduction scope.**

The exact source was read in full. Its stopping, receiving, current,
perspective, source and square-allocation identities were independently
reconstructed against the exact dependencies below. This is a written
mathematical audit, not formal verification or a solution of the target.

## 1. Extended record and the actual reset source

The physical phase continues on the conservative natural GSR law.
The field F, its exit flag and its true stopping record are extra latent
coordinates. Before the original exit, a reset to y updates F to
f(c,X_c,y), including when that receiver causes the exit. After the exit,
the field remains frozen although the physical velocity continues to
reset. This is exactly the extended receiving map in LFC3.

The phase/tag projection of that receiving law is m_c tensor eta.
The FIELD coordinate generally depends on the receiver; the source
does not replace it by an independent product value. Keeping the product
jump in W_h times the extended test therefore gives
\[
 (\partial_c-\boldsymbol A_c^*)\boldsymbol\Xi_h
       =\boldsymbol B_c-\boldsymbol\nu_h
\]
for each fixed h. The generator is on the full actual record. A
phase-only Markov property is neither used nor inferred.

The postexit interfaces in LFC6 are valid. Under the natural law the
selected count has constant predictable intensity a. Since F is frozen
after zeta, conditional compensation at that stopping time gives
\[
 E[(N_c-N_{c\wedge\zeta})G_c]
 \le aT E[1_{\{\zeta\le T\}}G_\zeta].
\]
The final expectation is at most E G_T for the stopped field, hence
O(D_j). This does not require a supremum-over-stopping-times fidelity
bound or independence of the future physical path.

For the recent population, DCF3 already controls the stopped-count
functional
\[
 E^g\int_0^T A_h^\zeta(c)G_c\,dc\le C hD_j.
\]
The bounded product-start change of law is the one used in DCF.
Each additional postexit source event contributes, after integrating
its exponential kernel and dividing by a h, at most G_zeta/a.
Its expectation is bounded by T E[1_(zeta<=T)G_zeta].
The seed is paid by the ordinary stopped phase fidelity. Thus
the integrated recent stopped-field fidelity is O(D_j), uniformly
in h, exactly as LFC6 needs. No bound on an arbitrary pointwise
h(c) diagonal is obtained from this calculation.

Before exit, the normalized receiving loss is the natural-law
CFL/NLI receiving deficit. After exit it is G_zeta because the
postreset F is frozen. The receiving event which CAUSES exit is
included in the live receiving integral, not counted again as a
postexit event. This proves the last line of LFC6.

CWF/NCJ/NCE work is integrated only until the old exit, with its
actual exiting jump retained. Before that exit the continued count
and stopped count coincide. The pointwise inequality
W_h<=1+N/a therefore gives the drift and actual bracket bounds
for every prescribed positive schedule h(c). Old compensators are
not relabeled as actual transformed ones.

## 2. The own posterior and its legitimate frozen completion

The output population P is uncolored and the success measure n is
the convolution of the CURRENT extended mixture weighted by F.
Since 0<=F<=1, both n and P-n are positive measures after the same
copy. The posterior p=dn/dP consequently has the same relative
positive-copy score bounds as a binary posterior.

One may add, at this fixed age only, a Bernoulli variable Y with
conditional mean F given the full latent record. Then
Cov(Y,Q|O)=Cov(F,Q|O), and its posterior is p. This justifies
the binary conditional covariance inequalities used later.
It does not make Y an immutable physical variable, and the source
does not differentiate it through time.

The correct perspective loss is
\[
 \ell_p(z)=p^2+(1-2p)z,\qquad 0\le\ell_p(z)\le1.
\]
Its expectation at the current posterior is p(1-p), even though
F is not binary. In particular this risk is not silently replaced
by the conditional variance of F.

For the immutable tag posterior U on the same uncolored P,
\[
 |p-U|\le E[|F-I|\mid O],
 \qquad |p(1-p)-U(1-U)|\le |p-U|.
\]
Integration and the count domination prove LFC9. This compares
risks on one current prior; it does not identify their posteriors.

## 3. Independent reconstruction of the cross and BV signs

For a fixed test phi, write K_tau phi for its ballistic convolution.
The success pairing is E[W_h F K_tau phi]. The physical product rule
contains:

1. F times the usual physical action of K_tau phi;
2. K_tau phi times the actual field drift dB^(F,g);
3. the common-jump product
   \[
    \int Q\,\Delta F\,
       [\phi(O+\tau w)-\phi(O)]\,\nu(dw).
   \]

Along c+tau=L, the kinematic flight cancels the explicit focal
derivative before expectation. The remaining copy-minus-physical
phase action gives LFC10 with the current covariance Cov(F,Q|O).

For the homogeneous Brier perspective
Phi(P,n)=n-n^2/P, its derivatives are p^2 with respect to P and
1-2p with respect to n. Reversing the physical time changes the
sign of item 3. Substitution of the success derivative then gives
\[
 -E\int Q\Delta F[(1-2p(O+\tau w))-(1-2p(O))]\nu
 =+2E\int Q\Delta F\Delta_wp\,\nu .
\]
The plus sign and factor two in LFC11 are therefore correct.
The contribution vanishes after the old exit because Delta F=0,
while the phase still has its full physical jumps.

Likewise the physical BV pairing is
E[W_h K_tau(1-2p)dB^(F,g)]. Pushing this signed measure through
c maps to L-c without an orientation sign, as LFC14 explicitly
defines, leaves an EXTERNAL minus sign in the reversed equation.
Thus LFC13 has the correct -d mathcal B_L.

Finally, the reverse source is death minus birth. Pairing it with
the same perspective derivative gives ell_p(F) on the descendant
and ell_p(F_post) on the actual extended receiver, exactly LFC12.

On a positive copy floor, the paired even/odd/tail bounds justify
the phase density action. The field cross is integrable by
Cauchy--Schwarz with the actual full field bracket and finite
copied posterior energy. The physical drift has finite variation.
There are no deterministic population jumps; the field's
predictable BV part is continuous. The continuous BV perspective
chain rule therefore introduces no additional time-jump remainder.
Every actual receiving jump is already in the physical product
and extended source.

For sigma>=1, the linear even mark action must remain symmetrically
paired. The note states this convention; the audit does not infer
absolute convergence of the unpaired linear term.

## 4. Negative-square accounting and changed-row terms

The global natural tempered floor Q>=b_* ell, with A_0<b_*/2,
implies
\[
 Q-A_0\ell\ge Q/2.
\]
At the actual receiving jump,
\[
 2Q\Delta F\Delta p
 \le \tfrac14Q|\Delta p|^2+4Q|\Delta F|^2.
\]
The first term consumes at most one half of the ORIGINAL negative
square, because (1/4)Q<=(1/2)(Q-A_0 ell).
The second term integrates to four times the actual weighted full
jump bracket: the independent copy kernel integrates to one.
Thus its payment is O(D_j), with all mark tails and the original
exiting jump present.

After that allocation at least one half of the original paired
negative quantity N_p remains. DOP's odd covariance bound is
C|w|p(1-p). Applying Young with one QUARTER of the original N_p
pays the odd term by
C|w|^2[p(1-p)]^2; its full small-mark integral is C widehat R.
One quarter of the ORIGINAL square remains for LFC20.

The even natural-weight correction is O(|w|^2) pointwise in the
latent record. The frozen Bernoulli completion gives its covariance
bound C|w|^2p(1-p), and boundedness of the paired posterior
difference pays it by C widehat R without another square allocation.
The complete large-mark covariance is bounded by the uniform
integrated natural tail rate times p(1-p); its remaining negative
square is favorable. These arguments apply to the same live-field
posterior and preserve the full actual row.

Therefore the displayed residual is exactly the original even-q
covariance with F, minus one quarter of the original paired
negative quantity, up to C widehat R and the specified native
work errors. No new reset square is added to the unchanged
physical current.

The BV pairing has coefficient bounded by one, so NCE supplies
its stated O(alpha sqrt(log(e/alpha))) total variation. The later
checked NMS rate can strengthen this bound, but is not required
for the correctness of version 2.

## 5. Literal source payment and horizon averaging

For any current p,
\[
 |\ell_p(F)-\ell_p(I)|\le |F-I|.
\]
BSC's colored TV comparison of the observed recent phase population
with the observed literal product birth applies to the bounded
bit losses at this SAME p. It therefore gives Ch/tau plus the
two actual extended-field deficits in LFC17. No independence of
F_post from the new velocity is needed.

The use of a schedule h(tau) in LFC18 is valid specifically because
the horizon L is averaged first. Reorder its nonnegative double
integral by Tonelli. At each fixed tau,
\[
 L\in[\max(L_0,\tau),2L_0],\qquad
 c=L-\tau\in[\max(L_0-\tau,0),2L_0-\tau].
\]
This is a subset of [0,T] at ONE fixed age h(tau). DCF's uniform
integrated recent bound and the integrated extended birth bound
therefore apply. Integrating over tau in an interval of bounded
length gives C D_j. This does not claim that a uniform fixed-h
integral estimate controls a pointwise varying h(c) without
the displayed reordering.

At fixed c,tau the actual F and its record are independent of
the auxiliary parameter h. The perspective derivative with
respect to h is thus E[(partial_h W_h)ell_p(F)].
The bounded loss and BSC's E|partial_h W_h|<=2 give LFC19.
For h(tau)=epsilon_* tau^M, the literal Ch/tau source term and
2|h'(tau)| integrate to C_M epsilon_*, uniformly in the positive
fine floor. The remaining source deficits retain their L-averaged
meaning. This yields precisely LFC21.

## 6. Native faces, order and remaining obligation

The fine and coarse comparisons use LFC9 on the SAME mixture
prior and the audited BSC/CBF bit faces. At the coarse face,
c=0 and W_h(0)=1 exactly. The underlying product-birth assumptions,
including nontrivial common tag fibers when birth information is
observed, remain required. They are not inferred from aggregate
tag mass.

The fine logarithmic face is within the stated normalized-modulus
range. At fixed alpha all positive copy floors, source parameters
and entropy regularizers are held fixed while the original
classical and exit errors are removed. The final polynomial
floor and vanishing epsilon_* then give the stated native
vanishing errors. No fixed-j derivative norm enters a uniform
constant, and no true exit is replaced by a favorable boundary
value.

The result is an exact own-posterior live-field current with its
additional field, source and age terms paid. It does NOT bound
the remaining covariance-minus-quarter-square by an integrable
clock. Its generic estimate still has the critical
widehat R/tau scale. Frozen completion, native receiving entropy,
and the paid reset source do not remove that obligation. The
unrestricted exact target remains unresolved.

## Exact evidence

- LFC version 2 df1a5eba2e069c9084e513f7fdac5e80701ea37e, read fully.
- DCF 8fcbbfec4c3cc6521ca3dd6c6aede7837c5d5002, reread fully,
  especially its stopped-count estimate and complete recent population.
- DOP 998d6c31f1610640cf7a01d08b6c8466d52ad052, reread fully
  for the tempered floor and exact square allocation.
- BSC version 2 88882729ae4723847f06e644d59d3a4c33dbae9e,
  read fully, including its literal product source and h derivative.
- CWF 41e902b8db9f8a77f6255e2abbb16c97e4156c9e and
  NCJ 224316496e8306991e45c30dd9b261adbc79bb2b, read fully
  for the counted field and actual changed bracket.
- NCE 29007ef3adf3fde811316d60c5235b257d13a6de, previously
  independently reconstructed in this run against audit
  5b58934786cfcdbcda44dfb4c46fe6fb2efd7546.
- TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc and
  GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4,
  with their exact earlier source/audit pairs.
- CPB 9c264371414cff9e6206dfe9c9abb6c36147c00d,
  CFL 78b977763852b4f062973019e640907d09d831bd, and
  NLI ab373839124c55a376b0e9a88ee5009fe2c7dba8 retain
  their stated original classical, true-exit and same-law scopes.

Written and uploaded through the functioning GitHub connector
while the local executor remains unavailable. No unavailable
local file access or numerical experiment is claimed.
