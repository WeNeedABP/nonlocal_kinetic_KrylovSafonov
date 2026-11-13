# Bounded nonlinear polynomial predictors and the exact receiving defect

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **BTR**, version 1.
Status: proved auxiliary approximation and current identities, with a
pointwise calibration. Independent audit requested. No native integrated
defect estimate or target resolution is claimed.

This note takes up the exact JBP gate. Smooth saturations of polynomials,
and bounded rational quotients, remove the polynomial-density obstruction.
They preserve JBP's ballistic cancellation. They do NOT preserve SPC's
uniform pointwise physical estimate. The complete additional term can be
written either as an overflow receiving current or as a frozen
high-frequency residual. All physical marks are kept.

## 1. The same actual experiment, with a larger predictor class

Use exactly JBP v1: the original common-time first-source population
M_t, hidden birth S, t=T-tau, independent Y and Gaussian Z, and
\[
 F=X_t+\tau V_t+\epsilon Z,\qquad D=V_t-Y,
\]
\[
 d\mathcal N
   =a_0^{-1}g(V_t)h(F)\,d(M_t\otimes\rho\otimes\varphi),
 \qquad g(v)=e^{-\langle v\rangle^\beta},\
 h(f)=e^{-\langle f\rangle^\beta},\quad 0<\beta<1.
 \tag{BTR1}
\]
All hypotheses, true source conventions, and full original continuation
are unchanged. We change only the class of predictors of the binary I.

Let C_delta:R->[0,1] be a smooth bounded saturation satisfying
\[
 \sup_r|C_\delta(r)-[r]_0^1|\le\delta,
\]
where [r]_0^1=max(0,min(1,r)). Such functions exist by smoothing the
Lipschitz clipping function. Every fixed derivative of C_delta is bounded.

Consider all finite predictors C_delta(P(F,D)), with P a joint polynomial,
and delta tending to zero along a fixed sequence. Their union is dense
among [0,1]-valued functions in L2 of EVERY finite Borel measure on the
joint observation space.

To prove this, first choose a compact set whose complement has small
measure. Approximate a given [0,1]-valued measurable function there in
L2 by a continuous [0,1]-valued function. Polynomial approximation on
that compact set, followed by the 1-Lipschitz clipping operation, gives
the required approximation there. Both the target and the clipped
predictor are bounded by one, so the complement costs only its measure.
Finally replace clipping by C_delta and let delta decrease. The usual
regularity of finite Borel measures and polynomial approximation on
compact boxes suffice. No tail moment-determinacy premise enters.

A fully rational alternative, allowing scalar or finite vector polynomial
blocks and reading each square as its squared norm, is
\[
 \Phi_{P_0,P_1,\delta}
   ={P_1^2+\delta\over P_0^2+P_1^2+2\delta},
       \qquad \delta>0.                                  \tag{BTR2}
\]
It is smooth, lies in (0,1), and its denominator is globally at least
2delta. Approximate sqrt(1-u) and sqrt(u) on the same compact box by
P_0 and P_1, then let delta decrease. The same bounded-tail argument
proves density for this rational class.

Thus the exact JBP closure defect disappears for these enlarged classes.
This is an approximation statement, not a physical-current estimate.

## 2. The finite-class envelope still has no transport current

For complete envelope legality, restrict first to a finite polynomial
degree, a compact set of coefficients, and a fixed positive saturation
or denominator parameter. Include the constant predictor 1/2.
Write the predictor as Phi_theta(F,D), with theta in that compact set,
and let
\[
 \mathcal E_{\mathcal C}(T,\tau)
    =\min_\theta E_{\mathcal N}|I-\Phi_\theta(F,D)|^2.
 \tag{BTR3}
\]
At each fixed parameter stage the complete original tests
\[
 v\longmapsto
  \widehat g(v)\,
   |i-\Phi_\theta(x+\tau v+\epsilon Z,v-Y)|^2,\qquad
 \widehat g(v)=g(v)h(x+\tau v+\epsilon Z),
\]
and their first two v derivatives are bounded uniformly in x,v,Z and
theta by a polynomial in Y. Saturation derivatives are bounded, and
rational denominators stay away from zero; the remaining derivatives
have at most polynomial growth. The two subexponential weights absorb
that growth. The same bounds justify the literal source integral.

