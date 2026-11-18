# Independent audit of HPC30

**18 November 2026.** Source audited:
13fe94d49f16e503a0c12362478f74c3f65c6eea,
notes/scalar_higher_power_height_native_entropy_clock.md.

**Verdict: NO_GAP_FOUND in the declared actual-height, full-mark native
lower bound and fine-age estimate.** Gaussian copy absorption is not
proved and is explicitly left open.

## 1. Exact scalar support, including the receiving boundary

For \(P(x)=x/c+(x/L)^m\), the displayed expression for
\(P''/P'^2\) is correct. Under its stated bound, \(J=P-\log P'\)
is strictly increasing with \(P'/2\le J'\le P'\).
The minimizer of the true receiving cost is therefore exactly the
boundary \(y=0\) below its threshold and the unique \(J\)-inverse above it.

The inequalities \(xP'\le mP\) and
\((1+P)P''/P'^2\le m\) hold with the stated constants.
On the interior \(|A|\le U/4\) branch, the \(J\)-comparison gives the
claimed comparable \(1+P(y_A)\) values and the logarithmic derivative
bound. The derivative formula \(f_x'(A)=P'(x)/P'(y_A)\) follows directly
from the stationarity equation.

At the negative boundary branch, \(f_x'(A)=e^{A+P(x)}\) decreases as
\(A\) moves farther below the threshold. Only an UPPER bound on its
deviation from one is needed when integrating from zero to negative
\(A\). The interior estimate at the threshold supplies exactly that
bound. This verifies the boundary step, including \(x=0\), rather than
assuming an unavailable global concavity of the conjugate.

The cap \(-1-xP'(x)\ge-mU\) handles large negative \(A\).
Convexity of the actual weight gives \(f_x(A)\ge0\) for \(A\ge0\),
which handles large positive \(A\). Thus (6) is global.

## 2. Actual paired marks and full stable integral

The actual reverse dual is a positive mixture of Gaussians with the
same covariance, including the unchanged seed as a latent variable.
Its log-semiconvexity gives the two true shift lower bounds (10).
Monotonicity of the scalar conjugate permits their use.

On the region \(\beta_{\rm obs}|w|^2\le U\), the sum of the two linear
terms is negative quadratic, and their squared sum has exactly the
stated quadratic-score and quartic-covariance pieces. The quartic
piece is paid on that region. The true lower cap on both regions
then gives (11). Multiplication by the same actual even-row value
is legitimate. The radial identity produces (12), with no removed
small or large marks. The favorable height clock is retained and
may be dropped for this lower bound.

## 3. Height entropy and reverse-output score

The endpoint height moment cancels the sending likelihood power
exactly after conditional Holder; output Holder gives the stated
mass bound. Jensen under \(\nu_iC_i/E\) and summation of the two slot
weights yield (14), with no inverse entropy-power constant.

The Gaussian identity in (15) has the correct normalization
\(2^{n\omega_i/2}\). The enlarged covariance retains the SAME actual
seed and the same color mass. Jensen therefore gives (16).

Most importantly, the reverse-output score is handled through the
exact joint measure
\[
 \nu_i(dz)C_i(z)\widehat\pi_i(dy,ds\mid z)
 =F(y)\,dy\,\pi_i(dz,ds\mid y).
\]
Conditional Jensen and the physical Gaussian derivative give (17).
The two factors \(4/\omega_i\) become a total coefficient eight after
the weighted slot sum. This is a valid uniform-in-\(p\) estimate; it
does not confuse forward and reverse posteriors.

The stated finiteness passage is read within the actual TLB/NGE
weighted-prior interface or the explicitly declared positive
regularizations. It does not assert unrestricted differentiability
of a seeded dual for completely arbitrary heavy-tailed inputs.

## 4. Entropy exponents and fine scale

For \(\sigma\le1\), the Holder exponents
\(\sigma/2,1-\sigma,\sigma/2\) sum to one and give the stated
\(X_E^{1-\sigma/2}\) bound. For \(\sigma>1\),
\(U^{1-\sigma}\le1\) gives \(X_E^{\sigma/2}\).
Together with the first term in (12), this proves the exponent
\(\max(\sigma/2,1-\sigma/2)<1\), and the kinetic covariance converts
it to (19).

The shifted true height is nonnegative and dominates the raw folded
height in the fine-face application. The larger Gaussian cutoff has
only logarithmic growth in its sharp-modulus geometry. Its tail and
the high-height weight give an actual \(\exp[-d(\log(1/r))^m]\) bad
mass; the same arbitrary-flag score estimate supplies the copy bound.
The immutable-tag and seed residues retain their stated powers and
vanish on the fixed-exponent schedule. The stronger initial mass
dependence on the fixed physical horizon is explicitly visible.

The low-risk parameter observation assumes the displayed bound on
\(\gamma_X\); it does not silently allow an extra growing covariance
factor. It also does not absorb the moderate-risk Gaussian copy.
In particular a weighted use of the age-channel production identity
has its additional integrating-by-parts coefficient, as the source
correctly records. Faster fine decay alone is not a closure.

## 5. Audit extension to version 2

Version 2, \`d3e1281e8def0675a9b9af092ca315310d6608a9\`, appends
Section 8. I separately reconstructed its finite-slot formulas;
Sections 1–7 retain the audited mathematical statements.

For each slot \(j\), endpoint Holder gives
\[
 \int\nu_jC_j e^{\omega_jP_j}
 \le M_j^{\omega_j}\prod_{k\ne j}V_k^{\omega_k}.
\]
After Jensen and the weighted slot sum, every \(\log V_k\) occurs
exactly \(N-1\) times and \(-\log E\) occurs \(N\) times.
This proves (21), including its lack of an inverse minimum exponent.
For the Gaussian score, the enlarged-covariance factor is
\(2^{n\omega_j/2}\). The weighted sum of its constant terms is
\(2n\log2\), whereas its likelihood-entropy terms contribute
\(4N\log(V_{\rm geom}/E)\). Thus (22) is correct. The actual reverse
posterior identity and the full-mark integration remain unchanged.

For the DFG star slot, the original tag and height stay latent in
\(\nu_*=\nu_0+\nu_1\). Its source-free clock and receiving value are
therefore applied separately to each genuine record. No artificial
single phase height or row is introduced. Normalizing the total
original mass to at most one makes the stated mass hypothesis
literal.

**Version-2 verdict: NO_GAP_FOUND in the appended finite-slot
negative native bound.** It does not supply the missing
native-reserve/copy comparison.
