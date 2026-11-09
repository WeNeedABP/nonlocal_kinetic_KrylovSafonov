# Independent audit of the copy-dependent reset and reaction

Date: 2026-11-09. Auditor: /root/scalar_endpoint.

CANDIDATE: notes/copy_velocity_dependent_reset_selection_and_reaction.md (CDR).
CANDIDATE_VERSION: 50947437f36113963a2c6fecf60a504a1f703db4.
VERDICT: **NO_GAP_FOUND in the stated conservative-law auxiliary identities, fixed-positive-copy comparisons, and iterated double-reset limit.**

This is independent written scrutiny of the displayed formulas and their law interfaces, not formal verification. The result does not control the unrestricted target or remove its copy-information defect.

## 1. Sources and the fixed-amplitude convention

The complete candidate and the following precise supporting notes were read:

- SFC, e408d5a447d86aa2e26fb8b807dcd2c12fbe1967;
- ISS, b9622a2d549f9a27696336b54724d206522d3da1;
- CST, 884c5052649665bcac71244547ff76267aeabbb1;
- RSC, b3e36907824075263398e3104cde262d2a70e309.

The first three were retrieved at the pinned repository base and hash-verified before exact local materialization. RSC was already read for the RTC audit. ISS supplies the stated joint additive kinetic kernel estimates, through its precisely identified primary theorem; this audit checks their application to the joint slices and does not claim a new proof of that external heat-kernel theorem.

The copy amplitude \(A>0\) is fixed throughout CDR. In particular the constant in CDR9--10 retains \(A\). Directly before absorbing fixed constants, the selection estimate has the form
\[
 \sum_i\|H_i\|_1
 \le C A\kappa\bigl[h\ell_\tau^{-1}
             +h^{1+\sigma}\ell_\tau^{-\sigma}\bigr].
 \tag{A1}
\]
The author confirmed this intended convention during this audit. No estimate uniform as \(A\) varies is proved or used.

## 2. The original row and the actual future remain the same

The independent copy and the additional thinning uniforms do not feed back into the original physical law. Revealing that independent copy initially therefore leaves the physical compensator and its martingales unchanged. At fixed \(c\),
\[
 \int K_s(w)a_s(c,w)\,dw=\kappa
\]
holds conditionally on the original prehistory, including the immutable initial tag.

The common finite dominating channel is legitimate. If its rate is
\(\kappa_{\rm dom}=\kappa\|g_0\|_\infty |B_B|\), its seeded age with seed
\(\kappa_{\rm dom}\) dominates every selected age with seed \(\kappa\).
The dominating mark density is a fixed even ball density. After averaging the auxiliary thinning uniforms, this pathwise statement becomes domination by the corresponding conditional mean of the dominating age; linear expected flux bounds follow by positivity. No unaveraged pathwise inequality for an averaged age is needed.

The signed future comparison in Section 4 is an actual-event disintegration. One first conditions after a real jump on its posthistory, applies the conditional focal estimate there, and then disintegrates the physical jump measure over its predictable prehistory and mark. All such retained futures satisfy the same upper stable bound. There is no Markov assumption, no row chosen from a future event, and no replacement of the postjump law by a newly invented forward coefficient.

These points apply equally to the actual TSC law \(Q\) or to any other law meeting CDR's stated hypotheses. They do not identify \(Q\) with the original MRP law \(P\).

## 3. Reconstruction of the copy-selection term

For fixed \(h,t\), compensation bounds the expected supremum in \(c\) of the age and its first two \(c\) derivatives: the factors \(K_s\) cancel, and all mark densities and their derivatives have one fixed compact \(w\) support. Thus the symmetric \(L_c\) pairing is justified by its small-jump Taylor bound and its integrable large-jump tail.