All these predictors depend only on the same ballistic coordinates:
\[
 (\partial_\tau-v\cdot\nabla_x)F=0,\qquad
 (\partial_\tau-v\cdot\nabla_x)D=0.
\]
There is no transport or copy-scale term. At a differentiability point
of the minimum in BTR3, the envelope theorem gives
\[
 \mathcal E_{\mathcal C}'
  =E_{\mathcal N}\!\left[
       -\widehat g(V)^{-1}
        L_q\{\widehat g(i-\widehat\Phi)^2\}(V)\right]
     -1_{(a,b)}(T-\tau)\mathcal S_{\Phi,T},                \tag{BTR4}
\]
for an active minimizer, where
\[
 \widehat\Phi(v)=\Phi_\theta(x+\tau v+\epsilon Z,v-Y)
\]
and S_Phi is the SAME literal weighted birth loss.

One elementary justification for this envelope statement is to compare
the minimum at tau and tau+h using minimizers at the two times.
Compactness supplies converging minimizing subsequences, while the
fixed-stage derivative bounds give uniform differentiation under the
integrals. This proves local Lipschitz regularity and the displayed
formula at almost every differentiability point. If several minimizers
are active there, their parameter-time derivatives agree. No invertible
polynomial moment matrix is needed.

The old quadratic polynomial normal equations have changed. At an
interior smooth minimizer the actual equations are
\[
 E_{\mathcal N}
   [(I-\Phi_\theta)\partial_{\theta_j}\Phi_\theta]=0.
 \tag{BTR5}
\]
For saturation these contain C_delta'(P) times a polynomial, not the
unweighted polynomial basis. One must not substitute the old polynomial
orthogonality relations.

At physical birth t=a the population is zero, so E_C(T,T-a)=0.
The source lower bound JBP15 holds for EVERY measurable predictor
and hence still holds for S_Phi. Taking nested finite unions while enlarging the compact coefficient
sets, degrees, and saturation resolution makes the fixed-time risks
decrease to the unrestricted Bayes risk. Monotone convergence also
permits this approximation on any fixed finite T interval and fine
face. Thus the fine and source faces are compatible. The sole new
obligation is the complete physical current in BTR4.

## 3. Exact clipping identity: the discarded receiving overflow returns

For any scalar polynomial P and any scalar transformation C for which
the indicated generators exist, put
\[
 d_i(P)=(i-P)^2-(i-C(P))^2 .
\]
There is the exact COMPLETE identity
\[
 \boxed{\quad
 -\widehat g^{-1}L_q[\widehat g(i-C(P))^2]
   =-\widehat g^{-1}L_q[\widehat g(i-P)^2]
      +\widehat g^{-1}L_q[\widehat g\,d_i(P)] .
 \quad}                                                  \tag{BTR6}
\]
It is linearity of the original generator, before any reaction split.
In particular its large-mark part is not discarded.

For hard clipping C(r)=[r]_0^1 and i in {0,1}, d_i>=0 everywhere.
At a sender where 0<P(v)<1, d_i(P) vanishes in a neighborhood of v.
There the extra term in BTR6 is exactly
\[
 \widehat g(v)^{-1}L_q[\widehat g\,d_i(P)](v)
   =\int_{\mathbb R^n}
          \widehat Q(v,w)d_i(P(v+w))\,\nu(dw)\ge0,
 \qquad
 \widehat Q(v,w)=q(v,w){\widehat g(v+w)\over\widehat g(v)}.
 \tag{BTR7}
\]
This is a full receiving integral. It includes marks below and above
one. It is finite for each polynomial and fixed sender, since it
vanishes near that sender and the receiving ground absorbs the
polynomial tail.

Hard clipping may fail to produce a classically admissible loss at a
threshold sender. BTR7 is asserted only away from those thresholds.
The smooth classes in Sections 1--2 give the legal global envelope.
Their BTR6 is always exact, but d_i need not be nonnegative in the thin
rounding intervals. Uniform closeness of a smooth saturation to hard
clipping does NOT imply smallness of its stable generator.

