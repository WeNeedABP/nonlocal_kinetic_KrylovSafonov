# An exact label-entropy gate and the receiving geometry paid by its heat

Date: 2026-11-03. Author: `/root/defect`.
Status: complete auxiliary selection, identity and pointwise split;
independent audit requested. Abbreviation: LER. The remaining positive
curvature region is not paid by the original profile energy here.

This refines EOR in two concrete ways. The immutable initial bit itself
gives a simpler entropy ledger with a smaller terminal error, and the
paired logarithmic heat has an exact arithmetic/geometric decomposition.
The pairing is retained before taking positive parts, so the calculation
does not introduce a divergent first-increment integral when sigma>=1.

## LER1. Original laws, one common terminal test, and an immutable-label potential

Use the two given original kinetic laws, compact initial phases, row bounds,
and admissible common terminal test F from BOR. Let E be their balanced
mixture and I its retained initial bit. Set

\[
 e=E|F(Z_1)-I|
   ={E_0F(Z_1)+E_1[1-F(Z_1)]\over2}.               \tag{LER1}
\]

The original receiving profile and its source/energy data are retained
when this is applied to MRP. They supply e and are additional hypotheses
available for a future bound on the excess. The following exact identity
only requires the immutable bit and this actual terminal fidelity.

For `0<delta<1/4` put

\[
 q_i(u)=\delta+(1-i)(1-u)+iu,
 \qquad \phi_i(u)=-\log{q_i(u)\over1+2\delta},
 \qquad \phi_i'(u)={1-2i\over q_i(u)}.              \tag{LER2}
\]

For a deterministic even additive row a, let `u=P^a_(.,1)F` and
`G=(L_k-L_a)u` along the ORIGINAL mixture. BOR supplies its exact Dynkin
decomposition, true terminal value, and integrable generator and square
jump bounds, uniformly over this reference class at each fixed alpha.

Define

