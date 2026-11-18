# Independent review of BRC30

**18 November 2026. Reviewer: /root/repository_identity.**
Reviewed source: `f2da30cf0097c690ce01baa98dffab6768c9531a`,
`notes/forecast_lower_height_boundary_paired_receiver_reserve.md`.

**Verdict: NO_GAP_FOUND in the scalar boundary reserve, general finite-pair bound, and full stable affine-dual calibration.** The source correctly leaves the general optimized-dual negative curvature, larger sending heights, and native/copy comparison open.

## 1. Capped cube-root model and boundary

For \(a=h\zeta(h)/3\), true receivers give
\(s=\zeta(h)(y-h)/3\ge-a\).
Convexity of \(\Phi^{1/3}\) gives the lower model
\(e^A(1-s)_+^3-1+3s\).
It is convex in \(s\). Its unconstrained minimizer is
\(s=1-e^{-A/2}<1\); if that lies below \(-a\), the minimum is the true lower boundary \(s=-a\). This proves (2) exactly as a minimum of the LOWER model.

Both values and derivatives match at \(A=-2\log(1+a)\).
The derivative is at most \(1+a\) on both branches and is nonnegative. The cap \(-1-3a\) holds globally. No logarithmic-weight tangent has been substituted.

For the HPC weights, cube-root convexity is exactly
\(P''/P'^2\le1/3\), a legitimate fixed strengthening of the existing parameter choice.

## 2. Reciprocal pair and uniform small-height loss

With \(u=1-e^{-t/2}\), the first branch is
\[
 F_a(t)=-2u^2/(1-u).
\]
For \(0\le a\le1\), this branch has \(u\le a/(1+a)\le1/2\), so \(F_a\ge-4u^2\).

On the other branch,
\[
 F_a=u^2+[(1+a)^3-1]e^{-t}-3a
       \ge u^2-6au.
\]
For \(u\ge a\),
\[
 u^2-6au-\bigl(u^2/2-18a^2\bigr)
            =(u-6a)^2/2\ge0.
\]
For \(u<a\), the second-branch condition gives \(a\le2u\), hence \(F_a\ge-11u^2\).
These estimates establish (6) with the stated constant 18.
At \(a=0\), the exact lower-model pair is \(u^2\), strictly positive for nonzero reciprocal shift. This is stronger than a merely nonnegative square-root boundary calculation.

## 3. Nonreciprocal true dual increments

Write the actual logs as \(A_\pm=L\pm D\).
For \(L\ge0\), monotonicity reduces to the reciprocal pair.
For \(-1\le L<0\), the pair Lipschitz loss is at most \(2(1+a)(-L)\le4(-L)\), so the stated constant 9 is safe.
For \(L<-1\), each true cost is at least \(-1-3a\ge-4\); the right side in (7) is at most \(1/2-9<-8\).
Thus all cases and signs of (7) check.

Gaussian-mixture semiconvexity gives
\(L\ge-\beta_{\rm obs}|w|^2/2\) with the SAME actual covariance and seed. The resulting truncated negative-curvature stable integral is finite. Paying it crudely loses the detailed signed structure; the source does not mistake this for copy coercivity.

## 4. Complete affine-fiber stable integral

The positive integral \(I_{d,\sigma}\) is finite at zero because its numerator is quadratic, finite at infinity because bounded, rotation invariant, and strictly positive.
The radial split in (10) is exact:
\[
 \int\min\{(|\xi||w|/2)^2,a^2\}|w|^{-d-\sigma}dw
 =|S^{d-1}|2^{-\sigma}
    \left[(2-\sigma)^{-1}+\sigma^{-1}\right]
       a^{2-\sigma}|\xi|^\sigma.
\]
Using the actual lower row only on the positive reserve and the actual upper row only on the adverse debit gives precisely
\[
 \underline q I_{d,\sigma}/4
       -9\overline q J_{d,\sigma}a^{2-\sigma}
\]
in (11). The chosen \(a_*\) makes the adverse term at most
\(\underline q I_{d,\sigma}/8\), proving (12).

Every physical mark and true receiving height stays present. The negative part is integrably controlled; the positive part may be infinite in this affine calibration. A nonconstant affine log dual on an entire velocity fiber is not asserted for the bounded actual RSD duals; this remains a separate special-case/calibration assumption as the source states.

## 5. Actual-law implications

The pointwise estimate can be integrated over an actual low-height sending subset while keeping the FULL-population receiving dual. It cannot be applied after refitting the optimizer or discarding other population contributions.
The source makes no hidden claim that a small ordinary height mass controls its reverse-output weighted counterpart.

The positive boundary reserve is a valid new scalar ingredient. To use it for the target one must still relate its odd/even dual terms to the actual Gaussian copy and pay higher sending heights on the genuine law. The displayed affine calculation by itself does not supply that theorem.