SPC pays its uniform small-generator estimate partly with the negative
large receiving loss of the UNCLIPPED polynomial. BTR7 restores exactly
the overflow removed from that loss. It cannot be silently retained
as a negative debit after replacing P by its saturation.

## 4. A quadratic saturated family defeats the uniform pointwise extension

Fix any 0<sigma<2 and any dimension n. Take the constant original even
row q_0>0, sender v=0, label i=0, and a centered product ground
\[
 G(v)=e^{-\langle v\rangle^\beta}
       e^{-\langle\tau v\rangle^\beta},\qquad \tau\ge0
\]
at one fixed tau. Then G(v)<=G(0), G is smooth, and G(0)>0.

Choose 0<a<1, and a smooth bounded function C with C(r)=0 for r<=0,
C(r)=r on a neighborhood of a, and 0<=C(r)<=a for r<=a.
It can be extended smoothly and boundedly above a. Put
\[
 P_N(v)=a-N|v|^2,\qquad
 f_N(v)=C(P_N(v)).
\]
The underlying polynomial degree is only TWO. At the sender,
f_N(0)=a, while f_N is supported in |v|<sqrt(a/N).

With delta_N=N^(-1/2), direct rescaling of the ORIGINAL full generator
gives
\[
 \begin{split}
 -{1\over G(0)}L_{q_0}[G f_N^2](0)
  &=q_0 N^{\sigma/2}
     \int {a^2-[G(\delta_N z)/G(0)]
                         C(a-|z|^2)^2\over |z|^{n+\sigma}}\,dz\\
  &=c_{a,C,n,\sigma}N^{\sigma/2}
                       +o(N^{\sigma/2}),                \tag{BTR8}\\
 c_{a,C,n,\sigma}
  &=q_0\int {a^2-C(a-|z|^2)^2\over|z|^{n+\sigma}}\,dz>0.
 \end{split}
\]
Near zero C(a-|z|^2)=a-|z|^2, so the numerator is O(|z|^2).
Outside a fixed ball it is exactly a^2. The ratio of grounds contributes
another uniformly O(delta_N^2|z|^2) local term. Dominated convergence
therefore justifies the limit for every 0<sigma<2. Positivity follows
also from the region where the compactly supported profile vanishes.

Consequently no structural constant independent of polynomial
coefficients can give
\[
 -G^{-1}L_q[G(i-C(P))^2]\le C_0|i-C(P)|^2
\]
for all such bounded saturated predictors. An upper bound with additional
negative small or large receiving forms would be even stronger and
also fails. The problem is already present at degree two.

The rational family
\[
 f_N(v)={a\over1+N|v|^2}
\]
gives the same countertest. Replace C(a-|z|^2) in BTR8 by
a/(1+|z|^2); the local O(|z|^2) bound and positive limiting integral
remain valid. Thus fixed-degree bounded rational quotients do not
preserve the pointwise SPC inequality either.

The cancellation with the actual polynomial overflow is explicit.
For the unsaturated P_N, define finite positive full-mark moments
\[
 M_2=q_0\int {G(w)\over G(0)}|w|^2\nu(dw),\qquad
 M_4=q_0\int {G(w)\over G(0)}|w|^4\nu(dw).
\]
Then
\[
 -G(0)^{-1}L_{q_0}[G P_N^2](0)
  =-a^2\mathcal V(0)+2aN M_2-N^2M_4.                   \tag{BTR9}
\]
Its leading term is negative of order N^2. The overflow generator in
BTR6 cancels that term and leaves the positive N^(sigma/2) current in
BTR8. The part of M_4 from |w|>1 is strictly positive: full large
receiving tails participate in the cancellation. The small receiving
part is not negligible either.

This is a POINTWISE calibration. It is not asserted that f_N is the
optimal predictor of a prescribed native binary population.
It therefore does not rule out a new integrated estimate that uses
the actual posterior, its normal equations, or native paid work.

## 5. The exact residual left by the Gevrey reproducer

There is a useful formulation that does not refer to an underlying
polynomial at all. Freeze the source point and product ground G as
in JBP. Let Q=q G(v+w)/G(v), retain its true small compensated drift,
and let H_v be SPC's frozen Gevrey kernel for this ground.

