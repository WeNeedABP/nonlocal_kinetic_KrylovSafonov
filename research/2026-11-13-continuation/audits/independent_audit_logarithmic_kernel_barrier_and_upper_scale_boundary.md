# Independent audit of the logarithmic kernel barrier and scale boundary

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Verdict: **NO_GAP_FOUND**, within the precise auxiliary scope below.

Exact source audited:
- LKB version 2, blob **370bddce4075afc00690479bd4b027b43a1d878c**,
  intended path
  research/2026-11-13-continuation/notes/logarithmic_kernel_barrier_and_upper_scale_boundary.md.

This audit certifies the one-sided full-row kernel bound, its convolution
and ordinary-parent Brier application, the complete moving-scale ledger,
and the stated native fine/coarse faces. It does NOT certify a bound for
the positive upper-scale loss, an actual-recent-law transfer, or the
original Hölder theorem.

## 1. Exact inputs reconstructed

I read the complete LKB v2 source, independently recomputed its formulas,
and checked the relevant exact original conventions against:
- TBC, f23d3bc7796fb18dc49b423d1a43ad40fd456cfc;
- GSR, 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4;
- the previously audited NLA v2 interface,
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9;
- LFB v2, c70dd6a3dca90da8b3718f11048982872a779bbe.

In particular the natural row is the ordinary PARENT row
\(Q(t,X,V,w)=q(t,X,V,w)g(V+w)/g(V)\), with the Student ground state,
not the subexponential SPC ground. GSR7 supplies the uniformly bounded
full large-mark rate used by LKB. Its bounded odd small-mark drift is
part of the symmetric-PV row and is not removed.

RMC is not an input to the new instantaneous-source estimate and was
not silently used to transfer its posterior or its current.

## 2. Normalization, kernel comparisons, and derivatives

The exact endpoints obey
\[
 a=A\tau^{1+1/\sigma},\quad
 b=A\tau\tau_*^{1/\sigma},\quad
 b/a=e^{Z/\sigma},\quad Z=\log(\tau_*/\tau)\ge1.
\]
Thus \((\sigma/Z)\int_a^b ds/s=1\): H is a probability density.

For \(|y|\le a\), integrating \(s^{-d-1}\) gives
\(H\asymp Z^{-1}a^{-d}\).
The factor \(1-(a/b)^d\) is uniformly bounded below because \(Z\ge1\).
For \(a\le r=|y|\le b\), the substitution \(u=r/s\) yields
\(Z^{-1}r^{-d}\) times an integral uniformly bounded above and below.
At either endpoint one still has a fixed interval on one side of
\(u=1\), since the logarithmic integration length is at least \(1/\sigma\).
For \(r\ge b\), the integral of \(s^{2m-d-1}\) gives precisely
\(Z^{-1}b^{2m-d}r^{-2m}\).
These comparisons are independent of A.

For each individual Student kernel,
\[
 |D^j\Gamma_s(y)|\le C(s+|y|)^{-j}\Gamma_s(y),\quad j=1,2.
\]
Since \(s\ge a\), integrating proves LKB3. Integrating the resulting
logarithmic derivative along a ball of radius
\((a\vee|y|)/8\) gives the local comparability used in the Taylor estimate.
The logarithmic mass lower bound LKB4 follows by integrating
\(Z^{-1}|z|^{-d}\) over \(a\le|z|\le r/4\); its additive constant records
the omitted core and the factor 4.

## 3. Every mark regime in the one-sided physical bound

Write \(s=a\vee r\) and
\(q_*=\min(1,s/(8\tau))\); this \(q_*\) is the proof's mark cutoff,
not the physical coefficient row.

On \(|w|\le q_*\), the translation stays in the local comparison ball.
Pairing the EVEN residual row gives
\[
 -C H(y)(\tau/s)^2q_*^{2-\sigma}.
\]
The ODD residual is \(O(|w|)\), and its first difference gives
\[
 -C H(y)(\tau/s)q_*^{2-\sigma}.
\]
This second term is exactly the real canonical-drift contribution.
For \(s\le8\tau\), it is
\(C H(\tau/s)^{\sigma-1}\), bounded by
\(C H[1+(\tau/s)^\sigma]\), including \(0<\sigma<1\).
For \(s\ge8\tau\), both local terms are \(O(H)\).

On \(q_*<|w|\le1\), nonnegativity of the row permits retaining
nonnegative receiving values and bounding only the outgoing loss by
\(C H[1+(\tau/s)^\sigma]\).
The full \(|w|>1\) outgoing loss is \(O(H)\), while its entire receiving
part stays nonnegative. No tail first moment is used.

If \(r\ge\tau/2\), then \(s\ge\tau/2\), and the preliminary bound is
already \(-CH\).
In the only nontrivial annulus
\[
 R a\le r\le\tau/2,\qquad R\ge8,
\]
one has \(s=r\) and \(q_*=r/(8\tau)\).
The selected incoming marks \(|y-\tau w|<r/4\) satisfy
\[
 3r/(4\tau)<|w|<5r/(4\tau)\le5/8.
\]
They are therefore outside the local cutoff, inside the uniform
small-row lower bound, and were not already used adversely.
Their exact change of variables \(z=y-\tau w\) contributes
\[
 c\tau^\sigma r^{-d-\sigma}
       \int_{|z|<r/4}H(z)dz
 \ge {c\tau^\sigma\over Zr^{d+\sigma}}
                [\log(r/a)-C].
\]
Here \(r\le\tau/2\le b\), since \(A\ge1,\tau_*\ge e\).
The middle kernel comparison identifies the remaining
\(H(\tau/r)^\sigma\) loss with at most a structural multiple of
\(\tau^\sigma/(Zr^{d+\sigma})\).
A fixed sufficiently large \(R_*\) makes the logarithmic gain
dominate that complete adverse term.

