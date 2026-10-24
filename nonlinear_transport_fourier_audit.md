# Scoped audit of nonlinear transport Fourier contraction

CANDIDATE_VERSION: `affine_phase_occupation.md`, frozen Git blob
`71593f11664fcca8abe8ee32dc977b33d26ca108`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate agent
`/root/proof_route/nonlinear_shf_check`, 2026-10-24. The reviewer inherited
project context and received the proposed steering/scaling mechanism from
the author before reading the complete candidate. The reviewer then read
the complete SHF and SCP sources, independently reconstructed the changed
lemma, exchanged the resulting checks with the author and theorem-interface
worker, and read the final frozen source. This is a disclosed, nonblind
written mathematical review, not formal verification or expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: Complete APO1, including process construction,
measurable branch coupling, every-frequency scaling, projected density and
joint endpoint absolute continuity. Also checked APO3's exact use of APO1
for the explicitly constructed APO2 process, the monotone extension,
killing/submeasure argument, physical-clock weight and Jacobian. The
reviewer read the remaining candidate for context, but this report does
not give a whole-proof verdict on APO2, APO4–APO6, the subsequent PDE
Holder consequence, or the original unrestricted target. A separate
whole-candidate reviewer owns those obligations.

VERDICT: **NO_GAP_FOUND in the stated scope.**

ISSUES: No mathematical correction requested for the frozen version.
Before freezing, the reviewer requested the explicit convention that the
last proposed time equals the starting time when there are no residual
proposals. That convention is present in the reviewed bytes.

## Exact reconstruction of the changed Fourier argument

Let the velocity coefficient have bounds ell,L, with one constant c in
[ell,L] below delta. It decomposes exactly into the full ell-stable
measure, the deterministic common extra measure
`(c-ell)1_(|w|<delta)nu`, and the nonnegative finite residual
`(k-ell)1_(|w|>=delta)nu`. The extra additive noise is synchronous in
SCP, so the meeting tail and maximum-difference estimate are unchanged.
There is no invocation of a rough limiting process.

For a globally monotone bi-Lipschitz b, its continuity, injectivity and
linear growth imply that it maps R onto R. Therefore

\[
 A_\pm=b^{-1}(b(v_0)\pm\pi)-v_0
\]

exist uniquely, have opposite signs, and satisfy
`pi/M<=|A_pm|<=pi/m`. They are measurable, in fact continuous, in v0.
The two jumps at times 1/4 and 3/4 return to v0 and produce accumulated
phase relative to b(v0) equal to exactly plus or minus pi/2. No Taylor
expansion or differentiability of b is used.

The two mark neighborhoods lie in one fixed annulus and their time/mark
widths can be chosen uniformly. Perturbing the skeleton velocity by e
changes its phase by at most M times the time-integrated magnitude of e.
Perturbing a jump time changes the phase by the bounded difference
between its two neighboring skeleton b-values. Thus SHF3's conditional
small-noise argument gives the stated two Borel events with probabilities
bounded below uniformly in delta, the start and all coefficient
oscillations. Conditioning on the complete large-proposal configuration
does not condition the independent small drivers; their state-dependent
acceptances remain predictable, and evenness retains zero small-jump
drift. The conditional squared-maximum bound therefore applies.

Restricting the two events to equal positive mass p gives genuine
subprobabilities of the same original law. At the common end of the
steering interval their velocities are within 2eta. During the future
SCP coupling,

\[
 \left|\int[b(V_q^+)-b(V_q^-)]dq\right|
 \le M H\sup_{q\le\tau}|V_q^+-V_q^-|.
\]

The choice `H=A eta^sigma`, first A large and then eta small, makes both
meeting failure and a phase difference exceeding 1/8 have probability
at most 1/16. On the good event, the terminal velocities coincide and
the phase difference is within 1/4 of pi. Hence the cancellation estimate
holds for every bounded **complex** terminal function, which is the
needed total-variation norm of the Fourier measure. The remaining
subprobability contributes only its mass. The past restrictions and
SCP's explicit Borel coupling kernels supply a measurable construction;
no optimal-coupling selection is hidden here.

For `r=|xi|^(-1/(1+sigma))`, the scaled coefficient remains in the
same class and

\[
 b_r(z)=[b(v_0+rz)-b(v_0)]/r
\]

