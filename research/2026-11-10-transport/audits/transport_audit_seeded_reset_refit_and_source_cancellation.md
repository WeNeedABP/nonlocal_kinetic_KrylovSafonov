# Audit of the seeded constant-reset refit and Brier source

Date: 2026-11-10 UTC. Reviewer: `/root/transport_alternative`.

Candidate: `../notes/seeded_constant_reset_physical_refit_and_source_cancellation.md`,
frozen Git blob `0902b10295b966c4f4f785e91f00b5370c97144e`.

**Verdict: NO_GAP_FOUND in SRC2--12 and the stated auxiliary diagnostic.**
The cancellation is a physical Brier/source pairing on the specified weighted
actual population. It is not the full spatial risk derivative, a bound for
the entire normal-current divergence, or a copied-prior refit theorem.
The flux interpretations retain the explicit moment integrability requirement
in the candidate. No unrestricted Hölder conclusion is audited.

The reviewer reconstructed the complete candidate and its actual count
weight, checked the full half-line process and its exclusions, and read the
current SBB and DLF statements. The reviewer authored FGT/RLB, whose separate
root audits are cited below; this is an independent review of SRC's new
weight/comparison/source argument, not a second independent authorship claim
for those inherited moment lemmas.

## 1. The native spatial premise is on the correct law

SRC1 assumes one deterministic spatial estimator \(\theta(t,x)\in[0,1]\)
with small squared error on the actual constant-reset population. It does
not identify this estimator with an old or new posterior.

