# Independent audit of the common-field joint focal construction

Date: 2026-11-01, audit completed after the observed 21:23:18Z clock.
Auditor: `/root/carrier_packing`.
Source: `root_common_field_terminal_velocity_graph.md`, Git blob
`6c8bbaf18a621a38187ca2b426df55a379f8bd91`.
Verdict: no gap found in JFG1--JFG8, with the stated one-terminal-time
scope. This is an actual uniformly stable common-field law, not merely
a family of compatible endpoint couplings.

## AJF1. Schedule, positivity, and the exact forward equation

The order of choices is noncircular. At the start of stage n, the
previous polynomial is known, while its degree, Wiener norm, and
positive minimum also have deterministic bounds independent of the
yet-unknown next endpoint. Choose h_n after the previous frequency;
then choose k_n after h_n; then choose h_(n+1). The bound

    h_n ||fhat||_1 (h_n D_y+D_v)^sigma <= delta_n min f

controls the old-mode error for every possible endpoint before T.
Multiplication by the new cosine and contraction of old Fourier
coefficients preserve precisely the stated degree and Wiener bounds.

During the ramp, every shifted frequency satisfies

    |g(m +/- k_n)+l -/+ 1| >= c h_n k_n.

The relative inverse error tends to zero as k_n increases while all
old data are fixed. Comparing its uniform norm with min f therefore
does give the pointwise inverse estimate, despite possible small
values of f. The additional lower bound on k_n makes the q correction
at most (epsilon/4) f. Both rho and q remain positive with a fixed
ratio bound independent of n.

Differentiating rho gives exactly

    rho_t' = -L_g p_t + epsilon H_n' f phi_n = -L_g q_t.

After the ramp, the new mode is held in rho while q=p; this is still
the same identity. No inversion is used when a new eigenvalue crosses
zero. Old-mode crossings give C1 time dependence of p, since the
multiplier exponent has a continuous derivative; no higher time
regularity is needed. The source's corrected C1-in-time wording is
sufficient for the subsequent duality argument.

## AJF2. The finite-stage duality does not require phase ellipticity

For a backward equation, reverse time so that its principal part is
-a L_g. For |alpha|<=m, pair the differentiated equation with
a^(-1)D^alpha u. The leading term is exactly

    -||L_g^(1/2)D^alpha u||_2^2.

A lower coefficient term has, up to its sign, the form

    <c D^alpha u, L_g D^(alpha-beta)u>,  |beta|>=1.

Write it as

    <c L_g^(1/2)D^alpha u,
                         L_g^(1/2)D^(alpha-beta)u>
      + <[L_g^(1/2),c]D^alpha u,
                         L_g^(1/2)D^(alpha-beta)u>.

The second factor in each pairing is bounded by C||u||_(H^m), since
|alpha-beta|+sigma/2 <= m-1+sigma/2 < m. The commutator is L2 bounded:
the directional jump representation for the half power has coefficient
increment bounded by C min(|w|,1), whose integral against
|w|^(-1-sigma/2) dw is finite. This bound is uniform for bounded g,
including g=0. Young's inequality absorbs the first factor's small
multiple of directional dissipation; the rest is C_m||u||_(H^m)^2.
The positive time-dependent weight contributes another term of this
last form. Adding epsilon_visc Delta gives the usual weighted
gradient dissipation and a bounded epsilon_visc remainder.

Thus each finite stage has viscosity-independent estimates in every
H^m, without claiming that the one-dimensional dissipation itself
controls phase derivatives. Time derivatives are controlled in
H^(m-2), since sigma<2. Compactness and the equation give a limiting
C1-time, spatially smooth bounded backward test. Ito duality therefore
identifies the explicitly constructed rho with the actual torus law.
The same reasoning applies separately across the finitely many stage
interfaces before any fixed time less than T.

## AJF3. Actual real process and truncations

On each finite stage, a^(1/sigma) is bounded and globally Lipschitz in
the real periodic state variables. Compensated small driving jumps
have finite L2 norm; large driving jumps are finite in number on each
compact interval. Picard iteration and interlacing therefore construct
the stated strong stage solution. The lack of a global first moment
for some sigma does not enter this argument.

All stage multipliers are bounded by the same constant. Their
concatenated small-jump integral has a bounded global L2 bracket on
[0,T]; the large-jump integral has only finitely many summands there.
Both hence extend cadlag through T. A deterministic time T has no
driving jump and no added terminal jump. With g'= -1, integration by
parts gives X=Y-gV and X'=V, including at the endpoint by continuity
of the time integral of the bounded cadlag path V.

Changing a driving mark z to w=a^(1/sigma)z transforms the Levy
density into c_sigma a |w|^(-1-sigma). The difference between driving
and physical symmetric truncations has zero integral by oddness on
the symmetric annulus. There is therefore no hidden drift or loss of
increment evenness. The coefficient is one fixed Borel function of
(t,x,v); growing spatial derivatives as t approaches T do not alter
its pointwise stable lower and upper bounds.

## AJF4. The limiting graph identity is exact

The inequality k_n>4 sum_(j<n)k_j+4 rules out every unwanted Fourier
representation needed for normalization, one-digit means, and
two-digit covariances. For fixed v the Riesz product satisfies

    E exp(i k_j y) = (epsilon/2) exp(i v),
    E exp(i(k_j-k_l)y) = epsilon^2/4  (j != l).

These identities yield exactly JFG17. The same frequency separation
also ensures that every fixed joint Fourier coefficient of Q_n
stabilizes. Probability compactness on the torus and uniqueness of
Fourier coefficients give a unique weak limit mu_R.

From JFG12,

    f_n/[f_(n-1)(1+epsilon phi_n)]
             is in [1-delta_n/(1-epsilon),
                    1+delta_n/(1-epsilon)].

The summability of delta_n gives two uniform positive comparison
constants. Passing the measure inequalities to the weak limit is
legitimate using continuous nonnegative test functions. Pathwise
convergence at T identifies this weak limit with the actual terminal
law. Consequently that law is equivalent, with bounded densities in
both directions, to mu_R.

The dyadic subsequence is enough: the L2 bounds are summable along
N=2^m, so both the Haar zero limit and the mu_R nonzero limit hold
almost surely. The resulting Borel set of y's is Haar null and
carries all terminal position mass. Its limiting phase determines
exp(i V_T) exactly. A countable cover by bounded intervals shorter
than 2pi then supplies a positive-mass ordinary velocity graph.

## AJF5. Scope retained

This proves an actual common-field singular terminal law and an exact
terminal velocity decoder. It does not prove any graph occupation on
a positive-measure time set, any failure of the classical Holder
target, or a failure of an estimate that averages source times and
terminal ages as in the occupation-weighted TGI argument. Separate
conditioning experiments at this one focus require their own audit.

