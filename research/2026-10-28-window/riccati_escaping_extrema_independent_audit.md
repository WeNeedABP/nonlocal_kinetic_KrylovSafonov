# Independent source and proof audit of escaping Riccati extrema

CANDIDATE_VERSION: `counterexample_probe_escaping_extrema.md` (EEX), Git blob
`a34f25fed3fc6224507d4e9f10602e9c3f27b63c`, with the separately audited RRM, REX and ROS
dependencies linked in the candidate.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root/reset_trace`, a separately running
agent, read the full candidate, reconstructed EEX3--6, and independently
retrieved the primary PDF cited below. This is written mathematical scrutiny,
not formal verification or external peer review.

SCOPE_CHECKED_AND_NOT_CHECKED: the bounded $C^2(\mathbb R)$ Riccati Pucci
profile theorem for $1<\sigma<2$, including its external compactness input.
No conclusion at $\sigma=1$, for unbounded or nonsmooth profiles, or for the
unrestricted kinetic Hölder target is asserted.

VERDICT: NO_GAP_FOUND in the stated scope.

## Primary-source interface

Independently opened Chang-Lara--Dávila,
[*Hölder estimates for non-local parabolic equations with critical drift*,
arXiv:1408.0676v1](https://arxiv.org/pdf/1408.0676), dated 4 August 2014.
Inspected Definition 2.3 on printed page 5 and Corollary 7.1 on page 37.
The corollary gives local Hölder control from both extremal inequalities
and the stated weighted tail/source norms, for the bounded-drift operator
class in that definition. It does not require kernel derivatives.
For the candidate, choose source parameters
$\lambda_* =\lambda/(2-\sigma)$, $\Lambda_* =\Lambda/(2-\sigma)$,
and drift bound $4a$. Evenness annihilates the annular first moment, while
$r^{\sigma-1}\le1$ preserves the drift bound at smaller scales. The
globally bounded, time-independent rescaled functions satisfy both source
inequalities after enlarging the operator family; their weighted tails
are uniformly bounded. Thus the source supplies the claimed local
compactness, with constants independent of the sequence index.

## 1. The global extremum escapes in the correct direction

For every fixed finite starting point, RRM and REX provide a bounded
harmonic martingale whose first passage to $[R,\infty)$ is finite and
strictly before its positive explosion. Bounded optional stopping gives
$F(z)\le\sup_{y\ge R}F(y)$. Taking the infimum over large $R$ and then the
supremum over finite $z$ proves
$\sup F=\limsup_{R\to\infty}F(R)$. Thus one can choose an escaping
near-global-maximum sequence; no pre-existing outflow trace is used.

## 2. Rescaling controls the drift exactly

For $\delta_n=R_n^{-2/(\sigma-1)}$ and
$g_n(y)=F(R_n+\delta_ny)$, scaling the centered operator contributes
$\delta_n^\sigma$ and scaling the derivative contributes $\delta_n$.
The resulting drift is therefore

$$ b_n(y)=a\delta_n^{\sigma-1}(R_n+\delta_ny)^2
         =a(1+\delta_ny/R_n)^2. $$

It converges locally uniformly to $a$ and is at most $4a$ on each fixed
compact for sufficiently large $n$. The coefficient need not be bounded
outside the compact equation region: the receiving tail estimate uses
the global function bound, not the exterior drift. Finite coverings and
the checked source estimate yield local uniform compactness on every
fixed interval, followed by a diagonal subsequence on the line.

The bounded local uniform limit $g$ satisfies $g(0)=S=\sup F$ and $g\le S$.
The patched viscosity passage retains every tail. On a fixed small mark
ball use the touching test; on bounded exterior mark regions use local
uniform convergence; beyond a growing radius use the common bound and
the integrable $|w|^{-1-\sigma}$ tail. The locally converging drift then
gives the stated limiting sandwich.

## 3. The limiting maximum principle gives exactly the needed modulus

At the global maximum zero, patch the constant upper test $S$ into $g$
on any radius-$\rho$ ball. Its derivative is zero and all centered
increments are nonpositive. The relevant viscosity inequality is
$0\le M^+g+ag'$, so

$$
0\le-\frac\lambda2\int_{|w|\ge\rho}
[2S-g(w)-g(-w)]|w|^{-1-\sigma}dw\le0.
$$

Continuity forces the nonnegative deficit to vanish outside the ball.
Since its radius is arbitrary, $g\equiv S$. Non-strict touching is
legitimate; alternatively strictify the test by a small positive quadratic
term and then remove it.

Every convergent subsequence of the rescalings has this same constant
limit. Local compactness therefore implies the required modulus along
the entire selected near-extremum sequence, for each fixed finite $L$:

$$ \sup_{0\le h\le L\delta_n}|F(R_n+h)-F(R_n)|\longrightarrow0. $$

This is a sequential critical-scale modulus derived from the equation,
not a global derivative estimate imposed as an extra hypothesis.

## 4. The two limits in the outflow estimate are legitimate

Fix $L\ge L_*$ and put $\ell_n=L\delta_n$. For large $n$, this is an
admissible ROS scale, and any fixed starting point lies below $R_n/2$.
The occupation error is exactly

$$ R_n^{-2}\ell_n^{1-\sigma}=L^{1-\sigma}. $$

The ROS constants are independent of this fixed $L$. First sending $n$
to infinity uses the derived modulus and $F(R_n)\to S$, giving
$|F(z)-S|\le C\|F\|_\infty L^{1-\sigma}$. Only then sending $L$ to infinity
proves $F(z)=S$, because $\sigma>1$. This does not exchange the modulus
and large-prefactor limits.

## Audited conclusion

The bounded $C^2$ Riccati Pucci profile is constant for $1<\sigma<2$ without
monotonicity, a trace, or derivative-growth assumptions. Together with the
separately audited subunit proof, this excludes the stated one-dimensional
degree-zero stationary profile architecture at every noncritical order.
The critical order $\sigma=1$ and arbitrary kinetic space/time dependence
remain outside this conclusion.