SFC's reflected joint density satisfies
\[
 \partial_\tau k_\tau=c\cdot\nabla_z k_\tau+A L_c k_\tau.
\]
At fixed physical path, differentiating
\(\int k_\tau(y-X_t,c)S_h(t,c)\,dc\) and integrating the translation-invariant symmetric collision operator by parts gives exactly
\[
 \partial_\tau P_i
   =\operatorname{div}_y J_{i,\mathrm{copy}}+H_i,
 \qquad
 H_i=A\,\mathbb E\!\left[
 1_{\{I=i\}}\int k_\tau(y-X_t,c)L_cS_h(t,c)\,dc\right].
 \tag{A2}
\]
There is one factor \(A\), and its sign is positive in the \(\tau\) derivative. In physical time, \(X\) and \(I\) do not jump at a marked birth. Hence
\[
 \partial_tP_i
  =-\operatorname{div}_yJ_{i,\mathrm{phys}}
       +(\kappa p_i-P_i)/h.
\]
Subtracting (A2) proves CDR7 with the total observed velocity \(V+c\) and the sign \(-H_i\).

No \(c\) derivative of a spatial observation test occurs in this pairing. Applying a product rule to \(k_\tau S_h\) and then omitting a carré-du-champ term would be incorrect, but that is not the calculation used in CDR: the exact self-adjoint dual pairing moves the whole \(L_c\) from one factor to the other.

For every \(c\),
\(\mathbb E[1_{\{I=i\}}S_h(t,c)]=\kappa\pi_i\).
The preceding uniform derivative bounds justify applying \(L_c\) under this expectation. Integrating \(H_i\) in \(y\) therefore gives zero. This is an expectation-level cancellation, not a claim that the selection density has zero integral for each individual physical history.

## 4. The signed receiving estimate at fixed copy velocity

Write \(r_\tau(c)=\int k_\tau(z,c)\,dz\). ISS yields
\[
 \|\nabla_z k_\tau(\cdot,c)\|_1
       \le C\ell_\tau^{-1}r_\tau(c),\qquad
 \|D_z^2 k_\tau(\cdot,c)\|_1
       \le C\ell_\tau^{-2}r_\tau(c).
 \tag{A3}
\]
The focal generator proof of CST consequently works for each fixed \(c\), with total mass \(r_\tau(c)\). It gives the conditional true-future error
\[
 C r_\tau(c)u^{1+\sigma}\ell_\tau^{-\sigma}
\]
after a physical source of age \(u\). This application does not require the slice normalized by \(r_\tau(c)\) to have a uniformly shaped conditional velocity distribution; (A3) is the necessary uniform input.

For \(G_{v,c}=L_c\Gamma_{v,c}\), bounded \(C^2\) data and fixed mark support give
\[
 \sup_{v,c}\int|G_{v,c}(w)|\,dw<\infty,\quad
 \int G_{v,c}(w)\,dw=0,\quad
 \int wG_{v,c}(w)\,dw=L_cm(v,c).
\]
After the actual conditional-future step, the first identity pays the focal errors. The second removes the free forecast with zero spatial shift. The remaining free translation costs
\(C u\ell_\tau^{-1}r_\tau(c)\). Integration in \(c\) uses only
\(\int r_\tau=1\), and exponential averaging gives (A1).

Retaining the first spatial derivative yields the stated refinement involving \(L_cm\), with a second-order translation remainder. The rectangle integrals are
\[
 \int_{\tau_0}^H\ell_\tau^{-1}\,d\tau
   \le C\tau_0^{-1/\sigma},\qquad
 \int_{\tau_0}^H\ell_\tau^{-\sigma}\,d\tau
   \le C\tau_0^{-\sigma}.
\]
Thus CDR10 has the correct powers. A fixed positive lower copy horizon already suffices for every limit used in CDR18--20.

## 5. The first-order source response

The source law has bounded mean \(m(V_{s-},c)\), so the same free forecast Taylor expansion gives the first-order displacement
\(-u\,\operatorname{div}_y j_m^i\). There are four explicit errors:

1. the second-order bounded-mark translation, \(u^2\ell^{-2}\);
2. the two actual focal-future comparisons, \(u^{1+\sigma}\ell^{-\sigma}\);
3. replacing \(m(V_s,c)\) by \(m(V_t,c)\), \(u^{1+\beta/\sigma}\ell^{-1}\);
4. translating the spatial gradient from the forecast point to \(X_t\),
   \(u^{1+\beta+\beta/\sigma}\ell^{-1-\beta}\).

