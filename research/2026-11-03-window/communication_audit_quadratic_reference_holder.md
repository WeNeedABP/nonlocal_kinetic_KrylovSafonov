# Independent audit of the quadratic-reference classical Holder theorem

Date: 2026-11-03. Auditor: /root/communication.
Verdict: **NO_GAP_FOUND under QHT1's extra uniform quadratic budget
and the explicitly stated classical stopped-test convention.**

Audited in full:
root_quadratic_reference_classical_holder.md,
a86f8a70fe0223cbfd48a9afce1f98c7caff8ee5.
The exact target in launch_message.txt was reread. The proof below
was reconstructed from the displayed likelihood, Fourier and stopped
comparison arguments, rather than inferred from an endpoint-density
theorem for arbitrary measurable rows.

The result is a proper-class theorem. The unrestricted target does
NOT assume a finite uniform B or a useful additive reference.

## AQH1. Representatives and the exact original coefficient

The reference is one measurable time/mark profile independent of
phase. After Borel representatives, even symmetrization and clipping,
the row remains within the same fixed positive bounds. Fubini
preserves the classical equation almost everywhere on a compact
comparison region. The quadratic integral is Borel, so replacing the
row by the reference where that integral exceeds B makes the budget
pointwise without changing the equation almost everywhere.

Extending the row by the reference outside Q preserves the pointwise
budget globally. No arbitrary rough law is assumed to avoid the
exceptional set. That avoidance is proved later for the particular
exact full-row law constructed from the additive reference.

The reference and original row are both EVEN IN INCREMENTS.
No receiving-row symmetry is used in any step.

## AQH2. The reversed-direction likelihood is a true positive density

On the additive reference path set theta=k/a, with the original k
evaluated predictably at the actual current state. Its ratio lies
in a compact positive interval and
\[
 \int_0^h\!\int(\theta-1)^2a\,d\nu\,dr\le Bh/\lambda.
\]
Thus the compensated jump integral is well defined in L2.

For p>1, the exact exponential-power identity has nonnegative
Taylor drift bounded by C_p times that deterministic quadratic
clock. Stopping first, its positive local exponential is a
supermartingale. The resulting uniform stopped p-moment bound
gives uniform integrability and E_R Z_h=1. This argument does not
assume that exponential martingality in advance.

The compensated log integral has a finite deterministic L2 clock,
and its remaining Taylor drift is absolutely integrable. Hence
the likelihood is strictly positive and finite. The resulting P
and R path laws are equivalent.

Under P the jump compensator is exactly the desired full k nu dr.
The canonical drift correction is absolutely integrable by
\[
 \int_{|w|\le1}|w|\,|k-a|\,d\nu
 \le \left(\int_{|w|\le1}|w|^2d\nu\right)^{1/2}\sqrt B.
\]
Its vector integral is zero by evenness. No large-mark first moment
is required, and no continuous martingale component is introduced.
The pathwise backward transport X'=-V is unchanged.

This is an actual full-row realization obtained directly from the
reference probability space. It requires neither a rough-kernel
existence theorem nor uniqueness of a pre-existing selection.

## AQH3. Relative entropy and occupation absolute continuity are exact

Writing log Z under the new compensator gives
\[
 E_P\log Z_h
 =E_P\int_0^h\!\int
       [k\log(k/a)-k+a]\,d\nu\,dr\le C Bh.
\]
The compensated log term has zero expectation because its P-L2
clock is also deterministically bounded. Pinsker therefore gives
the asserted O(sqrt(Bh)) comparison for every bounded PATH
observable, including a Borel terminal phase payoff. This is
strong comparison of the actual law, not weak path proximity.

For each positive elapsed time, the additive full-phase Fourier
exponent is coercive after kinetic scaling:
\[
 \int_0^1|\eta-q\xi|^\sigma dq
                    \ge c(|\xi|^\sigma+|\eta|^\sigma).
\]
The finite-dimensional compactness proof is valid also for sigma<1.
Fourier inversion gives an endpoint density. Path absolute
continuity then gives an endpoint density under P at every positive
elapsed time and, by time integration, occupation absolute
continuity. The own-stopped occupation is a submeasure.

This pays the exceptional coefficient bases and the essential
source bound along the stopped comparison, even from a deterministic
exceptional INITIAL phase: elapsed time zero has no occupation mass.
Interior continuity of f pays its essential M bound at every
retained initial point.

## AQH4. The additive L1 gradient estimate needs no hidden regularity

After kinetic scaling, split the additive driving marks at unit
radius. The full exponent has the uniform coercive lower bound,
and the large-mark exponent is uniformly bounded. The small-mark
characteristic function therefore decays exponentially in a
positive power of the full frequency.

