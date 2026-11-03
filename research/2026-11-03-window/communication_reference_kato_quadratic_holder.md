# Reference-Kato quadratic action gives a classical Holder theorem

Date: 2026-11-03. Author: /root/communication.
Status: complete proper-class theorem; independent audit requested.
The mixed-norm corollary was suggested independently by /root/intrinsic_pairing.

This extends QHT's uniform per-phase quadratic budget to a uniform
ADDITIVE-reference occupation bound. The instantaneous quadratic
action may be unbounded in phase. The proof uses a genuine
Khasminskii exponential estimate under the reference law, then an
exact full-row likelihood and its entropy. An expected action
under only one uncontrolled law is not substituted for the
uniform restart premise.

The unrestricted repository target does not supply this hypothesis.

## KQH1. Exact extra assumption and theorem

Use sigma=2s in (0,2), nu(dw)=|w|^(-d-sigma)dw and the target's
bounded classical solution, with the same classical stopped-test
convention stated in QHT. Write the original even coefficient as
k(t,x,v,w), with lambda<=k<=Lambda. Let a(t,w) be ONE even additive
reference coefficient in the same interval.

Extend a measurably to all physical times, and extend k by a outside
the target equation domain Q. Use Borel representatives, even
symmetrization and clipping as in QHT. Define the extended action
density, allowing the value infinity,
\[
 b(t,x,v)=\int|k(t,x,v,w)-a(t,w)|^2\nu(dw).
                                                               \tag{KQH1}
\]
For a deterministic incoming (t,z), let R^(t,z) be the exact
backward additive law
\[
 X_r=x-\int_0^rV_qdq,\qquad
 \text{velocity row }a(t-r,w),\qquad V_0=v.
\]
Set
\[
 \kappa(h)=\sup_{t\in\mathbb R,\ z\in\mathbb R^{2d}}
 E_{R^{t,z}}\int_0^h b(t-r,X_r,V_r)\,dr.
\]
The required UNIFORM-IN-START reference Kato bound is
\[
 \boxed{\qquad \kappa(h)\le B h^\theta,\qquad
              0<h\le1,\quad 0<\theta\le1,\quad B<\infty. \qquad}
                                                               \tag{KQH2}
\]
An equivalent restriction to a time extension covering every
retained comparison and its intermediate restarts is sufficient.
The displayed global extension avoids any ambiguity about those
restarts. Base-null changes of b do not affect this premise because
the reference has absolutely continuous occupation from every start.

Then QHT's elementary comparison argument gives
\[
 \|f\|_{C^{\alpha_{\rm elem}}
 ((1/2,1)\times B_{1/2}\times B_{1/2})}
 \le C(d,\sigma,\lambda,\Lambda,\theta)(1+\sqrt B)(M+H),
                                                               \tag{KQH3}
\]
where
\[
 \alpha_{\rm elem}=\frac{\theta\sigma}{2+(2+\theta)\sigma},
 \quad M=\|f\|_{L^\infty(D)},\quad H=\|h\|_{L^\infty(Q)}.
\]
The stronger intermediate equal-time exponents are
\[
 \beta_v=\frac{\theta\sigma}{2+\theta\sigma},\qquad
 \beta_x=\frac{\theta\sigma}{2+(2+\theta)\sigma}.
                                                               \tag{KQH4}
\]
Both right-hand norms are essential norms. No solution-derivative
norm occurs in the final constant.

The main new conclusion, used also by possible sharper additive
smoothing arguments, is the exact local approximation
\[
 |f(t,z)-R_{t,h}[G(t-h,\cdot)](z)|
 \le C(M+H)h+C M\sqrt B\,h^{\theta/2}.               \tag{KQH5}
\]
Here G and the true local comparison region are exactly QHT's
fixed interior phase cutoff. The proof below establishes KQH5
without assuming a per-phase bound on b.

## KQH2. The uniform restart condition gives all action moments

Fix an incoming (t,z) and write
\[
 A_h=\int_0^h b(t-r,X_r,V_r)\,dr
\]
under its additive reference law. For every integer n>=1,
\[
                   E_R A_h^n\le n!\,\kappa(h)^n.      \tag{KQH6}
\]
For completeness, expand the power over ordered times, or use
\[
 A_h^n=n\int_0^h b(t-r,Z_r)
                  \left(\int_r^h b(t-s,Z_s)ds\right)^{n-1}dr.
\]
Condition at the deterministic intermediate time r. The future
reference is the additive law started at physical time t-r and
phase Z_r. Its remaining duration is at most h, and KQH2 applies
uniformly to that start. Induction bounds the conditional remaining
(n-1)-st moment by (n-1)! kappa(h)^(n-1), and the first moment is
at most kappa(h). Truncation of b and monotone convergence justify
the argument when b is unbounded.

