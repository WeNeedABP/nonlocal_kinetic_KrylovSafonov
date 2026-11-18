# Independent review of KKT gradients and compatible fast-kernel estimates

**FKG30 root audit, 18 November 2026.**

- **CANDIDATE_VERSION:** FKG30 v1, Git blob `c8b280815e3e4b819260dc09a2addd6345481ed4`.
- **REVIEW_MODE_AND_ACTUAL_PROVENANCE:** complete frozen source read and independent reconstruction by `/root`. The referenced RHI, AHB, FNH and FGH interfaces were read at their precise use points in this window. No formal verification is claimed.
- **VERDICT:** **NO_GAP_FOUND** in the static KKT, finite-moment, compatible-geometry, fast-tail estimates and stated conditional observation variant.
- **LIMITATION:** these estimates do not prove the signed physical/age derivative needed for the native current. The source explicitly leaves moderate-noise dilation unpaid.

## 1. The actual optimizer controls the gradients

The alive own-color bands make each original-color loss one-sided for every allowed interval decision. If both opposite-color distances are positive, their sum is at most \(\delta+O_0+O_1\). The arithmetic-geometric mean inequality gives the normalized gradient product bound in FKG2. If one distance vanishes, that bound is immediate.

At an interior minimum the two gradient masses are exactly equal. For one color, weighted Cauchy--Schwarz yields
\[
 \left(\int f_i u_iG\,d\mu_i\right)^2
 \le H_i\int f_i^2u_iG\,d\mu_i.
\]
Replace the first factor by the opposite gradient mass, and use the pointwise opposite-pair product bound. This gives FKG4. At a constrained endpoint the same proof works for the smaller gradient mass. The remaining outward color is supported only on raw overshoot and satisfies \(u_i\le\Theta_i^{1/2}\), giving the direct boundary estimate. Integrating over outputs and using the normalized kernel gives FKG5, with a harmless fixed partition constant.

This derivation retains rare output channels without dividing by their mass. It uses the true minimizing decision; it cannot be reused for an arbitrary externally chosen decision or with an unbounded outer-power multiplier.

## 2. The tail payment uses only legal finite moments

With \(N=2(q-1)\), the binomial expansion has finitely many terms. The bound
\(\binom Nk\le(eN/k)^k\), combined with
\(EO^k\le(C\alpha k)^k\), produces a geometric series in \(N\alpha/\delta\). For the \(O^2\)-weighted moment there is an additional polynomial factor in \(k+2\), still summable when \(q\alpha/\delta\) is structurally small. All needed moments are within the fixed available phase moment because \((N+2)\alpha\to0\).

Thus \(E\Theta\le C\) and \(EO^2\Theta\le C\alpha^2\). No exponential raw-tail moment is assumed; such an assumption would generally be unjustified. Interpolating raw labels toward their clipped values keeps the alive bands and can be differentiated through actual minima, so the scale-uniform static clipping estimate follows.

For the bit comparison, the exact two-bit risk and its derivative bounds are correct. Deleting actual color mass \(m\) costs at most \(C\sqrt m\) after integration over the normalized common kernel. On the retained small-own-error set, decisions in the middle half of the decision range give the stated multiplicative distance bound. Outside it, the smaller bit loss has size at most \(C2^{-q}\), and the larger distance has the needed relative bound. Minimization preserves these inequalities. The choice \(\epsilon=\kappa^{1/3}\) gives FKG13.

These are endpoint comparisons at a fixed observation. Their uniformity in the observation scale does not price an accumulated scale derivative.

## 3. The compatible kinetic geometry is exact

Writing \(a=2/\sigma\), the unit scalar Gramian block is
\[
 \begin{pmatrix}(a+2)^{-1}&(a+1)^{-1}\\
 (a+1)^{-1}&a^{-1}\end{pmatrix}.
\]
Its determinant is \(1/[a(a+2)(a+1)^2]\). Multiplication of its inverse by \((1,1)\) on both sides gives \(2(a+1)=2+4/\sigma\), exactly FKG15. The full matrix has the declared kinetic scaling.

For \(Y\) fixed in the future free chart,
\[
 \partial_r(Y^\top\Gamma_r^{-1}Y)
 =-r^{2/\sigma-1}|D_r^\top\Gamma_r^{-1}Y|^2.
\]
This proves FKG16 without differentiating a possibly noncommuting matrix square root. The determinant term is \(-Q/r\). Substitution of the two radial component derivatives gives FKG17 and its exact identity \(G\omega=g_\Gamma/(1+\epsilon)\).

The new Gramian corrects an instantaneous directional mismatch in the diagonal-scale observation. It does not by itself produce the missing current estimate.

## 4. Actual fast-noise tail

Write the powered loss as \(u_iA_i\), and apply the proved optimizer bound with the nonnegative test \(A_i\Psi_R\). Its latent factor is bounded by the finite weighted raw moments. Its noise factor obeys
\[
 \int k_\epsilon\Psi_R^2
 \le C\int_{|z|>R}g(z)(1+|z|)^{2a}\,dz
 \le Ce^{-cR^a}.
\]
The mixture identity is essential here: there is no inverse mixture weight. Cauchy--Schwarz only changes the positive constant in the exponential. This establishes FKG19, including its \(1/r\) factor.

For a fixed time-weight exponent and the declared polynomial-log floor, choosing \(R^a\) to be a sufficiently large multiple of \(\log L\) makes the weighted tail integral vanish. The moderate-noise region still remains. Bounding that entire region by its maximum score would generally introduce a growing clock, so the tail estimate is not a closure.

## 5. Fixed heavy component and exact scope

In the optional fixed-Student mixture, only the normalized fast component is differentiated. The heavy component still observes the same actual loss. Its fine-face contribution is bounded by its mixture mass times the genuine loss moment.

In fast coordinates, the fixed heavy component has uniformly bounded relative derivatives and log-shift bounds on \(r\le H\le1\). The alternative shift ratio acquires at most the stated determinant factor \(Q\log(1/r)\). On the declared floor this is a fixed multiple of \(\log L\), so the annulus-first FGH argument applies, with an eventual threshold depending on the fixed schedule. Its uniform numerical bound is not claimed before that threshold.

For outer power one, the source and true receiver estimates remain valid and no singular output multiplier is introduced. The retained native RHI and Fenchel reserves are still the original ones. A signed comparison with moderate-noise dilation, or a rigorously differentiated clock potential paying that comparison, is the exact unresolved obligation.
