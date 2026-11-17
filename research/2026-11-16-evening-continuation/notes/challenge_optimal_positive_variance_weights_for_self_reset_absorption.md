# Optimal positive variance weights for the self-reset transport absorption

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: **PVW26**, version 1.
Status: sharp auxiliary weight criterion, with a scoped actual-law test.
Signed or time-dependent potentials are not covered.

VSA's uniform variance average is not the only positive average that uses
the true reset to pay the velocity Fisher factor. An inverse-gamma
variance law makes its spatial factor constant. The same scalar
absorption criterion forces nonnegligible mass at small variances, so
VFW's actual fast write cannot be removed merely by optimizing positive
variance weights within this mechanism.

## 1. Exact ordinary-law notation

Keep VSA's ordinary population, its actual self-reset of rate \(a_*>0\),
raw Student position noise of width \(\epsilon\), and Gaussian raw
velocity noise of covariance \(bI\). The variance is revealed.
At fixed physical time and fixed observation parameters, write
\[
 r_b,\quad r_X,\quad q_b=r_X-r_b,\quad J_b,\quad I_{x,b},I_{v,b}
\]
exactly as in VSA. The proved identities are
\[
 T_b=2b\int m_b\nabla_yu_b\cdot\nabla_zu_b,\qquad
 S_b=-a_*(q_b+J_b),
\]
\[
 I_{v,b}=\partial_b r_b=-\partial_bq_b,\qquad
 I_{x,b}\le p^2\epsilon^{-2}r_b.                       \tag{PVW1}
\]
The complete residual physical velocity current is still separate.

Let \(w(b)\,db\) be a probability measure on \((0,\infty)\), independent
of the actual latent variables and fixed along the physical interval.
Here \(w\ge0\) is a Lebesgue density; atoms are not included in the
criterion below and would require their own endpoint terms.
Put
\[
 F(b)=\int_0^b w(s)\,ds,\quad
 R_w=\int_0^\infty w(b)r_b\,db,\quad
 Q_w=\int_0^\infty w(b)q_b\,db,\quad
 J_w=\int_0^\infty w(b)J_b\,db.                       \tag{PVW2}
\]
The observer is explicitly told \(b\), so \(R_w\) is an actual Bayes
risk. No hidden-mixture posterior is inserted.

## 2. General scalar absorption criterion

Fix \(0<\theta<1\). Suppose a nonnegative locally absolutely continuous
function \(v(b)\) satisfies
\[
 v(0)=0,\qquad v'(b)\le\theta a_*w(b)\quad\hbox{a.e.},
\qquad
 w(b)b^2\le K v(b)\quad\hbox{a.e.}                     \tag{PVW3}
\]
for some \(K>0\), with \(v(0)=0\) interpreted as its limit at zero.
Zero-weight sets are interpreted by continuity.
In particular
\[
 0\le v(b)\le\theta a_*F(b)\le\theta a_*.
                                                               \tag{PVW4}
\]
Young's inequality, pointwise in \(b\), gives
\[
 w(b)T_b
 \le \frac{w(b)^2b^2}{v(b)}I_{x,b}
                        +v(b)I_{v,b}
 \le K w(b)I_{x,b}+v(b)I_{v,b}.                       \tag{PVW5}
\]
Where \(v=w=0\), take the first term as zero.