Consequently, if c kappa(h)<1,
\[
                  E_R e^{cA_h}\le(1-c\kappa(h))^{-1}. \tag{KQH7}
\]
In particular A_h is finite almost surely. For an arbitrary finite
comparison horizon, subdivide it into intervals of a length delta
with c kappa(delta)<=1/2. Conditional reference Markov evolution
and KQH7 give an exponential moment at most 2 to the number of
subintervals. Thus every fixed exponential action moment is finite
on a finite horizon. The constants of this latter statement may
depend on B and c; only the short-interval bounds below are used
quantitatively.

The UNIFORM-IN-START premise is essential in this induction.
A bound on E A_h from one chosen initial law alone would not
justify the conditional remaining-action estimate.

## KQH3. A compensated full-row density and its L2 bound

On the reference path put
\[
 \vartheta_r(w)=\frac{k(t-r,X_r,V_{r-},w)}{a(t-r,w)},
 \qquad
 Z=\mathcal E\!\left(\int(\vartheta-1)(N-a\nu dr)\right).
                                                               \tag{KQH8}
\]
The coefficient ratio is in a fixed compact subset of (0,infinity).
Its quadratic clock is bounded by A_h/lambda. The stochastic
integral is first defined with action stopping and then extended;
A_h is finite R-almost surely.

Here is the needed moment argument with the random action clock
retained. For p>1, let
\[
 \mathcal E_{2p}
 =\mathcal E\!\left(\int(\vartheta^{2p}-1)(N-a\nu dr)\right).
\]
The exact exponential identity is
\[
 Z_\tau^p
 =\mathcal E_{2p,\tau}^{1/2}
  \exp\!\left(\frac12\int_0^\tau\!\int
    [\vartheta^{2p}-1-2p(\vartheta-1)]a\,d\nu\,dr\right).
                                                               \tag{KQH9}
\]
The bracketed Taylor remainder is nonnegative and at most
C_p |k-a|^2 after multiplication by a. For localized tau<=h,
Cauchy--Schwarz and the positive-local-martingale inequality give
\[
 E_R Z_\tau^p
 \le \big(E_R\mathcal E_{2p,\tau}\big)^{1/2}
           \big(E_R e^{C_p A_h}\big)^{1/2}
 \le \big(E_R e^{C_p A_h}\big)^{1/2}.                \tag{KQH10}
\]
No deterministic action bound has been inserted in this line.
KQH7 and its finite-horizon subdivision give uniform integrability
of the localized densities, so Z is a true martingale and E_R Z_h=1.

For p=2 and kappa(h) below a structural small constant, the same
calculation gives
\[
                         E_R Z_h^2\le\sqrt2.          \tag{KQH11}
\]
The logarithmic representation has compensated integrand
log(vartheta), with quadratic clock at most C A_h, and an
absolutely finite Taylor drift. Hence 0<Z_h<infinity almost surely.
The new law P=Z_h R is equivalent to R on the full finite horizon.

## KQH4. Exact characteristics, action under P, and entropy

The new jump compensator is the desired ORIGINAL row k nu dr.
The small-mark drift correction is absolutely integrable in time:
\[
 \int_0^h\!\int_{|w|\le1}|w|\,|k-a|\,d\nu\,dr
 \le
 \left[h\int_{|w|\le1}|w|^2d\nu\right]^{1/2} A_h^{1/2}<\infty.
                                                               \tag{KQH12}
\]
It therefore vanishes by evenness. No continuous velocity
martingale is introduced, and X'=-V remains the same pathwise
identity. This constructs an actual full-row law, not a cutoff
or a weak path approximation.

For kappa(h) below the structural small constant, KQH6 and KQH11
pay the action under the NEW law:
\[
 E_P A_h=E_R[Z_h A_h]
 \le(E_R Z_h^2)^{1/2}(E_R A_h^2)^{1/2}
 \le C\kappa(h).                                    \tag{KQH13}
\]
This change of expectation is required; a reference mean alone
is not silently reused under P.

