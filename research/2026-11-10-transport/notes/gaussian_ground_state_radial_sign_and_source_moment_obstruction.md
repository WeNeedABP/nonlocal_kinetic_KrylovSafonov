# Gaussian ground states: radial sign and a source-moment obstruction

Date: 2026-11-10 UTC. Author: `/root/transport_alternative`.
Abbreviation: **GMO**.
Status: auxiliary identities and a precise source-moment obstruction;
independent audit requested. No target counterexample is claimed.

This tests whether replacing FGT's faster polynomial weight by a Gaussian
removes the remaining occupation or covariance barrier. With the same
natural product receiver, it does not improve the available drift
integrability. It gives a transparent inward sign, but that sign already
holds for the radial decreasing polynomial weight. The exact tradeoff is
recorded below rather than treating another change of law as closure.

## 1. Gaussian potential and the actual changed law

Let \(m=d+\sigma>1\), \(0<\sigma<2\), and use the original even row
\(\lambda\le q(t,x,v,w)=q(t,x,v,-w)\le\Lambda\) against
\(\nu(dw)=|w|^{-m}dw\). Fix \(B>0\) and put
\[
 g(v)=c_B\exp\left(-\frac{|v|^2}{2B^2}\right).
 \tag{GMO1}
\]
Choose the positive amplitude \(c_B\) small enough that \(g\) lies below
the natural incoming factor \(\epsilon r\), where
\(r(v)=c_m\langle v\rangle^{-m}\). This is possible because the ratio
of a Gaussian to that Student density is bounded. Thus
\(g(v)r(y)dy\) is a genuine marked original product channel.

The exact centered ratio is
\[
 \frac{\delta_w^2g(v)}{g(v)}
 =2\left[e^{-|w|^2/(2B^2)}
             \cosh\left(\frac{v\cdot w}{B^2}\right)-1\right]
 \ge-2\left(1-e^{-|w|^2/(2B^2)}\right).
\]
Consequently the potential satisfies
\[
 \frac{L_qg}{g}\ge-C(d,\sigma)\Lambda B^{-\sigma}.
 \tag{GMO2}
\]
It is locally bounded in velocity. The bounded-likelihood argument of
FGT therefore applies: the positive martingale
\(g(V_u)g(V_0)^{-1}\exp[-\int_0^u(L_qg/g)]\) gives a conservative
common changed family. Its full jump kernel is
\[
 k^g(v,dw)=q(v,w)\frac{g(v+w)}{g(v)}\nu(dw).
 \tag{GMO3}
\]
The natural source becomes the constant reset with
\(a_* =\int rg\) and receiver \(r_g=rg/a_*\). Product-start path
domination and the integrable-count trace extension remain legal.

There is no uniform-in-velocity small-mark ratio bound here:
\(g(v+w)/g(v)=\exp[-v\cdot w/B^2-|w|^2/(2B^2)]\).
The changed row must be kept as it stands. GMO does not infer a
globally stable-comparable row from GMO2.

## 2. The full drift has an exact inward sign

Its fully compensated first-moment drift is the convergent paired integral
\[
 b_g(t,x,v)
 =-\int wq(t,x,v,w)e^{-|w|^2/(2B^2)}
           \sinh\left(\frac{v\cdot w}{B^2}\right)\nu(dw).
 \tag{GMO4}
\]
Near zero the integrand is of quadratic order in \(w\); at infinity
the Gaussian factor shifted by the fixed \(v\) gives integrability.
Both the compensated small marks and the full large-mark first moment
are included. In particular
\[
 v\cdot b_g
 =-\int q e^{-|w|^2/(2B^2)}(v\cdot w)
                   \sinh(v\cdot w/B^2)\nu(dw)
 \le-c(d,\sigma)\lambda B^{-\sigma}|v|^2.
 \tag{GMO5}
\]
The last inequality uses \(z\sinh z\ge z^2\) and the isotropic
second moment of the Gaussian-tempered stable measure. Equivalently,
\(b_g=-\mathsf A_g(v)v\) for a positive symmetric matrix obtained by
replacing \(\sinh z\) by \(z(\sinh z/z)\) in GMO4.

