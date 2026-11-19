# Root audit of SWC32

Date: 2026-11-19 UTC. Auditor: `/root`.

Audited note: `../notes/native_schilling_wang_characteristic_countercalibration.md`, exact Git blob **`8a19fc3153d013548d3dc8c7f7a2ecd214c64441`**.

## Verdict and scope

**PASS** for the two explicit countercalibrations of the statements in the checked arXiv v1. This is a source exclusion, not a counterexample to the kinetic regularity target. No conclusion is drawn about a corrected version, other theorems in the paper, or density existence under appropriate assumptions.

I opened the primary [arXiv v1 PDF](https://arxiv.org/pdf/1108.3246v1) independently. Its printed pp.2–3 impose bounded symbol growth, conservativeness, the Feller property, and inclusion of compactly supported smooth test functions in the generator domain. Its printed p.5, Theorem 2.1(iii), adds well-posedness of the martingale problem and states the real-symbol implication tested in SWC32. Its printed p.7 starts the reflection argument with the family anchored at the original starting point. These match the note's source description.

## Mathematical checks

1. **Admissible process.** The bounded positive smooth scalar factor `a(v)=2+sin(v)` defines the stable time change with generator `a L_sigma`. The inverse-clock bounds are `t <= tau_t <= 3t`. Equivalently, the stable SDE has the smooth bounded globally Lipschitz coefficient `a^(1/sigma)`; changing the compensation cutoff contributes no drift because the jump measure is symmetric. The Feller and rich-generator premises are satisfied. The inverse time change also verifies uniqueness in law. Periodicity gives a well-defined wrapped Feller process on the circle.

2. **Small-time calculation.** I recomputed

   `A e_1 = -2 e_1 + (i/2)e_2 - i/2`,

   `A^2 e_1 = a(2 e_1 - i 2^(sigma-1) e_2)`.

   Thus `A^2 e_1(0)=4-i 2^sigma`. Repeated Dynkin identities apply to bounded trigonometric polynomials, whose successive generators remain bounded. The imaginary coefficient `-2^(sigma-1)t^2` is nonzero for every fixed positive sigma. No asymptotic uniformity as sigma varies is needed.

3. **Invariant measure calculation.** Compactness supplies an invariant circle law by time averaging. Testing stationarity against each nonzero Fourier mode gives that `a pi` is a constant multiple of Haar measure. This identifies, rather than merely guesses, the normalized density `sqrt(3)/(2 pi a)`. Its first Fourier coefficient is `i(sqrt(3)-2)`. Starting the Euclidean process with this density on one period leaves that periodic observable stationary. Averaging the proposed pointwise exponential characteristic-function estimate would force its fixed nonzero modulus to tend to zero. This contradiction uses neither mixing nor an unproved Euclidean invariant probability.

4. **Reflection defect.** For the diffusion endpoint, the reflected generator from a fixed anchor x has coefficient `a(2x-y)`. At the starting point its first generator derivative agrees with `a(x) partial_yy`, but its second derivative has `-2aa' phi'''` where a genuine semigroup with that first generator has `+2aa' phi'''`. Since `a(0)a'(0)=2`, the displayed compactly supported test separates the two. A reflection with one fixed anchor can be Markov; the inconsistent collection indexed by changing starting anchors does not thereby form a transition semigroup.

## Repository use

The exact v1 statements cannot supply a characteristic-function, density, or communication shortcut in this investigation. The smooth scalar-factor row used for the calibration belongs to an already regular subclass, so the calculation gives no adverse conclusion about the authoritative Hölder problem. The note correctly retains this distinction.
