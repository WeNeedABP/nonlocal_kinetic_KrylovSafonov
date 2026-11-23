# Independent audit of the scalar stable terminal Riesz cascade

Date: 22 November 2026. Reviewer: `/root/original_communication`.
Candidate: STR35,
`challenge_scalar_stable_terminal_riesz_cascade.md`, exact Git blob
`e60a37826454c2715f6f10ff2be2db6ca0f694d0`.
Verdict: **NO_GAP_FOUND at the stated two-different-row finite-stage scope**.

I reconstructed the actual scalar semigroups, the density-multiplication
error, the finite product score, the common deterministic start, and the
inverse kinetic forecast construction. No native common-row example,
occupation singularity theorem, or target counterexample is established
by the candidate, and none is needed for its stated endpoint warning.

## 1. Actual scalar rows and reversibility

For epsilon=(Lambda-lambda)/(Lambda+lambda) and
gamma=2lambda Lambda/(lambda+Lambda), the extrema of gamma/(1±epsilon
cos) are exactly lambda and Lambda. The unit-period density b=1±epsilon
cos has integral one. The time change of a symmetric stable process
with clock density 1/a is conservative because that density is bounded
above and below; its generator is a(x)L, with the complete stable tail
and zero symmetric-truncation drift.

The identity a b=gamma gives

    int b f (a L g)=gamma int f L g,

so b dx is both invariant and reversible. Thus the Lebesgue-adjoint
formula P_t^*f=b P_t(f/b) is exact. It is not an approximation using an
unproved density for a rough adjoint.

The torus Fourier eigenvalues of the specified generator are
-c_sigma(2pi |n|)^sigma. Minimizing weighted variance over constants
and then using the ordinary Fourier Poincare inequality gives
E_b(u)<=b_max D(u)/ell_sigma. The energy derivative is -2gamma D(u),
so the exponential L2(b dx) mixing estimate for 1/b has the displayed
structural constants.

## 2. The fine-cell multiplication lemma keeps all three errors

On functions of nx, the complete stable generator scales by n^sigma;
the coefficient a(nx) has the same cell symmetry. This proves the
exact fast-cell identity, including on the real periodic extension.

For a fixed continuous slow f, subtract f(x) INSIDE the actual
semigroup expectation. The full stable-upper maximal displacement
estimate bounds the probability of a real displacement larger than
delta by C t delta^(-sigma), uniformly in n and x. On its complement
the ordinary modulus of f applies. Division by b_n is harmless because
b_n has the fixed positive lower bound 1-epsilon.

The remaining scalar factor is f(x)[P_t(1/b_n)-1]. Its L1 integral
after multiplication by b_n is bounded by ||f||_infinity times the
weighted L2 norm from the cell mixing estimate. This reconstructs
R5 with, separately, the modulus error, the slow-displacement error,
and the fast-cell mixing error. Taking delta first, the mixing time S
second, and an arbitrarily large odd n last makes all three small with
t=S/n^sigma. This order remains valid for both signs and any finite
list of already fixed smooth ideal densities.

## 3. Finite cascade and score moments

The ideal products have unit integral: n_j>4sum_(l<j)n_l excludes
nonzero zero-frequency relations with digits in {-1,0,1}. The same
strict lacunarity excludes all unwanted relations after multiplication
by one or two score factors. The largest active frequency then has
nonzero coefficient of absolute value at least one, whereas the
sum of all lower contributions is at most three times their frequency
sum. It cannot cancel the largest frequency.

The surviving elementary moments are therefore

    E cos(2pi n_j x)=±epsilon/2,
    E cos(2pi n_j x)^2=1/2,
    E cos(2pi n_j x)cos(2pi n_k x)=epsilon^2/4, j!=k.

This gives precisely the mean and variance of Q_N in R12. The bound
2/(epsilon^2 N) for each classification error is a valid coarse form
of Chebyshev's inequality. Odd frequencies give Q_N(x+1/2)=-Q_N(x).
Its zero set has measure zero because it is a nonzero trigonometric
polynomial, so the test set has exactly half the torus measure.

At stage j the ideal input f_(j-1) is smooth and already fixed.
The exact Markov adjoint contracts L1, which propagates the previous
error without multiplying it by ||b_n||. Adding the new R6 error then
gives total error at most eta_N. The initial constant-rate interval
preserves the uniform initial law. All stages fit in the fixed horizon,
and their number is finite for every N.

## 4. Same deterministic start and actual real-line endpoint laws

The error bound with uniform initial law is the integral, over one
period, of the SUM of the two deterministic-start errors. Hence a
single x_N works for both schedules at once. Translating the two rows
and the test set together moves this common start to zero and leaves
all coefficient and half-measure properties unchanged.

The real-line process with periodic scalar coefficients projects to
the torus process. Therefore the same periodic set separates its two
real-line endpoint laws with error e_N. For any common submeasure nu,

    nu(total)<=mu^+(A_N^c)+mu^-(A_N),

so the common-mass bound does not require a separate real-line
density argument. Intersecting the unfavorable periodic set with an
integer-length interval preserves the asserted half-volume property
and can only reduce its endpoint probability.

## 5. Kinetic forecast realization and the terminal singular factor

With Z_t=X_t+(T-t)V_t, the physical transport cancels. A velocity mark
w becomes (T-t)w, and full stable homogeneity multiplies the forecast
row by (T-t)^sigma. The deterministic clock
tau(t)=int_0^t(T-r)^sigma dr therefore gives exactly the claimed
nonkinetic scalar schedule. The time switches remain finite after
this transformation.

Existence is available directly at every finite N: the prescribed
positive scalar rate is smooth and periodic in its forecast argument,
has bounded spatial derivatives at that fixed stage, and is piecewise
measurable in time. Its stable amplitude a^(1/sigma) is globally
Lipschitz in the physical phase variables on each time piece. The
usual constant-stable driving construction consequently gives the
claimed actual kinetic law, with the same full bounded scalar row.

The inverse description dV=(T-t)^(-1)dZ is also consistent. The
vanishing forecast intensity (T-t)^sigma exactly cancels the mark
dilation, leaving a full velocity compensator between the same two
fixed stable bounds. Symmetry removes the finite-annulus correction
when the truncation scale changes. The transformed small jumps have
finite total compensated quadratic activity on every fixed bounded
mark range, and the large jumps have finite rate. Thus the velocity
process has a finite cadlag endpoint as t increases to T. In particular
(T-t)V_t tends to zero almost surely, and X_T=Z_T. No receiver tail
is cut off in this argument.

## 6. Scope of the passed result

For every fixed strict scalar ellipticity interval and every positive
terminal horizon, the finite constructions defeat a uniform
arbitrary-CROSS-ROW common-mass bound and a universal terminal
minorization of all half-measure spatial sets. They do not provide
two coded populations under ONE common original row. They also do
not supply complementary global native heights or a classical
solution violating the target Holder estimate.

The distinction between terminal marginals and ordinary-time
occupation is retained. The construction spends its fine stages
near one terminal time; it does not refute a time-integrated same-row
communication statement. No limiting singular process is needed for
any conclusion audited here. No repair was requested.