For a bounded smooth velocity test f define
\[
 \mathfrak D_v f
    =L_Q^{sm}f(v)
       -\int[f(v+y)-f(v)]H_v(y)\,dy .                    \tag{BTR10}
\]
Equivalently this is the frozen small generator applied at v to
f-psi*f; the same row at v is used throughout that convolution.
All terms are finite at fixed smooth stages. For a polynomial f,
the reproducing identity gives D_v f=0 exactly.

Repeat SPC's Cauchy--Schwarz estimate for the H_v integral, while
leaving BTR10 untouched. For r=i-f(v) one obtains
\[
 \boxed{\quad
 -G^{-1}L_q[G(i-f)^2](v)
 \le C r^2-\tfrac12\Gamma_{Q,sm}f(v)
            -\tfrac12\mathcal R_{Q,lg}(i,f;v)
            +2r\,\mathfrak D_v f .
 \quad}                                                  \tag{BTR11}
\]
The constant is the SAME type of structural constant as SPC/JBP,
independent of f. The receiving form in BTR11 is the FULL actual
large receiving loss for the bounded f. Reaction and large rate
are combined before the estimate. The only additional term is the
displayed residual.

For the quadratic saturated calibration, L_Q^sm f_N(0) is negative
of order N^(sigma/2), whereas
\[
 \int[f_N(y)-f_N(0)]H_0(y)dy
   =\int f_N(y)H_0(y)dy=O(N^{-n/2})
\]
because int H_0=0 and f_N has shrinking compact support.
Thus 2(i-f_N(0))D_0 f_N is positive of order N^(sigma/2).
The explicit residual has exactly the sign and magnitude needed
to explain BTR8; it is not a technical cutoff remainder.

For the joint ballistic experiment, apply BTR11 to
\[
 f(v)=\Phi_\theta(x+\tau v+\epsilon Z,v-Y)
\]
at each hidden parent and then integrate the SAME actual weighted law.
At fixed finite stages this is legal by Section 2. The exact new
obligation is an integrated bound, or favorable signed decomposition,
for
\[
 2E_{\mathcal N}
   [(I-\Phi_\theta)\mathfrak D_V\widehat\Phi_\theta].
 \tag{BTR12}
\]
For example an o(1) upper bound on its integrated positive part across
the source-to-fine characteristic, with the fixed e^(-C tau) factor,
would let the dense bounded predictor classes close the JBP ledger.
No such bound is proved here.

## 6. What remains specifically native

The enlargement removes a genuine approximation problem and isolates
a different, concrete physical term. Neither boundedness of the
predictor, boundedness of the binary label, nor the degree of the
underlying polynomial pays BTR12. The pointwise examples prove this.

On the other hand, those examples do not bypass posterior normal
equations. In an unweighted constant-row experiment where the complete
observation itself evolves by the same translation Markov kernel,
an unrestricted posterior has the usual nonpositive reverse Brier
current after conditioning: the cross term cancels. This is why a
pointwise failure is not an integrated native impossibility theorem.

For the actual variable-row JBP law, the coefficient in BTR12 is
correlated with the hidden parent even after conditioning on (F,D).
A valid next step must exploit that exact correlation, the original
pointwise PDE, or the same-law native U/F work. Replacing the posterior
by a separately refitted law, or applying an unproved conditional
Dirichlet contraction, would not control BTR12.

The strongest current statement is therefore:
- bounded transformed/rational polynomial predictors have the required
  fine approximation and literal source faces;
- the ballistic envelope remains exact and has no transport term;
- the uniform SPC estimate acquires the explicit full receiving/
  reproducer residual above;
- this residual is the remaining native obligation for this enlarged
  route, and is not paid by the existing polynomial argument.

Exact dependencies:
- JBP v1, 8435117a14ed78899841d99957ccb64c3d01d5e1.
- SPC v1, 1e1b06e24fc87de902e1325ee228a517ba72051d, and its audit
  3a29c1e0905034fa5076f0f29f3d6a774a54cfdd.
- SPC-G v1, e489322fab3867442e0928e481de3d1d6f650e41.
- JPC v1, 098631a6c39c051cf603f034cb559b58207c0939, only for the
  separate reason that the old linear polynomial closure was too small.