The sign itself is not a new Gaussian mechanism. For **every radial
decreasing positive weight** \(h\), whenever the paired integral is
defined, original increment evenness gives
\[
 v\cdot b_h(v)
 =\frac1{2h(v)}\int q(v,w)(v\cdot w)
       [h(v+w)-h(v-w)]\nu(dw)\le0.
 \tag{GMO6}
\]
Indeed \(|v+w|^2-|v-w|^2=4v\cdot w\), so the two factors in the
integrand have opposite signs. This includes FGT's faster Student.
After removal of the centered constant reset, the full residual drift
is \(b_{\rm res}=b_g+a_*v\), with the actual positive correction.

## 3. Exact large-velocity asymptotics in an admissible constant row

Take the actual constant original row \(q\equiv q_0\in[\lambda,\Lambda]\).
This already supplies a legitimate test of a proposed universal moment
estimate. Write \(G=\int g(y)dy\), and let \(v=Re\) with \(|e|=1\).
Then
\[
 g(Re)b_g(Re)
       =-q_0G\,e\,R^{1-m}(1+o(1)),
 \qquad
 g(Re)a_2(Re)=q_0G\,R^{2-m}(1+o(1)),
 \tag{GMO7}
\]
where \(a_2(v)=\int|w|^2k^g(v,dw)\). In the vector formula,
\(o(1)\) means a vector error of norm tending to zero after division
by the displayed magnitude. Rotation invariance makes it uniform in \(e\).

For the drift, multiply GMO3 by \(g(v)\) and set \(y=v+w\):
\[
 g(v)b_g(v)=q_0\operatorname{P.V.}
      \int(y-v)|y-v|^{-m}g(y)dy.
\]
On \(|w|\le R/4\), pair the integrand in \(w,-w\). The gradient of
\(g\) along the segment is bounded by a polynomial in \(R\) times
\(e^{-cR^2/B^2}\); integration of \(|w|^2\nu\) gives an exponentially
small term. On \(|w|>R/4\), division by \(R^{1-m}\) leaves a bounded
kernel because \(m>1\), converging at each fixed \(y\) to \(-e\).
Dominated convergence against \(g(y)dy\) proves the first formula.

For the quadratic rate,
\(g(v)a_2(v)=q_0\int|y-v|^{2-m}g(y)dy\). The near-\(v\) portion is
again exponentially small and integrable because \(\sigma<2\).
On the complement use a constant bound after scaling if \(m\ge2\),
or \(C(1+|y|^{2-m})\) if \(m<2\). Both are integrable against the
Gaussian and yield the second formula. The added residual drift
\(a_*v\) is negligible relative to the first asymptotic.

For general original even \(q\) the drift upper bound
\[
 g(v)|b_{\rm res}(t,x,v)|\le C\langle v\rangle^{1-m}
 \tag{GMO8}
\]
still holds. Split the paired integral at \(|w|=|v|/2\) as above;
the near piece is exponentially small, and the far piece is bounded
by \(C|v|^{1-m}\int g\). The reset correction is smaller. The inward
radial component is bounded below in magnitude by the constant-row
component with coefficient \(\lambda\), since the integrand in
\(-v\cdot b_g\) is nonnegative before multiplying by \(q\).
Thus the large-velocity order in GMO7 is not an artifact of a tangential
cancellation, although the constant row alone suffices below.

## 4. The natural source loses every drift \(L^p\), \(p>1\)

Start the changed full or residual law from its genuine receiver
\(V_0\sim r_g=rg/a_*\). For the constant row, GMO7 gives
\[
 \boxed{\qquad
  \int |b_{\rm res}(v)|^p r_g(v)dv=\infty
                 \quad\text{for every }p>1.
 \qquad}
 \tag{GMO9}
\]
Indeed the radial integrand is comparable at infinity to
\[
 e^{(p-1)R^2/(2B^2)}
          R^{d-1-m+p(1-m)},
\]
which is not integrable for any \(p>1\). This is an actual source-start
moment failure, not a lack of a convenient estimate. In the constant row
the drift is continuous and the residual paths are right-continuous.
Fatou therefore also rules out a uniform finite bound over positive
ages approaching zero, even if age zero is removed from the supremum.

