# Review and reproduction record

13 December 2026. The [23-page paper](../proof/paper.pdf) has two independent
conclusions. The upper bound on $s(2R-3)$ and the uniform ratio $2+1/600$
use Parts I–III. The interval working for all finite ratios uses Part IV.
Both conclusions are sufficient. The sharp numerical boundary remains open.

## Review scope

Ten mathematical reviews by AI agents in separate fresh contexts found
no gap within their respective scopes. They are neither external peer
review nor formal verification. The [final packet](../audit_packet.md)
records the exact question and Git blob identifiers. Resolve earlier
packet paths as if each were in the parent directory, under its original
filename. The sparse working copy used during review put the launch
text and target under the prefix `work/gates/`. The published paths are
[launch_message.txt](../../../launch_message.txt) and
[TARGET.md](../../../docs/research/TARGET.md). The marked text is
checked byte for byte, including the encoded spaces.

* **Part I.** [Unequal Gaussian factors](../proof/newlower.md),
  [packet](../versions/unequal_packet.md),
  [full review](unequal_full.md) and [scalar review](unequal_scalar.md).
  The new ratio condition replaces the one in [C]. This is explicit in
  the [typeset version](../proof/newlower.tex). The audited original is
  the Markdown file. Its displayed formulas and numbering are retained.
  The scalar review also evaluates $2/11$ in place of $1/5$.
* **Part II.** [Gaussian quadratic argument](../proof/angular.tex),
  [packet](../versions/angle_packet.md), [full review](angle_full.md),
  [harmonics](angle_harmonic.md) and [response cost](angle_cost.md).
  The variance lemma concerns a constant plus a homogeneous quadratic
  without a linear term. This suffices for the projection argument.
* **Part III.** [Linear test](../proof/linear.tex),
  [full review](linear_full.md) and [independent scalar review](linear_check.md).
  It uses Part I through (2), Part II's quadratic lemma, projection
  and small-mark calculation, the Gamma bounds and [P] up through
  $s=1/4$. It does not need the final numerical tests of either earlier part.
* **Part IV.** [Entropy theorem](../proof/entropy.tex),
  [packet](../versions/entropy_packet.md), [full review](entropy_full.md),
  [process and matrix estimates](entropy_prob.md) and [PDE passage](entropy_pde.md).
  Part II of [E] means the [directional paper](../../2026-12-13-explicit/proof/directional.tex)
  in the previous explicit ranges collection, particularly §§6–7.
  The exponent $c$ newly quantified in the typical mass estimate
  can differ from the regularization parameter of the matrices.

## Checks on the argument

At a maximizing covariance the determinant is multiplied by $1+y$
when the velocity entry is increased by $y/r_v^2$. This works even
for $y=-a$, $0<a<1$. Thus the cost of the narrower source is
bounded by $(1-a)^{-k}$. No derivative of the split enters optimization
of the original energy. Bounds on the unsmoothed sender multiplier
are used before averaging the Gaussian mark.

The variance identity in Part II uses the half squared difference
of independent evaluations. Both the Fourier coefficient $a_j^2/2$
for an autocorrelation and $2^{1-2n}\binom{2n}{n-j}$ for a Hermite
level use real cosines. Since the expected dual correction is
nonpositive, the pointwise lower bound with the correction implies
the uncorrected variance bound in expectation.

In Part III the choice $aj=s$ cancels $\beta$ with
$t=aA/((1-s)F_u)$. At higher orders the polynomial minorants
give a bound affine in $D$. Its slope after subtracting the gain
is nonnegative. Only then can one insert the upper bound on $D$.
The scalar margin exceeds $0.02052$ and
$9-(1+1200/601)^2=7208/361201<0.02052$. For each fixed $s<1$
all strict inequalities persist just below $k_0$. This gives strict
dissipation at both claimed ratio endpoints. The estimates off
the maximum are those of [C](../../2026-12-13-explicit/proof/covariance.tex).

In Part IV the constant-matrix comparison controls the positive
logarithm. The loss on descendants with zero occupation is paid
using the upper Hessian estimate and missing matrix mass. With the
shifts fixed, the two-step centered increments split into two martingale
difference sequences. The intrinsic ball estimate no longer contains
the random shifts. Its exceptional probability bound therefore holds
for occupation alone. In both routes compactness and positivity of
limiting position observations give a uniform lower bound on common
mass by contradiction. The [two-particle theorem](../../2026-12-13-characterization/proof/overlap.tex)
uses the observation time together with position. No new restriction
is placed on the original tails.

## Combining results

The [earlier high-order test](../../2026-12-13-endpoint/proof/clean.tex)
is $3d(1-s)(4R-3)\le4$. At $R=2+x$, $x\ge0$, its interval meets
the linear one precisely when $12dx^2+(15d-4)x\le2$. The positive
root is $x_d=4/(15d-4+\sqrt{(15d-4)^2+96d})$. The quadratic takes
the value $2-8/(25d)$ at $2/(15d)$ and exceeds two at $1/600$
exactly for integer $d\ge81$. Thus from dimension 81 on, the
uniform floor improves the crossing. At smaller $d$ the crossing
is better. These are crossings of sufficient conditions.

The linear test dominates the variable bounds of Parts I and II.
After multiplication by positive denominators the three differences
have signs given by $s^2-0.8s+0.2$, $s(1-s)$ and $(1-s)(3-s)$.
The [earlier pairing test](../../2026-12-13-explicit/proof/pairing.tex)
is stronger below $1/4$. Its contribution is kept on the chart.

## Reproduction

From the dated folder run the following with Python 3.14 and assertions
enabled. All eight published calculations use the standard library.
The independent scripts mentioned as `work/` paths in the reports
are preserved under [code](../code) with their original filenames.
The accompanying text files are complete outputs.

```sh
set -e
for name in newlower unequal_independent rotation rotation_independent \
            split split_independent linear linear_independent
do
    python3.14 -I -B "code/$name.py" > "check-$name.txt"
    diff -u "code/$name.txt" "check-$name.txt"
done
```

The main numerical checks print the minimum margins.
Compare the printed numerators with the stated paper bounds. In
particular [split.py](../code/split.py) asserts positivity and reports
the stronger margin. [split_independent.py](../code/split_independent.py)
certifies a gap above 0.023. [rotation_independent.py](../code/rotation_independent.py)
uses a separate Bernstein argument. [linear_independent.py](../code/linear_independent.py)
checks all four final bounds using a different rational computation.
For the PDF, run pdfLaTeX twice per file inside the proof directory,
in order `newlower`, `angular`, `linear`, `entropy`, `paper`.

## Preliminary work outside the proof

The [tracking](../notes/entropy_tracking.md) and
[local comparison](../notes/local_entropy.md) notes use different
preliminary choices of parameters. Only Part IV assembles the final
argument. The [intermediate projection calculation](../versions/newlower_stronger.py)
uses a weaker variance estimate.

The scripts in [notes](../notes) and their outputs are exploratory.
None certify a continuum inequality. The angular linear programs
suggest Fourier weights to be perturbed and checked exactly. The power
search samples candidate contact bounds. The variable-split scan uses
an optimized projection, and the tilted-moment scan also tries parameters
below its intended range. They retain floating-point diagnostics,
including limiting values at the artificial endpoint. Only the
coefficients and order ranges checked in the proofs are used.