The small-mark exponent is smooth: derivatives of order at least
two are bounded by finite bounded-mark moments, and its first
derivative is bounded polynomially by sine cancellation and the
second moment. Differentiating its characteristic function gives
uniform Schwartz seminorms. Fourier inversion and integration
by parts give uniform L1 bounds for the first density derivatives.

The independent large-mark endpoint law is only used as a
probability convolution, preserving those derivative bounds.
Neither a large-mark first moment nor any regularity of the
reference in time, direction or radius is used.

Rescaling gives the x derivative loss h^(-1-1/sigma).
Changing the incoming velocity also shifts the deterministic
position by minus h times that change; its total derivative loss
is consequently h^(-1/sigma). This proves precisely QHT9.

## AQH5. The local cutoff and true exit faces are correctly paid

The cutoff equals one on B_(7/8) in both phase coordinates and is
supported strictly inside the classical region. On comparison
velocities in B_(3/4), its collision difference from f occurs only
for marks of size at least 1/8. The difference is bounded by
C Lambda M. The transport cutoff derivatives vanish there.
Thus the stopped equation has residual at most H+C M without
a derivative norm of f.

Clipping exterior velocity values to the essential bound changes
the equation only on a null set of bases by Fubini. The cutoff
itself uses only interior classical values. Occupation absolute
continuity is exactly what makes these a.e. repairs legitimate.

From starting phases in B_(5/8), a velocity displacement of at
least a fixed margin is necessary before exit from B_(3/4).
Large-mark counting and the small compensated martingale maximal
bound each cost C h. Until a velocity exit, bounded speed prevents
a spatial exit on the chosen structural short interval.

The backward stopped jump formula has drift
minus [(partial_t+v grad_x)G-L_k G], so the magnitude bound is
H_0 h with the displayed sign convention. It retains the true
exit time and overshooting velocity. Replacing that stopped
payoff by the bounded nominal-time cutoff payoff costs only
2M times the actual exit probability.

The subsequent likelihood comparison applies to that full
nominal-time path payoff. This proves QHT12 without a cutoff
limit, a modified postexit solution, or a uniform derivative
bound on the individual f.

The regularity needed to justify the stopped classical formula
is stated explicitly in QHT1. On every fixed compact time/phase
region those derivatives are finite; their sizes disappear from
the final inequality. The note does not claim the same argument
for an undefined weaker meaning of “classical.”

## AQH6. Both anisotropic exponents and the time exponent reconstruct

For a pure incoming velocity difference r, the comparison is
\[
 C(M+H)[r h^{-1/\sigma}+(1+\sqrt B)\sqrt h].
\]
Choosing h=r^(2sigma/(sigma+2)) gives
beta_v=sigma/(sigma+2).

For a pure position difference, the derivative loss is
h^(-1-1/sigma). Choosing h=r^(2sigma/(3sigma+2)) gives
beta_x=sigma/(3sigma+2).
The same terminal cutoff payoff is used for each pair. Large
differences are paid by 2M. Intermediate coordinate changes stay
inside the stated product of balls.

For time increments, the reference endpoint stays in the larger
phase interior outside an event of probability C h. On that event
the separate equal-time estimates apply. Since beta_x,beta_v<sigma,
the stable upper-row maximal estimate gives the exact moment
powers in QHT13. The ballistic position term h^beta_x is retained.

The remaining powers are sqrt h, h, h^(beta_v/sigma), and
h^((1+1/sigma)beta_x). Each is bounded by h^beta_x for h<=1,
because
\[
 \beta_x<1/2,\qquad
 \beta_x<\beta_v/\sigma=1/(\sigma+2)
\]
for every 0<sigma<2. Thus the full Euclidean exponent is indeed
alpha=beta_x, including sigma>1. No temporal regularity of the
coefficient or fictitious continuation beyond time one is needed.

All constants are bounded by
C(d,sigma,lambda,Lambda)(1+sqrt B)(M+H), as claimed.

## AQH7. Proper-class examples and exact limitation

The small-mark condition |k-a|<=C_0|w|^gamma gives a finite quadratic
budget exactly when 2gamma>sigma. Its L1 mark discrepancy can
still be infinite when gamma<=sigma. The logarithmic improvement
at gamma=sigma/2 is square integrable exactly for the stated
p>1/2. These are genuine additions beyond a finite total-rate
perturbation assumption.

The theorem neither bounds B for all allowed original rows nor
permits it to depend uncontrollably on a sharp-family member
while retaining a structural target constant. PPL's invariance
obstruction is used only to explain that remaining gap.

Accordingly QHT is a rigorous positive theorem under its explicit
extra hypothesis, not a proof of the repository's unrestricted
Target v1. No gap was found in that exact scope.