For \(r<R_*a\), the global bound
\(H\le C a^{-d}/Z\) and
\(\Gamma_a(y)\ge c_{R_*}a^{-d}\) give
\[
 H(y)(\tau/s)^\sigma
 \le {C\over Z}(\tau/a)^\sigma\Gamma_a(y)
 = {CA^{-\sigma}\over\tau Z}\Gamma_a(y).
\]
This also covers parameter choices where the preceding annulus is empty.
Thus LKB6 is proved with constants independent of A, tau and Z.
Their dependence on the fixed \(R_*\), ellipticity constants, dimension
and order is harmless.

This reconstruction confirms the essential ONE-SIDED nature of the
bound. An absolute-generator estimate would lose the incoming
logarithmic gain and is not established.

## 4. Convolution and the unchanged physical-minus-copy current

At a fixed positive floor, the paired small generator of H is in L1:
its even part is controlled by \(\|D^2H\|_1\int|w|^2\nu\),
and its odd part by \(\|DH\|_1\int|w|^2\nu\).
The large row has finite total rate. Thus the paired/odd Fubini passage
is justified, and convolving LKB6 with the positive probability
density \(k_\tau\) gives LKB9.

The density translation sign in v2 is correct. At a physical jump
\(V\mapsto V+w\), the output kernel changes by
\[
 K(y-X-\tau V-\tau w)-K(y-X-\tau V).
\]
Hence reverse physical evolution contributes
\(-E_\mu T_{Q,\tau}K\), with MINUS translations in \(T\).
TBC13 contributes \(T_{A_0\ell,\tau}K\) from the copy.
Their difference is
\[
 -E_\mu T_{\rho,\tau}K-c_1T_{\ell,\tau}P,
 \qquad \rho=Q-(A_0+c_1)\ell .
\]
The common tempered lower comparison lets one choose \(A_0,c_1>0\)
so that rho remains nonnegative, with a structural small-mark lower
bound. Its small even/odd estimates and full large rate are exactly
the GSR/TBC bounds.

For the homogeneous Brier functional, the differential is the sum of
the SAME-predictor squared losses times the colored density increments.
A state-independent common translation generator contributes
\[
 \sum_i\int(i-u)^2T_\ell P_i
 =\int P(y)\int\ell(w)|u(y+\tau w)-u(y)|^2\nu(dw)\,dy,
\]
with no missing factor \(1/2\).
This verifies both the sign and coefficient of \(-c_1D_{\rm common}\)
in LKB11.

Finally, \((i-u)^2\ge0\) allows the pointwise LOWER kernel bound to
be multiplied and integrated with the reversed sign.
The K loss is exactly the current risk R, while the lower endpoint
uses the CURRENT mixture predictor and is exactly \(L_{\rm lo}\).
Thus LKB12 holds on the unchanged ordinary parent row.
No receiving row \(Q(V+Y/\tau,w)\) appears.

## 5. Complete endpoint differentiation

Direct differentiation of the normalized scale integral gives
\[
 H'={H+\sigma\Gamma_b-(\sigma+1)\Gamma_a\over\tau Z}.
\]
Indeed \(b'/b=1/\tau\), \(a'/a=(1+1/\sigma)/\tau\), and
\(Z'=-1/\tau\). The coefficients have zero total mass:
\(1+\sigma-(\sigma+1)=0\).

Combining this explicit density derivative with the already included
TBC derivative gives LKB14 with exactly
\[
 {R+\sigma L_{\rm hi}-(\sigma+1)L_{\rm lo}\over\tau Z}.
\]
Both endpoint losses use the same current posterior u. Refitting an
endpoint would decrease its Bayes loss and cannot upper-bound the
positive upper boundary.

The lower endpoint coefficient after adding the physical cost is
\(\sigma+1-C_2A^{-\sigma}\).
Choosing A once and structurally large leaves it strictly favorable,
and retains the entire common defect. The positive
\(\sigma L_{\rm hi}/(\tau Z)\) is still present.
I found no cancellation or estimate in the source that purports
to pay that term.

## 6. Native faces and order of parameters

Although the hidden auxiliary scale varies, the underlying ordinary
parent \(\mu_c\) is the SAME at every logarithmic copy scale.
Every auxiliary velocity scale is at most the fixed
\(A\tau_*^{1/\sigma}\), so a small positive displacement moment is
\(O(C_A\tau^\beta)\), including the full TBC noise and the ordinary
natural velocity moment. LFB's common-strip layer cake therefore
applies to the same decoder error on the same ordinary parent.
This does not require a moving-prior fidelity theorem. A larger
fixed starting logarithmic scale may absorb the structural A constant.

At \(c=0\), the additional H noise is independent of the initial bit
and product birth. Adding it to the existing coarse observation cannot
decrease binary Brier risk. Positive-floor L1 continuity of the kernels
and the original càdlàg cohort give the coarse passage, preserving
the existing uniform positive floor.

The parameters A and all positive floors are fixed before the native
classical/true-exit limit. No derivative-uniform bound for the limiting
spatial decoder and no rate for the classical index is used.

## 7. Audit conclusion

**NO_GAP_FOUND** in the frozen LKB v2 auxiliary result.
It is a substantive signed kernel improvement: the heterogeneous
physical action is charged to the lower-scale loss with a tunably
small coefficient, and the exact normalization gives the coefficient-one
logarithmic clock.

The unresolved mathematical obligation remains the SAME-predictor
upper loss
\[
 \sigma L_{\rm hi}/(\tau Z),
\]
together with any proposed use of the favorable lower loss and common
physical defect. Neither this audit nor the source transfers the
inequality to an unrevealed mixture of actual recent populations or
claims the original target is resolved.