The first moment is finite because its radial integrand is comparable
to \(R^{-d-2\sigma}\), and \(d+2\sigma>1\). More precisely,
\[
 \int |b_{\rm res}(v)|
       [\log(e+|b_{\rm res}(v)|)]^\alpha r_g(v)dv<\infty
 \quad\Longleftrightarrow\quad
 \alpha<\frac{d+2\sigma-1}{2},\qquad \alpha\ge0,
 \tag{GMO10}
\]
in the constant-row example. At equality the radial integral is
logarithmically divergent. This follows from
\(\log|b_{\rm res}(Re)|\sim R^2/(2B^2)\) in GMO7.

There remains a uniform, weaker source-start drift uniform-integrability
bound for the general row. From GMO8,
\[
 \sup_{t,x,v}g(v)|b_{\rm res}(t,x,v)|
       [\log(e+|b_{\rm res}(t,x,v)|)]^\alpha<\infty
 \quad\text{if}\quad 0<\alpha\le\frac{m-1}{2}.
 \tag{GMO11}
\]
The product likelihood and the no-reset factor, kept with their endpoint
\(g\), transfer this bound to every residual source-start age in a fixed
bounded interval. Thus GMO9 does not make the Gaussian change of law
invalid or eliminate all drift compactness. It does show that Gaussian
weight alone cannot improve RLB's genuine \(L^p\) estimate for some
\(p>1\); it loses that estimate while retaining only an Orlicz substitute.

## 5. An instantaneous quadratic-rate obstruction survives

The second asymptotic in GMO7 gives the exact constant-row criterion
\[
 \boxed{\qquad
 \int a_2(v)r_g(v)dv<\infty
        \quad\Longleftrightarrow\quad d+2\sigma>2.
 \qquad}
 \tag{GMO12}
\]
The radial integrand is \(R^{1-d-2\sigma}\). In particular in dimension
one and \(\sigma\le1/2\), the full source-start instantaneous quadratic
rate is infinite. Removing the finite reset subtracts only a finite
source-averaged quadratic rate and cannot repair the divergence.

This does not contradict a finite or vanishing **time-integrated** jump
budget. Very large velocities can have very short residence times under
the changed law. It does forbid replacing RLB's per-leg occupation proof
by a uniform bound for this instantaneous rate in the unrestricted tuple.
The natural source factor cancels the incoming ground state in this
calculation; faster decay of that weight alone does not cure the problem.

## 6. Exact scope and reopening condition

Gaussian potential control and the radial sign are valid, but neither
supplies the missing strong spatial occupation compactness or a native
covariance estimate. The inward sign is already present for FGT's
polynomial weight; the natural-source drift \(L^p\) interface becomes
strictly worse, and the small-order instantaneous bracket obstruction
survives. These are scoped statements about the proposed improvement,
not counterexamples to the original classical Hölder target or to all
possible Gaussian-based arguments.

Changing the fixed source receiver is a distinct option. For example a
Gaussian receiver \(\rho_A(v)\propto e^{-|v|^2/(2A^2)}\), with the same
ground state \(g_B\), would make the birth drift \(L^p\) integral finite
when \(p<1+B^2/A^2\). Such a source can be placed below the original row
after scaling its incoming factor. This observation changes the receiver
premise and does not establish a later-age or full occupation estimate.
It should only reopen this branch if that changed source removes a
specified remaining obligation.

## Evidence map

- FGT, `fast_student_ground_state_native_transfer_and_jump_moments.md`,
  blob `fae39520f1f63fe17a4e092914784ccfa9e8b9be`, with root audit
  `e90ec477b6f2886374e38c06f4bc840e093b1900`, supplies the lower-potential
  likelihood principle and the integrable-count trace extension.
- RLB, `source_start_residual_small_time_bracket_and_drift_moments.md`,
  blob `c44860608dfb7f2ea970a4f48432859ea3b15ba7`, with root audit
  `8eda4a2d68bff839c903c4fa5f19a3d6d181cad4`, supplies the exact
  constant-reset residual law and the polynomial drift interface being
  tested. GMO reconstructs the Gaussian-specific formulas directly.
- The Gaussian potential test was proposed by root. No external theorem
  beyond the already stated common-process inputs is used here.