has exactly the original two bi-Lipschitz constants. The phase rescales
to a constant factor of modulus one times the unit-frequency phase for
b_r (or its negative). Both increasing and decreasing monotone functions
are allowed. Thus one block contracts uniformly at every frequency.
The velocity process is independent of its accumulated coordinate, so
the additive-functional composition rule is exact and yields APO1.3.

## Joint density reconstructed without a moment hypothesis

At each positive deterministic horizon, condition on the complete finite
residual proposal configuration, taking the last proposed time to be the
start if there are no proposals. Acceptance up to that last time depends
only on past additive increments. The remaining additive increment is
independent and contains a positive-time full stable component. The
terminal velocity marginal is therefore absolutely continuous. This is
a qualitative statement, not a uniform receiving-density estimate.

Write the pair law as `pi_v(dz) f_V(v)dv`, and define

\[
 q(\xi,v)=f_V(v)\int e^{i\xi z}\pi_v(dz).
\]

The disintegration makes this jointly measurable; for almost every v it
is continuous in xi. Its L1(v) norm equals the total variation of the
velocity-valued Fourier measure. APO1.3 therefore gives
`integral ||q(xi,.)||_1 dxi<infinity`. Inverse Fourier integration
defines a continuous map z into L1(dv), with norm bounded by the integral
of this Fourier bound.

For an explicit positivity and identification check, convolve the original
law with a Gaussian only in z. Its joint density is
`f_V(v) integral G_epsilon(z-u)pi_v(du)>=0`. The Fourier formula and
dominated convergence show that these densities converge uniformly in z
in L1(v) to the inverse Fourier function. They thus converge in L1 on
every compact z interval, while the convolved measures converge weakly
to the original law. The limit is its nonnegative joint density. This
also gives `sup_z integral h(z,v)dv<=C(t-s)^(-(1+sigma)/sigma)`.
No first velocity moment is needed: cadlag paths are bounded on each
compact sample interval, b is Lipschitz, and characteristic functions
are bounded in absolute value by one.

## APO3 interface and its precise limits

With unit theta=(a,b), let ell(v)=a+bv, m(v)=-b+av, and on a good band
J let epsilon be the sign of ell. The direct derivative calculation is

\[
 \frac d{dv}\frac{m(v)}{|\ell(v)|}
 =\frac{\epsilon[a\ell(v)-b m(v)]}{\ell(v)^2}
 =\frac{\epsilon}{\ell(v)^2}.
\]

Its lower/upper derivative bounds are D_J^(-2), d_J^(-2). Affine tangent
continuations beyond the finite endpoints preserve global monotonicity
and these bi-Lipschitz constants. Extending the jump coefficient outside
J by c_J also preserves the displayed scalar ellipticity interval.

For the actual APO2 process, `a0=c_J|ell|` on J. Its operational time
therefore satisfies `dq_band/dq_oper=|ell|/a0=1/c_J` until exit. The
band law is literally a deterministic rescaling of the same additive
stable and finite-proposal recursion. The phase coefficient becomes
`A(y_start+epsilon q,v,w)/|ell(v)|`, independent of z. Thus APO1 applies
without an unproved uniqueness assertion for a rough martingale problem.

The original law stopped on leaving J is a submeasure of the extended
endpoint law. Domination transfers its projected density and joint
absolute continuity, without asserting that the killed Fourier norm
itself obeys the un-killed estimate. The rotation (t,x) to (y,z) has
absolute determinant one. Its inverse gives
`dt/dq=(epsilon a-b m(v)/|ell(v)|)=1/|ell(v)|>0` on J. This justifies
the occupation weight and allows its bound by d_J^(-1). No positive
physical clock is required for the unused extension outside J.

SOURCE_AND_HYPOTHESIS_CHECKS: Full SHF source at
`e9de79a9fab9997e16dfa03e76c0e0ac93eed51e` and full SCP source at
`45292c4a2feb92d0188446803beb88193493c48b` were read and their exact
changed interfaces checked. SCP1 explicitly permits the common additive
excess; SHF3–SHF5 supply the inspected conditional steering, equal-mass
coupling and semigroup architecture. No new external theorem is used
for the nonlinear adaptation or the joint-density passage. The scalar
kernel's independence of accumulated position remains essential.
