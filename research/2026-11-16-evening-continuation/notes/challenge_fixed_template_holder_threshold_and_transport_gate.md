# Exact fixed-template Holder threshold and the bounded-transport gate

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: FHT26, version 1.
Status: complete auxiliary calculation and source-checked restriction.

The fixed laminate has an exact POSITIVE Holder threshold. It can amplify
fractional energy without producing an all-positive-exponent counterexample.
This note records the matching critical upper bound, the cell lower bound,
and the separate elliptic reason a uniformly bounded transport construction
cannot evade a velocity Holder estimate.

The parent derived the lower-threshold calculation before this note; the
author supplied the matching critical upper bound and the explicit
bounded-transport application of the primary elliptic theorem.

## 1. Exact threshold for the finite hierarchy

Keep ONE finite LRE template fixed, with
\[
 0<\kappa<1,\qquad \rho=\kappa/\sqrt c,\qquad
 c\rho>1,\qquad c\rho^2=\kappa^2.
\]
For the templates used in this window,
\(\kappa=63/2000000\). At physical root size \(r\), a generation
component \(H_j\), including the sum over disjoint children at that
generation, satisfies
\[
 \|H_j\|_\infty\le C r^2\kappa^{2j},\qquad
 \|\nabla H_j\|_\infty\le C r(c\rho)^j.                       \tag{FHT1}
\]
The constant is fixed once the template is fixed. Define
\[
 \beta_c=\frac{\log(\kappa^2)}{\log\rho}
 =\frac{2\log\kappa}{\log\kappa-\tfrac12\log c}.              \tag{FHT2}
\]
The condition \(c\rho>1\) is precisely what makes
\(0<\beta_c<1\).

For every finite partial sum \(h_N=\sum_{j<N}H_j\),
\[
 [h_N]_{C^{\beta_c}(\mathbb R^3)}
                         \le C r^{2-\beta_c},              \tag{FHT3}
\]
uniformly in \(N\). Thus the critical exponent itself is included,
not only every smaller exponent.