\[
\begin{split}
 S_I(a)&=-E\int_0^1\phi_I'(u)G\,dt,\\
 H_I(a)&=E\int_0^1\!\int
       [\phi_I(u+\Delta_wu)-\phi_I(u)-\phi_I'(u)\Delta_wu]
                                  k\,\nu(dw)dt\ge0,\\
 I_\delta(a)&=E\phi_I(u(0,Z_0)),\qquad
 T_\delta=E\phi_I(F(Z_1)).
\end{split}                                                    \tag{LER3}
\]

Since I is fixed throughout the path, the ordinary one-variable jump
formula on each label branch gives the EXACT identity

\[
                   S_I(a)=I_\delta(a)+H_I(a)-T_\delta.
                                                               \tag{LER4}
\]

There is no original-color finite-variation or mixed-covariation term in
this particular potential. No actual source has been discarded: the
potential's first argument is a constant bit, so it has no source at all.
The path u has no continuous martingale component. The preterminal formula
passes to the terminal time using BOR's full-horizon drift and energy
bounds; for fixed delta all derivatives of phi_i are bounded.

## LER2. The terminal error is logarithmic, by a convex chord

As a function of the wrong-label probability `z=|u-i|`, the potential is

    log(1+2delta)-log(1-z+delta).

It is convex on `[0,1]`, so it lies BELOW the chord joining its endpoint
values. Consequently, pointwise for every `u in [0,1]`,

\[
 0\le\phi_i(u)
  \le b_\delta+|u-i|\ell_\delta,
 \quad b_\delta=\log{1+2\delta\over1+\delta}\le\delta,
 \quad\ell_\delta=\log{1+\delta\over\delta}.       \tag{LER5}
\]

Therefore

\[
                         T_\delta\le b_\delta+e\ell_\delta.
                                                               \tag{LER6}
\]

In particular there is no reciprocal-delta terminal penalty. For the
actual MRP terminal color, `e<=C alpha`, and the choice `delta=alpha`
gives `T_delta<=C alpha log(e/alpha)`.

This chord estimate is also valid for CPT/PLT spatial tests with their
actual conservative e. PLT remains useful when the exact weighted Bayes
log loss and a separate true-death ledger give a sharper terminal estimate.

## LER3. A deterministic backward entropy selector and its exact excess gate

Construct the reference backward by the BOR/EOR grid recursion, now using

\[
 g(t,\omega,w)=\phi_I'(u(t,Z_{t-}))\delta_w^2u(t,Z_{t-}),
 \quad A(t,w)=E g(t,\omega,w),
\]

and selecting a=lambda when A is positive and a=Lambda when A is negative.
The delayed statistic uses the known next-grid u and the two deterministic
colored original marginals. Thus the construction is noncircular.
The map phi_i' is bounded and Lipschitz at fixed delta. All weak-star,
future-noise convergence and compact time/mark sign passages are exactly
those audited in BOR, with the initial-label component retained. The
limiting response is integrable by
`|g|<=delta^(-1)|delta_w^2u|` and BOR's generator envelope.

Let

\[
 P=E(g)_+,\qquad N=E(g)_-,\qquad
 J_I(a)={\Lambda-\lambda\over2}
                            \int_0^1\!\int\min(P,N)\nu(dw)dt.
                                                               \tag{LER7}
\]

The original-source ellipticity algebra gives `S_I(a)<=J_I(a)`, with
the same minimizing sign as EOR. Every quantity remains in original
occupation. BOR's reference endpoint component of mass `m_*>0` implies

\[
             I_\delta(a)\ge {m_*\over2(1+2\delta)}.
\]

Combining with LER4 and LER6 yields

\[
 \boxed{\quad
 {m_*\over2(1+2\delta)}
       \le J_I(a)-H_I(a)+b_\delta+e\ell_\delta.
 \quad}                                                        \tag{LER8}
\]

For `F=c(1,.)` and `delta=alpha`, its paid error is
`O(alpha log(e/alpha))`, for every `0<sigma<2`. No ERC replacement error
is needed in this identity. The unresolved expression is a DIFFERENT
selected excess from EOR's c-weighted excess, since its selector and heat
use I. Numerical comparison of the two selected excesses is not asserted.

## LER4. Exact paired relative-increment geometry

Fix an actual pre-jump source and a mark w. Suppress `(t,omega,w)` and put

\[
 q=q_I(u),\qquad q_\pm=q_I(u(v\pm w)),\qquad
 y_\pm={1-2I\over q}[u(v\pm w)-u(v)]
                          =1-{q_\pm\over q}<1.      \tag{LER9}
\]

Define

\[
 m={y_++y_-\over2}=1-{q_++q_-\over2q},
 \quad d={y_+-y_-\over2},\quad
 r={d\over1-m}={q_--q_+\over q_++q_-}.              \tag{LER10}
\]

Then `m<1`, `|r|<1`, and the centered response is `g=2m`. Set

\[
 b(y)=-\log(1-y)-y,\qquad \ell(r)=-\log(1-r^2).
\]

The Bregman heat for each receiving mark is exactly b(y). The two
receiving probabilities give the identity

\[
 \boxed{\quad
 b(y_+)+b(y_-)=2b(m)+\ell(r).
 \quad}                                                        \tag{LER11}
\]

Indeed `(1-y_+)(1-y_-)=(1-m)^2-d^2`, and factoring out `(1-m)^2`
proves the formula. The second term is the logarithm of the squared ratio
between the arithmetic and geometric means of the two receiving q's:

\[
 \ell(r)=\log{(q_++q_-)^2\over4q_+q_-}\ge r^2.
                                                               \tag{LER12}
\]

All marks and both actual receiver values are retained. By evenness of
the original row, the total heat is therefore exactly

\[
              H_I=\int_0^1\!\int E\,k
                       [b(m)+\tfrac12\ell(r)]\nu(dw)dt.
                                                               \tag{LER13}
\]

## LER5. What the heat pays pointwise at arbitrary contrast

Let `D=Lambda-lambda` and define on `m<1`

\[
                 F_\kappa(m)=D m_+-\lambda b(m),
                 \kappa=\Lambda/\lambda.             \tag{LER14}
\]

Since `min(E m_+,E m_-)<=E m_+`, LER7 and LER13 imply

\[
 \boxed{\quad
 J_I-H_I
   \le\int_0^1\!\int E\left[
         F_\kappa(m)-{\lambda\over2}\ell(r)\right]\nu(dw)dt.
 \quad}                                                        \tag{LER15}
\]

For `m<=0`, the integrand is nonpositive. For positive m,

\[
                  F_\kappa(m)=\Lambda m+\lambda\log(1-m).
                                                               \tag{LER16}
\]

If kappa=1 it is nonpositive for every m. If kappa>1 there is one
nonzero root `m_kappa in (0,1)` of

    -log(1-m_kappa)/m_kappa=kappa.

The function is positive precisely for `0<m<m_kappa` and nonpositive
for `m>=m_kappa`. Thus large fractional decreases of the average correct
receiving probability are paid by the logarithmic heat at EVERY fixed
contrast, not only small contrast.

The receiving asymmetry supplies an additional exact payment. Even when
`0<m<m_kappa`, the integrand in LER15 is nonpositive whenever

\[
                    \ell(r)\ge {2\over\lambda}F_\kappa(m).
                                                               \tag{LER17}
\]

A convenient sufficient condition is
`r^2>=2(kappa-1)m`, using LER12 and `F_kappa(m)<=D m`.
Only the region

    0<m<m_kappa,    ell(r)<2F_kappa(m)/lambda

can contribute a positive upper bound in LER15. On that region both
receiving correct probabilities decrease from their source on average,
their relative decrease is moderate, and their mutual ratio is close
enough that the asymmetric heat has not paid the curvature.

These are centered-response statements. Replacing `g_+` by a sum of
positive FIRST relative increments would generally create an infinite
small-mark integral for sigma>=1. Here `m=phi_I'(u)delta_w^2u/2` is of
second order in w on preterminal strips. The right side of LER15 is
well-defined at each fixed alpha,delta: its positive curvature part is
bounded by the integrable `|g|`, and both nonnegative heat components are
bounded by the already integrable full heat.

## LER6. The remaining geometry cannot be deleted by a pointwise inequality

A two-source calculation shows why LER15 is a split, not a domination
theorem. Take one lower label I=0 and a smooth velocity test
`u(v)=u_*+epsilon cos v`, with values in a compact subinterval of `(0,1)`.
Give the source velocities zero and pi equal mass. For a fixed mark w
with `C_w=1-cos w>0`, both sources have exactly `d=r=0`. Their centered
relative responses are

\[
 m_0=-{\epsilon C_w\over1-u_*-\epsilon+\delta},
 \qquad
 m_\pi={\epsilon C_w\over1-u_*+\epsilon+\delta}.
                                                               \tag{LER18}
\]

The smaller Jordan mass is of order epsilon, whereas the paired heat is
of order epsilon squared. For any fixed `Lambda>lambda` and sufficiently
small epsilon, the frozen-source quantity `J_I-H_I` is positive. The
function may also be taken as a positive-time additive continuation of a
smooth cosine terminal test, by adjusting its terminal amplitude.

This is a pointwise response calibration, not an asserted normalized
sharp-failure law. It does not carry the amplitude-one opposite-anchor
premise. It proves that gentle symmetric extrema, which lie exactly in
the unpaid region above, cannot be removed by a universal pointwise heat
inequality. A closing estimate must use their actual occurrence and
evolution in the normalized common-profile package.

## LER7. Current mathematical endpoint

LER8 gives an all-order entropy-optimized original-law gate with only a
logarithmic terminal error. LER11--17 identify precisely which relative
receiving curvatures its positive heat pays. The outstanding term is the
actual occupation of moderate positive centered relative curvature with
insufficient receiving asymmetry, or a genuinely signed improvement over
the smaller-Jordan upper bound there. No original-energy bound for that
remaining region is proved, and no unrestricted Holder conclusion follows.

Sources: BOR `root_backward_original_law_reference.md`, frozen
`cd1e99a4e8b648b3cf5dd735635c72c5d169aec9`, and its independent receipt
`defect_audit_backward_original_reference.md`,
`1cdbbb6a103b5b81053d7b33a823bc40282dbdff`; EOR
`root_entropy_optimized_reference.md`; CEP/PLT for the earlier
cross-entropy conventions. The direct immutable-label ledger, convex
chord terminal bound, and exact paired relative-jump decomposition are
derived here.