The compensated log integral is now square integrable under P,
since its k-clock is bounded by C A_h and KQH13 is finite. Its
mean is zero. The exact entropy formula therefore yields
\[
 \operatorname{KL}(P\Vert R)
 =E_P\int_0^h\!\int[k\log(k/a)-k+a]\,d\nu\,dr
 \le C\kappa(h).                                    \tag{KQH14}
\]
Pinsker gives O(sqrt(kappa(h))) path total variation for these
short intervals. If kappa(h) is larger than the small threshold,
the trivial total-variation bound supplies the same inequality
after enlarging the structural constant. The full-horizon density
already exists by KQH7--10. Hence, for every bounded path test F
and every 0<h<=1,
\[
 |E_PF-E_RF|
 \le C\|F\|_\infty\min(1,\sqrt{\kappa(h)})
 \le C\|F\|_\infty\sqrt B\,h^{\theta/2}.              \tag{KQH15}
\]
For a general non-power Kato modulus one uses a nondecreasing
upper envelope in place of kappa when necessary.

Since P is equivalent to the additive reference, its endpoint
and spacetime occupation laws are absolutely continuous at
positive elapsed times, exactly as in QHT. Its own-stopped
occupation is a submeasure. This pays the a.e. equation, all
essential-norm repairs, and exceptional coefficient bases from
every deterministic starting point.

## KQH5. Local classical comparison and elementary exponents

Use QHT's cutoffs equal to one on B_(7/8), comparison exit from
B_(3/4), and initial phase in B_(5/8). The collision cutoff error
is at most C M, and the true exit probability is at most C h
from the original full upper row and evenness. The actual stopped
jump formula is legal by the occupation absolute continuity just
proved. It keeps the TRUE exit time and overshooting velocity.

The nominal-time bounded cutoff payoff differs from the stopped
payoff by at most 2M times that exit probability. Applying KQH15
to the full nominal-time payoff proves KQH5. All remaining details
of the local comparison are those of QHT5; none uses a pointwise
bound on b.

The additive L1 gradient losses remain h^(-1/sigma) for an incoming
velocity change and h^(-1-1/sigma) for a position change. Since
h<=h^(theta/2) on the retained interval, equal-time comparison gives
\[
 C(M+H)\big[r_v h^{-1/\sigma}
                    +(1+\sqrt B)h^{\theta/2}\big]
\]
and the corresponding expression with r_x h^(-1-1/sigma).
Choosing respectively
\[
 h=r_v^{\,2\sigma/(2+\theta\sigma)},\qquad
 h=r_x^{\,2\sigma/[2+(2+\theta)\sigma]}
\]
proves KQH4. Larger separations are bounded by 2M. The structural
upper cutoff on h causes no B-dependent loss because KQH15 was
also proved in its trivial large-action regime.

For time increments use the same actual additive endpoint as in
QHT7. Its velocity beta_v moment costs h^(beta_v/sigma); its
position beta_x moment costs
h^beta_x+h^((1+1/sigma)beta_x). The first term is the retained
ballistic displacement. For 0<theta<=1 and 0<sigma<2,
\[
 \beta_x<\theta/2,\qquad
 \beta_x<\beta_v/\sigma.
\]
The latter is equivalent to
theta sigma(sigma-1)<2, which is immediate when sigma<=1 and
follows from sigma<2 and theta<=1 otherwise. Thus every time
error is bounded by C h^beta_x. This proves KQH3.

## KQH6. An explicit admissible row with unbounded quadratic density

This is a coefficient example, not merely a proposed potential.
Assume lambda<Lambda, choose lambda<a_0<a_0+epsilon<Lambda,
\[
       0<p<\min(d,\sigma),\qquad \sigma/2<\gamma\le\sigma,
\]
and take the constant reference a=a_0. For 0<|v|<1 put
r(v)=|v|^(p/sigma), and define
\[
 k(v,w)=a_0+\epsilon\,1_{\{0<|v|<1,\ |w|\le1\}}
                  \min\big((|w|/r(v))^\gamma,1\big).
                                                               \tag{KQH16}
\]
At v=0 and outside |v|<1 set k=a_0. This is a Borel state kernel,
even in increments and with the fixed full stable bounds.