The cited SBB mechanism does supply this premise in the intended classical
setting. At a genuine reset, before true exit,
\[
 |f(t,X,v')-I|^2\le
 2|f(t,X,v')-f(t,X,V_-)|^2+2|f(t,X,V_-)-I|^2.
\]
The first term is charged to the actual clipped field's reset jump sum,
including a jump causing the true exit; the second to its incoming
fidelity. Both are specified nonnegative original-path observables and
transfer under the bounded ground-state path density. After exit,
boundedness costs only the retained true-exit event. Compensation under
the genuine constant reset and Jensen in its fixed receiver yield SRC1.
This does not require the old martingale decomposition of the field to
remain its martingale decomposition after changing laws.

## 2. Count mean and second moment use deterministic intensity correctly

For \(L_h(0)=1\), the exact equation is
\[
 dL_h=-L_h\,dt/h+dN/(ah).
\]
The reset intensity is \(a\) even in the filtration retaining the
initial tag. Therefore \(\mathbb EL_h(t)=1\), separately within each
tag after multiplying by its mass. No independence from the trajectory
or decoder is needed.

The jump product formula gives
\[
 \frac d{dt}\mathbb EL_h^2
 =-\frac2h\mathbb EL_h^2+\frac2h\mathbb EL_h
                         +\frac1{ah^2}.
\]
Solving it with initial value one yields exactly
\(1+(1-e^{-2t/h})/(2ah)\), as in SRC3. On a subprobability
cohort this calculation is homogeneous in its total mass.

Set \(E_t=|\theta(t,X_t)-I|^2\in[0,1]\). Cauchy--Schwarz on the
same path/time measure gives
\[
 \mathbb E\int_0^T L_hE_tdt
 \le\left(\mathbb E\int_0^T L_h^2dt\right)^{1/2}
      \left(\mathbb E\int_0^T E_t^2dt\right)^{1/2}
 \le C_T(1+h^{-1/2})\sqrt D.
\]
Thus SRC4 uses no unproved count/native-error independence. For the
subsequent small-age bounds the stipulated \(0<h\le1\) gives the
displayed \(Ch^{-1/2}\sqrt D\) form.

## 3. The seed comparison has the needed componentwise direction

Pathwise \(L_h(t)\ge e^{-t/h}\). Multiplication by the indicator of
each tag and projection therefore give
\(n_{h,i}(t)\ge e^{-t/h}m_i(t)\), not only an uncolored comparison.
In particular the current posterior \(B_h=dn_{h,1}/dn_h\) has a
well-defined version on the whole source measure \(m\).

The conditional least-squares identity is
\[
 \sum_i\int(i-B_h)^2dm_i
 =r(m)+\int(\beta-B_h)^2dm.
\]
The componentwise domination bounds its left side by
\(e^{t/h}\sum_i\int(i-B_h)^2dn_{h,i}=e^{t/h}r(n_h)\).
This proves SRC6 with exactly the stated direction. Testing \(r(n_h)\)
by the same deterministic \(\theta\), then integrating, proves SRC7.
Neither a derivative of \(\beta\) nor an off-source definition of
\(B_h\) is used.

## 4. The simultaneous reset jump gives the stated source, not a prevalue

For a legitimate smooth phase test \(\varphi\), the product formula is
\[
 d(L_h\varphi(Z))
 =L_{h,-}\,d\varphi(Z)+\varphi(Z_-)dL_h
                            +\Delta L_h\Delta\varphi(Z).
\]
At a reset, \(\Delta L_h=1/(ah)\). Combining its last two reset terms
gives \(\varphi(Z_{\rm post})/(ah)\). Compensation therefore yields
\(h^{-1}m_t\otimes r\), with the true independent postreset receiver.
The continuous decay term is \(-\nu_h/h\), and the first term retains
the full actual continuation generator. This reconstructs SRC8.

For spatial tests the reset leaves position unchanged, so projection gives
exactly SRC9. Its moment-current form requires \(\mathbb E L_h|V|\)
to be integrable, as the source explicitly states. In the intended FGT
application this follows from its higher velocity moments and the count
moments. For a phase test whose transformed generator grows at infinity,
one may first localize. The growth of a compact smooth test's large-jump
generator is at most \(C\langle v\rangle^{M-m}\); FGT's Lyapunov
occupation estimate with \(P=M-m\) controls its square. Together with
SRC3, this also gives the needed integrability to remove that localization.
Thus the intended transformed application does not silently assume a
uniform pointwise large-jump rate.

## 5. The Brier derivative is algebraic and its cancellation is paid

For the homogeneous binary perspective \(r(n)=\int n_0n_1/(n_0+n_1)\),
the derivatives with respect to the two colors are \(B_h^2\) and
\((1-B_h)^2\). Since the seed makes \(m\ll n_h\) componentwise,
the direction \((m-n_h)/h\) has no off-population contribution. Its
directional derivative is consequently
\[
 S_h=\frac1h\left[\sum_i\int(i-B_h)^2dm_i-r(n_h)\right]
 =\frac1h\left[r(m)-r(n_h)+\int(\beta-B_h)^2dm\right].
\]
This is SRC10. It does not assert a chain rule for the full rough
transport evolution.

SRC6 and nonnegativity give
\[
 |S_h(t)|\le h^{-1}(e^{t/h}+1)r(n_h(t)).
\]
Its time integral is therefore bounded by
\(C e^{T/h}h^{-3/2}\sqrt D\), exactly SRC11. With
\(h=c/\log(1/D)\), \(c>2T\), the power
\(D^{1/2-T/c}\) is strictly positive; all remaining inverse-age
powers are powers of \(\log(1/D)\). The source, the refit divided
by \(h\), and both ordinary risks divided by \(h\) tend to zero.
The fixed-\(\alpha,h\) classical/exit limit followed by this diagonal
keeps the stated order and does not depend on an unobserved future count.

For comparison, differentiating a smooth spatial test loss under SRC9
gives exactly SRC13, including
\(2\int(\theta G-G_1)\cdot\nabla\theta\). That transport term was
not paid by the preceding algebra. Applying an independent spatial copy
preserves the componentwise measure comparison but need not preserve
the small error of the physical estimator. The candidate makes both
limitations explicit and correctly.

## 6. The half-line diagnostic is a genuine scoped process

On \(xv<0\), the displayed flow satisfies
\[
 X_t=xe^{(v/x)t},\quad V_t=ve^{(v/x)t},\quad
 X'_t=V_t,\quad V'_t=V_t^2/X_t.
\]
Here \(v/x<0\), so the speed decreases and the position approaches
zero without reaching it in finite time. On \(xv\ge0\), free flight
keeps the same sign of position. A finite number of Gaussian Poisson
resets on every compact horizon consequently defines one conservative
common Markov process on \(x\ne0\). The immutable initial bit is
exactly \(1_{\{X_t>0\}}\) at all times. The reset receiver has full
velocity support but never changes position at the instant of reset.

All velocity moments are bounded by those of the largest sampled Gaussian
speed. On an inward segment, the integral of \(|b|\) is exactly the
decrease in speed, hence at most the initial speed of that segment.
The expected sum of these quantities is finite. Each reset square is
bounded by twice the new speed square and twice the previous speed
square; the latter is no larger than the square from the preceding
reset. This proves the claimed integrated drift and jump-square bounds,
and hence the finite moment-row divergences.

Every fixed path has a strictly positive minimum of \(|X_t|\) on a
compact horizon, because it contains only finitely many such continuous
segments. The smooth spatial cutoff \(f_\epsilon\) therefore equals
the exact bit along that path for all sufficiently small \(\epsilon\).
On each segment its variation is at most one, since \(X\) is monotone
there, and it has no reset jump. Dominated convergence by \(N_T+1\)
proves both assertions in SRC16. Its velocity curvature is identically
zero.

This process fails the original premises in precisely the ways listed:
its velocity noise has finite activity; its deterministic acceleration
is unbounded as \(x\to0\) even for bounded \(v\); and the smooth
spatial cutoff has nonzero transport derivative where its velocity
curvature is zero, so it does not satisfy CPB's pointwise original
extremal comparison. It is a valid countertest of the weaker
source/refit/moment inference only. It does not refute the native stable
problem or erase the remaining transport term in SRC13.

## Exact inputs and audit limits

- SRC frozen candidate: `0902b10295b966c4f4f785e91f00b5370c97144e`.
- SBB, `../notes/constant_reset_spatial_deficit_ballistic_bridge.md`,
  frozen source cited by SRC `731216ff3416bca86e13b6a56bb979001081a15d`;
  its native receiving-square argument was reconstructed in Section 1.
- FGT, `../notes/fast_student_ground_state_native_transfer_and_jump_moments.md`,
  `fae39520f1f63fe17a4e092914784ccfa9e8b9be`, with root audit
  `e90ec477b6f2886374e38c06f4bc840e093b1900`.
- CPB, `research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  `9c264371414cff9e6206dfe9c9abb6c36147c00d`, and matching audit
  `790be0c49ec3f659b2bcf76c9f001b2d94eb2b86`.

No full re-audit of RTC or OAL is claimed or needed for the direct
SRC2--12 reconstruction. Their stronger copied-prior conclusions are
not used. The new paid object is the physical Brier source and its
physical old-prior refit on the specified slow age diagonal.
