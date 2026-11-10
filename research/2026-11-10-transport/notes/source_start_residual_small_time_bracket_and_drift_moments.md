# A source-start residual leg has a vanishing quadratic jump budget

Date: 2026-11-10 UTC. Author: `/root/transport_alternative`.
Abbreviation: **RLB**.
Status: auxiliary theorem and proof; independent audit requested.

This proves the per-leg estimate requested after FGT. The initial velocity
is averaged over the genuine fixed source receiver; the initial time and
position are arbitrary. The residual is the actual transformed generator
with its genuine constant reset removed. Every original and transformed
large mark remains in the calculation. A renewal or diffusion consequence
for an accelerated reset system is separate work.

## 1. Setting and statement

Use the original common conservative family and the faster ground-state
construction of FGT. Put
\[
 m=d+\sigma>1,\qquad 0<\sigma<2,\qquad
 g(v)=\epsilon c_m\langle v\rangle^{-M},\qquad
 M>\max\{d+2,4\}.
 \tag{RLB1}
\]
The letter \(g\) denotes FGT's weight \(h\), leaving \(\ell\) for the
duration of the present leg. Write
\[
 \mathcal V=\frac{L_qg}{g}\ge-C_M,
 \qquad a_* =\int r(v)g(v)dv>0,\qquad
 r_g=\frac{rg}{a_*}.
 \tag{RLB2}
\]
The conservative transformed generator is \(A^g\), its full velocity
jump kernel is
\[
 k^g(t,x,v,dw)=q(t,x,v,w)\frac{g(v+w)}{g(v)}\nu(dw),
 \qquad \nu(dw)=|w|^{-m}dw,
 \tag{RLB3}
\]
and its genuine constant reset is
\(a_*(P_g-\operatorname{Id})\), where
\(P_gf(x,v)=\int r_g(y)f(x,y)dy\). Remove exactly this channel:
\[
 R_t=A_t^g-a_*(P_g-\operatorname{Id}).
 \tag{RLB4}
\]
It has the true remaining nonnegative jump kernel. Let
\(\mathbb E^{\rm res}_{t,x}\) denote its conservative path law started
at physical time \(t\), position \(x\), with independent velocity
\(V_0\sim r_g\). The positions still satisfy \(X'=V\).

Define the **full transformed**, rather than only residual, quadratic rate
\[
 a_2(t,x,v)=\int|w|^2k^g(t,x,v,dw).
 \tag{RLB5}
\]
It is finite at each fixed state, generally unbounded in \(v\), and
dominates the residual quadratic rate. Then, uniformly in \((t,x)\)
and the original measurable row, for \(0<\ell\le1\),
\[
 \boxed{\quad
 \mathbb E^{\rm res}_{t,x}\int_0^\ell
       a_2(t+u,X_u,V_u)du\le C\sqrt\ell.
 \quad}
 \tag{RLB6}
\]
The constant depends only on the fixed structural parameters and the
fixed weight/source receiver. It is not conditional on a specified
drawn starting velocity. That averaging distinction is essential.

Let \(b_{\rm res}\) be the full compensated first-moment velocity drift
of \(R\), including its large marks. Set
\[
 a=M-m+1>1,\qquad p_* =\frac{M}{M-m+1}>1.
 \tag{RLB7}
\]
For every fixed \(1<p\le p_*\),
\[
 |b_{\rm res}(t,x,v)|\le C\langle v\rangle^a,
 \qquad
 \sup_{0\le u\le1}\mathbb E^{\rm res}_{t,x}
       |b_{\rm res}(t+u,X_u,V_u)|^p\le C_p.
 \tag{RLB8}
\]
We prove both claims without an assumed terminal density, coefficient
regularity, or approximation by free flight.

## 2. The exact residual law and the product likelihood

Mark the original genuine product channel \(g(v)r(y)dy\). Under the
FGT change of law, it has the constant intensity \(a_*r_g(y)dy\).
Let \(N_*\) count these marked events in the transformed full law.
The killed full transition before the first such event has total mass
\(e^{-a_*u}\), since its hazard is the deterministic constant \(a_*\).
Multiplying this killed transition by \(e^{a_*u}\) defines the
conservative residual family of RLB4. In particular, for every
nonnegative functional \(\Psi\) of the path through duration \(\ell\),
\[
 \mathbb E^{\rm res}_{t,x}\Psi
 =e^{a_*\ell}\mathbb E^g_{t,x,r_g}
       [\Psi;N_*(\ell)=0].
 \tag{RLB9}
\]
This identity retains the actual residual motion. A fixed exponential
waiting law does not make that motion free or independent of its phase.

The transformed full law started from \(r_g\) is the product-start tilt
of the original full law started from \(r\). Thus its density through
any bounded stopping age \(\tau\le\ell\le1\) is
\[
 \frac{g(V_\tau)}{a_*}
       \exp\left[-\int_0^\tau
          \mathcal V(t+u,X_u,V_u)du\right].
 \tag{RLB10}
\]
The killing likelihood in RLB9 has the corresponding stopping version
\(e^{a_*\tau}1_{\{N_*(\tau)=0\}}\). Consequently
\[
 \mathbb P^{\rm res}_{t,x}(E)
 \le B\,\mathbb P^{\rm old}_{t,x,r}(E)
 \quad\text{for events through any duration at most one},
 \tag{RLB11}
\]
with \(B=e^{a_*+C_M}\|g\|_\infty/a_*\). More precisely, before
discarding the endpoint factor, for any \(0\le P\le M\),
\[
 \sup_{\tau\le1}
 \mathbb E^{\rm res}_{t,x}\langle V_\tau\rangle^P
 \le\frac{e^{a_*+C_M}}{a_*}
       \|g(v)\langle v\rangle^P\|_\infty.
 \tag{RLB12}
\]
The supremum is over bounded age stopping times. In particular all
terminal and initial fourth moments used below are uniform. RLB12 is
a moment estimate under the changed residual law, not a claim that the
original natural receiver has a fourth moment.

## 3. Uniform short-time increment tails

The original even stable row gives, from every original starting phase,
\[
 \mathbb P^{\rm old}\left(
    \sup_{0\le u\le\ell}|V_u-V_0|>z\right)
       \le\min\{1,C\ell z^{-\sigma}\},
       \qquad z>0.
 \tag{RLB13}
\]
Here is the direct argument. The probability of a mark larger than
\(z/2\) is at most \(C\ell z^{-\sigma}\). Up to its first occurrence,
the remaining velocity increment is the compensated small-mark
martingale, because original increment evenness removes every annular
first-moment drift. Its predictable square bracket is at most
\(C\ell z^{2-\sigma}\). The maximal \(L^2\) inequality gives the
same \(C\ell z^{-\sigma}\) bound for crossing distance \(z\).
The argument is valid for all \(0<\sigma<2\); it does not require
an original first or second velocity moment.

The path domination RLB11 immediately yields
\[
 \mathbb P^{\rm res}_{t,x}\left(
    \sup_{0\le u\le\ell}|V_u-V_0|>z\right)
       \le C\min\{1,\ell z^{-\sigma}\}.
 \tag{RLB14}
\]
The residual generator itself is not even. Its tail estimate is obtained
from this specified original-law comparison, not by deleting its drift.

## 4. A uniform modulus for the quadratic Lyapunov observable

Set \(Z=|V_\ell-V_0|\). RLB12 gives \(\mathbb EZ^4\le C\), and
RLB14 gives \(\mathbb P(Z>z)\le C\min(1,\ell z^{-\sigma})\).
These two facts imply
\[
 \mathbb EZ^{4/3}\le C\ell^{2/3}.
 \tag{RLB15}
\]
For a proof that includes the potentially critical exponent without a
logarithmic case split, use the layer-cake integral. On \(0<z\le1\),
\(z^{-\sigma}\le z^{-2}\), and
\[
 \int_0^1z^{1/3}\min(1,C\ell z^{-2})dz\le C\ell^{2/3}.
\]
On \(z\ge1\), the two bounds give
\(\mathbb P(Z>z)\le\min(C\ell,Cz^{-4})\). Splitting at a fixed
constant times \(\ell^{-1/4}\) gives
\[
 \int_1^\infty z^{1/3}\min(C\ell,Cz^{-4})dz
       \le C\ell^{2/3}.
\]
Multiplication by \(4/3\) proves RLB15. Only constants change when
the splitting points lie outside the displayed intervals.

With \(\Phi(v)=\langle v\rangle^2=1+|v|^2\), Hölder's inequality
with exponents \(4/3\) and \(4\), followed by RLB12 and RLB15, gives
\[
 \begin{aligned}
 \mathbb E^{\rm res}_{t,x}|\Phi(V_\ell)-\Phi(V_0)|
 &\le \mathbb E[|V_\ell-V_0|(|V_\ell|+|V_0|)]\\
 &\le (\mathbb EZ^{4/3})^{3/4}
       (\mathbb E(|V_\ell|+|V_0|)^4)^{1/4}
 \le C\sqrt\ell.
 \end{aligned}
 \tag{RLB16}
\]
No already-proved quadratic jump bound is used in this step; it therefore
does not assume the conclusion RLB6.

## 5. The residual Lyapunov drift pays the full bracket

The reconstructed FGT estimates, with \(P=2\), are
\[
 A_t^g\Phi\le C-c\langle v\rangle^{M-m+2},
 \qquad a_2(t,x,v)\le C\langle v\rangle^{M-m+2}.
 \tag{RLB17}
\]
They apply because \(M>d+2>m\). The receiver has a finite second
moment. Removing its reset changes the first estimate by exactly
\[
 R_t\Phi=A_t^g\Phi-a_*\int\Phi(y)r_g(y)dy+a_*\Phi(v).
\]
Since \(M-m+2>2\), the positive \(a_*\Phi\) is absorbed in the
negative higher power after increasing the compact-set constant.
Combining with the second bound in RLB17 yields
\[
 \boxed{\qquad R_t\Phi\le C-c\,a_2(t,x,v).\qquad}
 \tag{RLB18}
\]
The right side deliberately contains the full rate RLB5. No favorable
negative term from a removed reset is being kept without payment.

Let \(\tau_n\) be the first exit from \(|V|<n\). Apply localized
Dynkin to \(\Phi\) up to \(\ell\wedge\tau_n\). Its exit overshoot
is integrable: from a bounded incoming ball the receiving kernel has
a finite second moment, and RLB12 independently gives a uniform
stopping-time moment. It follows that
\[
 c\,\mathbb E^{\rm res}_{t,x}
       \int_0^{\ell\wedge\tau_n}a_2(t+u,X_u,V_u)du
 \le C\ell+\mathbb E\Phi(V_0)
             -\mathbb E\Phi(V_{\ell\wedge\tau_n}).
 \tag{RLB19}
\]
The residual family is conservative by RLB9 and has finite càdlàg paths;
the exit times exhaust every compact time interval. The left side
increases to the full occupation integral. Fatou for the nonnegative
terminal values gives
\[
 c\,\mathbb E^{\rm res}_{t,x}\int_0^\ell a_2du
 \le C\ell+\mathbb E\Phi(V_0)-\mathbb E\Phi(V_\ell)
 \le C\ell+\mathbb E|\Phi(V_\ell)-\Phi(V_0)|.
 \tag{RLB20}
\]
RLB16 and \(\ell\le1\) prove RLB6. The localization passage uses only
Fatou in the indicated direction; it does not require an unproved
uniform integrability of the quadratic occupation itself.

In particular the compensated full jump integral of the residual
velocity has an \(L^2\) martingale part \(\mathcal M\) on this leg,
with
\[
 \mathbb E\operatorname{tr}\langle\mathcal M\rangle_\ell
 =\mathbb E\int_0^\ell\int|w|^2k^{\rm res}(t+u,X_u,V_u,dw)du
 \le C\sqrt\ell.
 \tag{RLB21}
\]
Compensation of large marks retains their full first-moment drift. The
next section bounds that drift explicitly.

## 6. Full residual drift and its source-start moments

The transformed full compensated drift is
\[
 b_g(t,x,v)
 =\int_{|w|\le1}wq(t,x,v,w)
       \left[\frac{g(v+w)}{g(v)}-1\right]\nu(dw)
   +\int_{|w|>1}wq(t,x,v,w)\frac{g(v+w)}{g(v)}\nu(dw).
 \tag{RLB22}
\]
The first integral is uniformly bounded for fixed \(M\), as in FGT8.
For the second, suppose \(R=|v|\ge4\). On
\(1<|w|\le R/2\), the ratio is at most \(C_M\); the integral of
\(|w|\nu(dw)\) grows at most like \(R^{1-\sigma}\) for
\(\sigma<1\), \(\log R\) for \(\sigma=1\), and a constant for
\(\sigma>1\). Each is bounded by \(CR^a\), with \(a\) from RLB7.

On \(|w|>R/2\), use \(m>1\) to obtain
\[
 \frac1{g(v)}\int_{|w|>R/2}|w|^{1-m}g(v+w)dw
 \le \frac{CR^{1-m}}{g(v)}\int g(y)dy
 \le CR^{M-m+1}.
 \tag{RLB23}
\]
Bounded \(v\) is handled by the positive compact lower bound for \(g\)
and the integrable receiving tail. Since \(r_g\) is even with zero mean,
removing the reset adds exactly \(+a_*v\) to this drift:
\[
 b_{\rm res}=b_g+a_*v.
 \tag{RLB24}
\]
As \(a>1\), this proves the pointwise part of RLB8. It includes all
large marks and the reset compensation with its actual sign.

For \(1<p\le p_*\),
\[
 \sup_{t,x,v}g(v)|b_{\rm res}(t,x,v)|^p
       \le C\sup_v\langle v\rangle^{-M+pa}<\infty.
 \tag{RLB25}
\]
At a deterministic elapsed time \(u\le1\), use the full product
likelihood RLB10, the no-reset factor, and the lower potential bound
**before** discarding \(g(V_u)\). This gives
\[
 \mathbb E^{\rm res}_{t,x}|b_{\rm res}(t+u,X_u,V_u)|^p
 \le\frac{e^{(a_*+C_M)u}}{a_*}
       \sup_{t',x',v}g(v)|b_{\rm res}(t',x',v)|^p
 \le C_p.
 \tag{RLB26}
\]
It proves the remaining part of RLB8. In particular the full drift is
age integrable. The exact residual semimartingale identity on the leg is
\[
 V_u-V_0=\int_0^u b_{\rm res}(t+a,X_a,V_a)da+\mathcal M_u.
 \tag{RLB27}
\]
Neither its drift nor its quadratic rate has been set to zero or replaced
by the corresponding constant-coefficient quantity.

## 7. Conditional use at fresh sources and scope

All estimates are uniform over deterministic \((t,x)\). The common
strong Markov property therefore permits their use after an actual
source, conditional on the past **before drawing its independent new
velocity**. Integrating over any finite spatial birth measure of mass
\(p\) multiplies the displayed right sides by \(p\). The immutable
native tag is harmless because the future common law is unchanged
conditional on the current phase.

For a different fixed product-start receiver \(\eta\), the same proof
works with initial transformed receiver \(\eta g/a_\eta\), where
\(a_\eta=\int\eta g>0\). The constants replace the first normalizer
\(a_*\) by \(a_\eta\); the removed reset and its receiver remain
\(a_*\) and \(r_g\). In particular this covers the original first
source receiver \(r_0\) when needed. It does not yield a uniform claim
over arbitrary fixed starting velocities.

RLB6 is a genuine vanishing short-leg bracket estimate under the actual
source-start residual dynamics. RLB8 gives a uniform source-start
\(L^p\) drift estimate for some \(p>1\) in every target parameter
tuple. Passing these estimates through an accelerated renewal system
requires its own count, time scaling, native-error and limit arguments;
none is claimed here. No common spatial minorant or Hölder resolution
has yet been established.

## 8. Exact source and audit map

- FGT, `fast_student_ground_state_native_transfer_and_jump_moments.md`,
  frozen blob `fae39520f1f63fe17a4e092914784ccfa9e8b9be`.
  Root's independent audit is
  `../audits/root_audit_fast_ground_state_and_full_jump_bracket.md`,
  blob `e90ec477b6f2886374e38c06f4bc840e093b1900`.
  RLB uses its lower potential, actual product likelihood, full
  transformed kernel, and pointwise Lyapunov and quadratic-rate bounds.
- The short-time strategy was proposed by root after inspecting FGT.
  The full residual drift exponent and its renewal use were also
  proposed independently by `/root/old_prior_current`; RLB22--26
  reconstruct the necessary convolution and likelihood estimates.
- BPS, `unweighted_ballistic_projection_native_faces_and_scalar_current.md`,
  contains the earlier original stable maximal-tail argument in its
  Section 2. RLB13 reproduces that argument and states exactly where
  original evenness is used. No new original-law moment is inferred.

Next executable action: independently audit the product/no-reset law,
the Fatou direction in RLB20, and the full-drift compensation before
using RLB6 and RLB8 in the accelerated source-renewal calculation.