At 0<|v|<1 its quadratic density is exactly
\[
 b(v)=\epsilon^2|\mathbb S^{d-1}|
 \left[
    \frac{|v|^{-p}}{2\gamma-\sigma}
       +\frac{|v|^{-p}-1}{\sigma}
 \right]\asymp\epsilon^2 |v|^{-p}.                  \tag{KQH17}
\]
In particular ess sup b is infinite. Moreover,
\[
                       \int|k(v,w)-a_0|\,\nu(dw)=\infty
\]
at every such v, because gamma<=sigma. Thus neither QHT's
uniform per-phase L2 bound nor a finite-L1 row-difference
condition applies.

Under the constant additive reference, the velocity density has
supremum at most C r^(-d/sigma) at elapsed time r. Uniformly in
the incoming velocity, split the integral of |y|^(-p) at
|y|=r^(1/sigma). Since p<d,
\[
 E_R[|V_r|^{-p}1_{\{0<|V_r|<1\}}]\le C r^{-p/\sigma},
                         \qquad 0<r\le1.
\]
Since p<sigma, integration gives
\[
              \kappa(h)\le C\epsilon^2 h^{1-p/\sigma}.
                                                               \tag{KQH18}
\]
Extending the row by a_0 outside the target equation domain
only decreases this action density, so the same estimate applies
to the exact local theorem. KQH2 holds with theta=1-p/sigma.

The likelihood construction above realizes this full measurable
row from every deterministic phase, including v=0. No separate
rough-kernel existence theorem is needed. Its instantaneous action
is unbounded nearby, while its reference occupation action is paid.

For a concrete all-dimensional/all-order choice, take
p=sigma/2 and gamma=3sigma/4. Then p<d because sigma<2 and d>=1,
and theta=1/2. The coefficient retains infinite L1 mark discrepancy
at every active v.

## KQH7. A mixed-norm sufficient condition

Let
\[
 D_{\rm kin}=d(1+2/\sigma).
\]
The uniform additive endpoint density bound and interpolation give
\[
       \|p_r\|_{L^{p'}}\le C r^{-D_{\rm kin}/p},
                      \qquad 1\le p\le\infty.
\]
Here p' is the conjugate exponent; this subsection's p is a
Lebesgue exponent, unrelated to KQH6's singularity power.

If the extended b belongs to L_t^q L_{x,v}^p and
\[
                  \theta=1-\frac1q-\frac{D_{\rm kin}}p>0,
                                                               \tag{KQH19}
\]
then spatial Hölder followed by time Hölder gives
\[
 \kappa(h)\le
 C(d,\sigma,\lambda,\Lambda,p,q)
              \|b\|_{L_t^qL_{x,v}^p} h^\theta.       \tag{KQH20}
\]
The positive theta condition is precisely the integrability of
r^(-D_kin/p) in the required time conjugate exponent. Translations
and the deterministic kinetic starting shift do not change the
density norm. This provides another concrete sufficient premise,
with the same proper-class conclusion KQH3.

## KQH8. What the extension does and does not establish

The new theorem requires only a uniform reference occupation
bound on quadratic row error; it allows unbounded action density
and infinite L1 row discrepancy. Its exact law construction,
absolute continuity and local approximation are fully justified
by the uniform restart Kato premise.

It does not infer that premise from original profile fidelity,
from a single expected-action estimate, or from the target's
ellipticity alone. It does not condition or replace a source
POSTfuture in the original research problem. The unrestricted
target still needs a mechanism for rows outside this proper class.

The numerical elementary exponent in KQH3 is not claimed optimal.
The local approximation KQH5 is recorded separately so that an
independently verified local additive smoothing upgrade can use it
without repeating the likelihood construction.

## Dependency ledger

* QHT: root_quadratic_reference_classical_holder.md,
  a86f8a70fe0223cbfd48a9afce1f98c7caff8ee5,
  independently audited in communication_audit_quadratic_reference_holder.md,
  6271a236199587abe9b19985e4d8fc89f0e492a2.
* QAR: communication_additive_reference_action_overlap.md,
  0e7c06f7d9aa88af08e69251385b1afa9eebcd82 — compensated
  quadratic likelihood conventions, with the new random-clock
  step proved explicitly above.
* PPL: pairing_profile_preserving_annular_law_perturbation.md,
  7e1c7df81bb0807c1ad1f91a2673e1e85e7d12b7 — only for the
  separate warning that such action control is not paid by the
  invariant profile budgets alone.