The upper variance boundary is legitimate. Indeed Gaussian velocity
noise with \(b\to\infty\), after rescaling its observed coordinate by
\(\sqrt b\), loses its velocity information. The total-variation
comparison with an independent standard Gaussian is bounded by
\[
 E\min(2,C|V|/\sqrt b)\longrightarrow0.
\]
This holds for the joint law with \(I,Y\) retained. Bounded-loss
continuity therefore gives \(r_b\to r_X\), or \(q_b\to0\).
The existing actual first-moment scope suffices, although dominated
convergence only needs tight finite \(V\). At \(b=0\), \(q_b\) is bounded
and \(v(b)\to0\). Thus
\[
 \int_0^\infty v(b)I_{v,b}\,db
   \le\theta a_*\int_0^\infty F(b)I_{v,b}\,db
   =\theta a_*Q_w.                                   \tag{PVW6}
\]
The last equality keeps the endpoints \(-[Fq]_0^\infty=0\).
For the general \(v\) itself, the exact finite-interval formula is
\(\int_\delta^R v I_v=-[vq]_\delta^R+\int_\delta^R v'q\).
Both \(vq\) endpoints vanish as \(\delta\downarrow0,R\uparrow\infty\),
but no unstated absolute integral of \(v'q\) is needed: the comparison
with the nonnegative derivative of \(F\) proves PVW6 directly.

Combining PVW1,5,6 gives
\[
 \boxed{\quad
 \int_0^\infty w(b)[T_b+S_b]\,db
 \le \frac{p^2K}{\epsilon^2}R_w
                 -(1-\theta)a_*Q_w-a_*J_w .
 \quad}                                               \tag{PVW7}
\]
The reset and its incoming refit are from the SAME ordinary population.
There is no reset-rate acceleration in this inequality.

## 3. Equality in the weight criterion: inverse-gamma variance

Let
\[
 s=\theta a_*K,\qquad
 F_s(b)=e^{-s/b},\qquad
 w_s(b)=s\,b^{-2}e^{-s/b},\qquad
 v_s(b)=\theta a_*F_s(b).                              \tag{PVW8}
\]
Then \(w_s\) integrates to one, \(v_s'=\theta a_*w_s\), and
\[
 \frac{w_s(b)b^2}{v_s(b)}=K                           \tag{PVW9}
\]
for every \(b>0\). Thus PVW7 applies with exactly constant spatial
factor \(K\), rather than the endpoint estimate \(b\le B\) used in VSA.

This is an inverse-gamma law of shape one for the REVEALED Gaussian
variance. Its mean variance is infinite; no mean-variance assumption
is needed in PVW5--7. The risk and the source losses are bounded,
\(v_s\) is bounded, and the variance Fisher integral in PVW6 is finite.
The resulting averaged transport integral is absolutely controlled by
the same Young bound. One is not differentiating an unspecified
unobserved Student-mixture likelihood.

Taking \(K=C_0\epsilon^2\), with \(C_0\) fixed, makes PVW7 a uniform
linear transport/source clock and retains a fixed fraction of the
actual reset damping. Product-birth and fine-face properties remain
exactly those of VSA: at a true product birth \(R_w=r_X\), and at every
later time \(0\le R_w\le r_X\).

## 4. Every admissible positive weight has small-variance mass

The criterion PVW3 itself forces a sharp CDF bound. Combining its two
inequalities gives, wherever \(F>0\),
\[
 b^2 F'(b)\le\theta a_*K F(b).
                                                               \tag{PVW10}
\]
For \(0<b<B\), integration yields
\[
 \log F(B)-\log F(b)
       \le\theta a_*K(1/b-1/B).
\]
Let \(B\to\infty\), using \(F(B)\to1\). Hence
\[
 \boxed{\qquad
 F(b)\ge e^{-\theta a_*K/b}\quad(b>0).
 \qquad}                                               \tag{PVW11}
\]
If \(F(b)=0\) at a positive \(b\), the same differential inequality
and Gronwall would keep \(F\) zero at all later finite values,
contradicting its total mass one. This also justifies the logarithm
in the preceding argument.

The inverse-gamma choice PVW8 attains equality at every \(b\), so
PVW11 is sharp within the displayed scalar Young/variance criterion.
In particular a uniform transport clock \(K\le C_0\epsilon^2\)
forces
\[
 P_w(b\le c\epsilon^2)
       \ge e^{-\theta a_*C_0/c}>0
                     \quad\hbox{for every fixed }c>0. \tag{PVW12}
\]
This is a statement about this positive-weight mechanism. It is not
a necessary condition for every conceivable proof of a transport
estimate and does not cover signed weights or extra potentials.

## 5. The actual fast-write calibration survives every such weight

Use the SAME fixed \(\sigma>1\), same common full natural row,
full Student product receiver, pure spatial colors, and actual time
\(T\epsilon^\sigma\) in VFW26. Its initial raw-position noisy risk
is \(r_*>0\), and every positive variance average has precisely that
same initial risk.

For \(b/\epsilon^2\le c\), VFW's bounded predictor based on
\(\cos(Z/\epsilon)\) has limiting improvement at least
\[
 4m(T)^2J_*e^{-c}.
\]
For the other revealed variances use the position-only predictor.
The error in the finite actual experiment is uniform for
\(b/\epsilon^2\in[0,c]\), and the position-only comparison is uniform
on the complementary branch. Thus, for a family \(w_\epsilon\) obeying
PVW3 with \(K_\epsilon\le C_0\epsilon^2\),
\[
 \liminf_{\epsilon\downarrow0}
 \left[R_{w_\epsilon}(0)
              -R_{w_\epsilon}(T\epsilon^\sigma)\right]
 \ge 4m(T)^2J_*e^{-c-\theta a_*C_0/c}>0.               \tag{PVW13}
\]
No convergence of the variance laws themselves is required.

On that same interval PVW7 bounds the integrated transport/self-reset
contribution by \(C T\epsilon^\sigma\), which vanishes. Hence the
complete residual velocity current still has a fixed positive signed
integral, exactly as in VFW25. Choosing the inverse-gamma average,
or another positive average satisfying the same uniform scalar
absorption criterion, does not eliminate this missing current.
Its full signed time integral is read first at finite positive
variance bounds and then by the endpoint-risk identity, as in VFW24.
PVW5--7 pay the transport and source limits. This is not a claim that
each unaveraged zero-variance collision current is absolutely integrable.
All original natural physical marks remain present.

This is an actual short-time necessity test, not a fixed-future native
counterexample. A signed coefficient-aware potential, a time-dependent
weight with its derivative retained, or a bound that uses the full
native future-fidelity premises remains outside PVW's exclusion.

## 6. Sources and scope

- VSA26 v1, challenge_velocity_noise_average_and_actual_self_reset_transport_bound.md,
  blob 00dcd96b05902b1d29efdff39286fe677b237974: exact currents,
  Fisher convention, Student score, true source and face scope.
- VFW26 v1, challenge_product_born_fast_write_tests_velocity_variance_potentials.md,
  blob 2cb94ce690245288a030beade13c8c5ea1bd4d82: the actual
  full-tail natural-law calibration and its uniform bounded predictor.
- XVW, blob 8ffe8ae0b42bb625c41d5dd6ddc4844e228ff194:
  inherited full-kernel fast-writing mechanism, credited in VFW.

The scalar weight optimization was derived while testing the parent's
request for a variance-scale potential. It gives a positive extension
of VSA and a sharp limitation of this particular positive averaging
method. It does not claim to classify nonlinear or signed information
potentials, and it does not resolve the unrestricted target.