To prove this, let \(d=|v-v'|\le r\) and choose \(J\ge0\) with
\(\rho^{J+1}<d/r\le\rho^J\). Use the Lipschitz bound for \(j\le J\)
and the amplitude bound for \(j>J\). Truncating either sum at \(N\)
only improves it. The first is bounded by
\[
 Crd\sum_{j\le J}(c\rho)^j
 \le Crd(c\rho)^J
 =Crd\,\rho^{(\beta_c-1)J}
 \le Cr^{2-\beta_c}d^{\beta_c}.
\]
Here \(\rho^{\beta_c}=\kappa^2\), and the last inequality uses
\(\rho^J\ge d/r\) with exponent \(\beta_c-1<0\).
The tail is bounded by
\[
 Cr^2\sum_{j>J}\kappa^{2j}
 \le Cr^2\rho^{\beta_c(J+1)}
 \le Cr^{2-\beta_c}d^{\beta_c}.
\]
For \(d>r\), the total amplitude bound proves the same estimate.
This establishes FHT3 by elementary geometric sums. It uses no
regularity theorem for the constructed row.

Adding one fixed smooth baseline, composing with a fixed invertible
linear coordinate change, or multiplying by a fixed smooth cutoff
preserves the critical Holder upper bound on compact sets.
In particular all unscaled finite profiles in LRE, LGE, PSE, NSL,
and NSM have a uniform positive velocity exponent \(\beta_c\).
For NSL/NSM the time-position cutoff and baseline are fixed; their
uniform time-position derivative bounds also give a Euclidean
\(C^{\beta_c}\) bound on every compact phase-time cylinder.

## 2. The matching lower bound

On a terminal generation cell of diameter comparable to \(r\rho^N\),
the profile has Hessian
\[
 (-c)^N B+R_N,
\]
where \(B\) is one fixed nonzero indefinite matrix and \(R_N\) is
uniformly bounded. In PSE's flattened version \(R_N=0\) on the cell;
in LGE/NSL/NSM the smooth baseline supplies the bounded remainder.

Choose a fixed interior direction on which \(B\) is nonzero and two
opposite points at distance \(a r\rho^N\) from the cell center, with
one fixed small \(a>0\). Their centered second difference cancels
every affine term and has magnitude at least
\(c_0c^N(r\rho^N)^2\) for all sufficiently large \(N\).
For any \(0<\alpha<1\), it is at most
\(2[P_N]_{C^\alpha}(a r\rho^N)^\alpha\). Hence
\[
 [P_N]_{C^\alpha}
       \ge c_\alpha r^{2-\alpha}
                      [c\rho^{2-\alpha}]^N.                \tag{FHT4}
\]
Since
\[
 c\rho^{2-\alpha}
   =\kappa^2\rho^{-\alpha}
   =\rho^{\beta_c-\alpha},
\]
this diverges precisely when \(\alpha>\beta_c\).
FHT3 supplies the critical matching upper bound.
The statement concerns this explicit family, not the optimal
regularity exponent of the whole kernel class.

The same lower argument remains valid for NSL/NSM at a fixed point
\((t,x)\) where the implantation cutoff is one. The small final
amplitude used to make one-color fidelity vanish is not included
in this unscaled profile statement. A target estimate homogeneous
in the solution norm must, in any event, account for the same
amplitude on both sides.

## 3. Consequence for the actual zero-source target-shaped PSE family

PSE constructs the forward classical fields
\[
 f_N(t,x,v)=e^{-\gamma t^{1+\sigma}/(1+\sigma)}u_N(x-tv)
\]
with the exact original even row
\(q_N(x-tv,tw)\), full tails, and zero source. On compact phase
cylinders, the map \((t,x,v)\mapsto x-tv\) is Lipschitz.
FHT3 therefore gives a uniform Euclidean \(C^{\beta_c}\) bound
for this family. At one fixed interior time and small position,
a terminal cell lies in the interior velocity ball; FHT4 gives
divergence of every \(C^\alpha\) norm with \(\alpha>\beta_c\).

Thus, at the associated fixed tuple, this family imposes the
ceiling \(\alpha\le\beta_c\) on any uniform estimate for the entire
target class. It does not rule out \(\beta_c\) or a smaller
positive exponent.

As \(c\to\infty\),
\[
 \beta_c\sim\frac{4|\log\kappa|}{\log c}\longrightarrow0.
\]
But every new \(c\) selects a new finite template and new constants:
opposite eigenvalue margins, cone sizes, derivative bounds, and the
global selector's strict mass margin can all change. The resulting
ellipticity lower bound is not uniform in \(c\).

In PSE the reference coefficient can be kept at \(a_{\rm ref}=2\),
so its original row upper bound is at most four before the fixed
stable normalization. A uniform positive lower bound across all
\(c\) would contradict the elliptic theorem checked next, because
the eigenvalue right side remains uniformly bounded while
\(\beta_c\to0\). Thus degeneration cannot be dismissed as an
artifact of the notation. This argument proves necessary
degeneration; it does not compute a sharp explicit formula
\(\lambda_c/\Lambda_c\) from the finite source template.

## 4. Primary elliptic theorem and exact applicability

The primary source inspected is Luis Caffarelli and Luis Silvestre,
*Regularity Theory for Fully Nonlinear Integro-Differential Equations*,
Communications on Pure and Applied Mathematics 62 (2009), 597--638,
Theorem 12.1, printed page 631 (PDF page 35):
[author-hosted published paper](https://www.math.uchicago.edu/~luis/preprints/Regularity%20theory%20for%20nonlocal.pdf).

Its hypothesis is a globally bounded function satisfying the two
opposite extremal inequalities for the symmetric stable ellipticity
class in a ball, with bounded right sides. It concludes a positive
interior Holder exponent depending only on dimension, ellipticity,
and a positive lower bound for the fixed order. No continuity of
the spatial coefficients is required. The factor \(2-\sigma\)
in its class normalization is harmless at a fixed \(\sigma\).
The theorem and its adjacent normalization/oscillation statement
were read in the primary PDF; no \(C^{1,\alpha}\) theorem or
kernel derivative assumption is being substituted for it.

For a classical original even row with fixed lower and upper
stable bounds, its value lies between exactly those two extremal
operators. A bounded equality \(L_qF=f\) consequently supplies
both required inequalities. Smooth classical functions are also
viscosity sub/supersolutions by the positivity of the full kernel
and the usual touching-test comparison. Thus the theorem applies
to the frozen-parameter velocity equations below.

## 5. A bounded-transport restriction for natural constructions

Here is the precise extra-premise lemma. Let \(P_N\) be bounded
fields on a fixed time-position region and all velocities, with
\[
 \sup_N\|P_N\|_\infty\le M,\qquad
 \sup_N\|(\partial_t+v\cdot\nabla_x)P_N\|_\infty\le K,
                                                               \tag{FHT5}
\]
and suppose their canonical natural equations have a uniformly
bounded additional source \(F_N\). Let the original rows be even
with one fixed ellipticity tuple. Use a fixed positive Student
ground \(g\), as above, and set \(W_N=gP_N\).

The exact ground identity is
\[
 L_{q_N}W_N
   =gL_{q_N}^gP_N+P_NL_{q_N}g.                              \tag{FHT6}
\]
Uniform evenness and the fixed bounds give
\[
 |L_{q_N}g(v)|\le Cg(v):
\]
small marks use \(|\delta_w^2g(v)|\le Cg(v)|w|^2\), and large
marks use the full Student receiving convolution.
Combining the natural equation with FHT5--6 yields a uniformly
bounded original velocity forcing for \(W_N\), globally in the
other parameters. The theorem in Section 4 therefore gives one
fixed \(\alpha_*>0\) and
\[
 \sup_{N,t,x}
  \|W_N(t,x,\cdot)\|_{C^{\alpha_*}(B_R)}
       \le C_R(M+K+\sup_N\|F_N\|_\infty)
\]
on any smaller fixed velocity ball. Division by the fixed smooth
positive \(g\) preserves this estimate there.

If, in addition, \(\|\nabla_xP_N\|_\infty\) is uniformly bounded,
then on \(|v|\le R\)
\[
 |\partial_tP_N|
 \le |(\partial_t+v\cdot\nabla_x)P_N|+R|\nabla_xP_N|.
\]
The time and position Lipschitz bounds, together with the velocity
Holder estimate and a three-coordinate telescoping of increments,
give a Euclidean interior \(C^{\min(\alpha_*,1)}\) bound.

These are EXTRA hypotheses. The exact target does not supply a
uniform transport derivative or spatial gradient. No inference is
made that arbitrary target solutions satisfy FHT5.

## 6. Application and next genuinely kinetic obligation

NSL and NSM satisfy this restriction directly: the baseline is
one fixed smooth field, the cutoff is fixed, \(\|h_N\|_\infty\le Cr^2\),
and
\[
 \mathcal T P_N=\mathcal T U_0+
                   (\theta_t+v\cdot\nabla_x\theta)h_N,\qquad
 \nabla_xP_N=\nabla_xU_0+(\nabla_x\theta)h_N.
\]
The new term has fixed compact velocity support. Both displayed
quantities are uniformly bounded in \(N\), and the later reward
forcing in NSM is fixed. Their energy divergence is therefore
compatible with a uniform positive Euclidean Holder exponent by
two independent arguments: the direct exact template bound and
the source-checked elliptic gate.

A target-facing modification must leave at least one of these
controlled regimes. In particular merely raising amplification
\(c\), adding more generations, or retaining the same fixed
time-position cutoff does not produce an all-exponent disproof
at one fixed tuple. A new kinetic mechanism would have to create
and balance fine transport variation without introducing an
unbounded external source, while retaining the classical equation,
full tails, one fixed tuple, and the initial/interior time geometry.

Exact internal versions:
LRE b236402da3c40756ede72334e86e9a4ebb00fbf1;
LGE 8f0e79b4f119ce51ba5e1417e47cfb0fef3a5d2b;
PSE v1 83c07be720af45f2feb7d071c259871e969546e1 (with its
separately recorded t=0 transport-derivative wording correction);
NSL 062422cb4a09e759f25a905a9e900e4c6cd6970e;
NSM d1f525f036e9748beae35ca0737cdaa502488983.

Review requested for the exact critical-exponent upper/lower
calculation and the source-hypothesis application. This note
does not claim a newly discovered elliptic theorem or a target
resolution.