For the last two estimates, the original pure-jump upper stable bound and zero symmetric drift imply
\[
 \mathbb E_s\sup_{s\le r\le t}|V_r-V_s|^\beta
       \le C u^{\beta/\sigma},\qquad 0<\beta<\min(1,\sigma).
\]
The focal displacement has \(\beta\)-moment at most
\(Cu^{\beta+\beta/\sigma}\). Interpolating the first two slice derivative estimates in (A3) proves the required gradient-translation bound. The copy coordinate remains fixed in this entire physical-time comparison. Averaging the four errors gives exactly CDR16, and
\[
 h^{-1}\int_0^t u e^{-u/h}\,du
   =h[1-(1+t/h)e^{-t/h}]
\]
is the displayed \(a_h(t)\).

The comparison density
\(\bar P_i=\kappa(p_i-a_h\operatorname{div}j_m^i)\) satisfies
\(\bar P_i\ge\kappa p_i/2\) for \(h\le c_m\ell\), by the pointwise score in ISS. The quadratic perspective expansion around this positive comparison gives
\[
 E(\bar P)-\kappa E
   =\kappa a_h W_m+O(\kappa h^2\ell^{-2}).
\]
Its difference from the actual perspective is bounded by the joint \(L^1\) remainder, since the binary perspective is Lipschitz in its two colored component masses.

The asymmetric old-weighted refit is also controlled. If \(\bar B\) is the comparison posterior, then
\[
 \bar P|B_h-\bar B|
 \le |Q-\bar Q|+|P-\bar P|,
 \qquad \bar P\ge\kappa p/2.
\]
Together with \(|\bar B-b|\le Ch/\ell\), this proves
\(R_h\le Ch^2\ell^{-2}+C\kappa^{-1}\sum_i\|r_i\|_1=o(h)\)
on a fixed positive-copy rectangle. This reconstructs both assertions of CDR17 without an unproved lower bound on the actual selected density independent of \(h\).

## 6. Exact reaction, faces, and the cutoff order

The perspective reaction is
\[
 \int[2B_h(\kappa q-Q)-B_h^2(\kappa p-P)]/h
       =-d_h/h-\kappa R_h/h.
\]
The copy-selection contribution is
\(-\int(2B_hH_1-B_h^2H)\).
These reconstruct CDR12 with both signs intact. Since
\(D e^{-a(t+\tau)}=0\), integration gives exactly CDR13 and all four faces. The initial face vanishes because of the seeded age, not by a boundary convention.

For each fixed \(h>0\), the copy-independent dominating age permits CST's local-moment and output-cutoff construction of the signed currents. Its constants may depend on \(h\); the output cutoff is removed before taking the age limit. The comparison estimates above, not those possibly large moment constants, then control the limit. No killed population or unrecorded exit measure occurs in the candidate.

At each fixed positive-copy rectangle, the three remaining \(d_h\) faces tend to zero, \(R_h/h\to0\), and the integrated selection term tends to zero. Their joint first-order limit is consequently CDR18.

For each fixed \(R,S\), the double-reset mean is bounded and has a paid genuine source rate. At \(\sigma>1\), bounded initial velocity and the full upper stable bound give an integrable physical first moment; the additive copy also has its first moment. The posterior spatial gradient is bounded at fixed positive copy. These facts justify the subsequent \(R,S\to\infty\) removal and \(W_m\to-W\). The order is age first for every fixed source, then the two velocity cutoffs. No uniform positive lower bound on the source rate as those cutoffs grow is required. CDR correctly leaves the corresponding global first-moment passage unpaid for \(\sigma\le1\).

## Disposition

The extra copy-selection term is real and has been retained with its exact coefficient and sign. On the stated iterated limit it is small, but the ordinary positive copy-information current reappears in the affine birth reaction through
\(d_h/(\kappa h)\to W_m\). Resetting both observed velocity components therefore does not yield an upper bound on the ordinary current or a communication contradiction.

The physical RTC decoder cannot automatically be assigned to the copy-selected population, whose marking is already correlated with the copy. No correction to the reviewed CDR bytes is required for the fixed-amplitude conservative-law scope stated here.
