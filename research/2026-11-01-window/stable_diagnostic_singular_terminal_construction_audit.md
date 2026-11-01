# Independent audit of the stable singular terminal construction

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Source: `lower_activity_stable_singular_terminal_construction.md`.
Audited git-blob SHA: `2f8cbf2760559d6748103b552b29e356fe60413d`.
Verdict: NO_GAP_FOUND in the actual auxiliary construction, including
the revised finite-stage marginal identification. It proves singular
terminal POSITION for one actual stable-comparable common state field.
It does not prove positive-time singular spatial occupation, a singular
conditional hidden-innovation experiment, or a counterexample to the
authoritative backward Holder estimate.

## STA1. The inverse, zero mode, and uniform positivity

Let D be the finite degree of the preceding positive polynomial f.
For k>2D, the two frequency bands of f cos(kx) lie in
[k-D,k+D] and their negatives, so the constant mode is absent.
The mean-value theorem on those bands gives exactly the stated
k^(-sigma-1) inverse-symbol error. The sum involving
|m||fhat(m)| is finite. Increasing k until that error is at most
k^(-sigma) min(f) gives the pointwise bound

    |L^(-1)(f cos kx)|<=2 k^(-sigma)f(x).

This is a relative pointwise bound, and it remains obtainable when
min(f) is very small; the construction places no upper limit on k.

The heat error is similarly relative. The contraction identity

    P_u f-f=-integral_0^u P_s Lf ds

gives the sup bound u||Lf||_infinity. The frequency choice
Delta||Lf||_infinity<=delta_n min(f) therefore gives
|P_u f-f|<=delta_n f for the ENTIRE stage.

The choice Delta=c k^(-sigma) cancels the inverse's leading frequency
scale. With epsilon=1/8, delta_n<=1/64 and c>=8 M_H, both rho and q
have the stated uniform positive multiples of f. Their quotient
indeed lies in [1/2,2], with slack. The mean of rho is one.
Differentiating rho yields

    -L P_u f+epsilon H'(u/Delta)f cos(kx)/Delta,

which is exactly -Lq. No inverse of a nonzero mean, no negative
density, and no approximation of the forward equation occur.

The q/ rho scalar multiplier is material: this construction does not
attempt to invert the uncanceled old low modes through a narrow-shell
operator. All inverse use here is on the explicitly mean-zero high band.

## STA2. Stage errors and the singular Riesz limit

The next f is again a positive finite trigonometric polynomial of mean
one. Its degree is at most k plus the preceding degree. Hence
k_n>4 sum_(j<n)k_j+4 enforces all needed high-band and dissociation
conditions inductively. Every other stage requirement is also an
eventual lower bound on k_n, including the prescribed small duration.
Thus the simultaneous inductive choice is valid.

The end-stage error is bounded by delta_n f_(n-1), not merely an
absolute constant. Division by the positive new factor gives the
relative error delta_n/(1-epsilon). Its summable product has a
strictly positive lower limit and finite upper limit. This proves
c_* Q_n<=f_n<=C_* Q_n uniformly in n, even though the minima of the
individual densities may tend to zero.

The strong separation makes signed sums with digits -1,0,1 unique:
in a difference of two such sums, the largest frequency dominates
twice the sum of all earlier frequencies. It also excludes 2k_j
from every such signed sum. These facts give all three displayed
Riesz moments, including zero cross covariance of the centered
cosines. Consequently the variance of their average is O(1/N)
under both normalized Lebesgue measure and the Riesz law, with
different means. The dyadic Borel--Cantelli argument proves genuine
singularity. Fourier-coefficient stabilization and density of
trigonometric polynomials establish existence and uniqueness of the
Riesz weak limit before that argument is used.

The initial idle interval is consistent: a=1 preserves the uniform
circle law, and the durations have total S<U/2. Thus every chosen
stage starts with exactly the preceding prescribed density and the
stages accumulate at the desired U.

## STA3. Actual finite-stage process and its marginal

The positive smooth periodic multiplier a^(1/sigma) is globally
Lipschitz in space on each ONE finite stage, and bounded uniformly
in all stages. The compensated small-jump Picard construction uses
the finite driving integral of |z|^2 below one. Interlacing finitely
many large jumps gives the real-line solution without needing a
large-jump first moment. Uniformity of the stage Lipschitz constants
as the stage index grows is not needed for this successive
construction.

The real-line generator on periodic tests is -aL. Thus the required
forward equation on the circle is exactly partial_u rho=-L(a rho).

The revised finite-stage duality argument is adequate. Reversing the
backward terminal problem gives v_t=-aLv. Its weighted energy is

    d/dt integral v^2/a
      =-2||L^(1/2)v||_2^2-integral v^2 a_t/a^2.

At spatial order m the commutator has highest derivative order
m+sigma-1, strictly below m+sigma/2 because sigma<2. When that
order exceeds m, Sobolev interpolation and Young inequality absorb
it into the leading dissipation plus a multiple of the H^m energy;
when it is at most m it is directly lower order. Smooth coefficient
multiplication is bounded on these fixed-stage Sobolev spaces.
All coefficient derivatives, including a_t, are finite on the one
closed stage. The constant mode is paid by the weighted L2 energy.

The implicit resolvent is coercive on H^(sigma/2) after division by a.
Lax--Milgram and smooth elliptic bootstrap give smooth steps; the
preceding estimates and compactness give the finite-stage smooth
backward solution. Equivalently these details supply the usual
finite-stage smooth parabolic fact without any uniform rough-limit
regularity. Bounded smooth periodic tests admit Ito's formula under
the stable jump law, since their generator integrals converge.
Backward duality therefore identifies the actual probability
marginal with the explicit smooth rho. No endpoint density theorem
at the accumulating terminal time was assumed.

## STA4. Accumulation and the real-line singular law

All stages are driven by the same stable process and concatenate
consistently. Their predictable multiplier is bounded above and below
uniformly. Extending that integrand at and beyond U gives a well-defined
stable stochastic integral through U: its compensated small-jump
part has finite L2 bracket and its large-jump part has finitely many
jumps on the finite interval. Hence there is an actual cadlag
integral, not merely a sequence of unrelated laws.

At the deterministic time U the stochastic integral jump is its
predictable multiplier times Delta Z_U, which is zero almost surely.
Therefore the left stage endpoints converge almost surely to Y_U.
Under physical jump truncation, the difference from the driving
truncation is an integral over a symmetric finite annulus, so the
drift correction is zero. The actual row is a c_sigma|w|^(-1-sigma)
with the same fixed stable bounds through the accumulation.

Testing the finite-stage relative comparison against nonnegative
continuous functions and passing to the two weak limits gives
c_* mu_R<=mu<=C_* mu_R. In particular the actual terminal circle law
is supported on a Lebesgue-null Borel set. Its countably many real
lifts are also null, and the real terminal variable is supported
on their union. The torus normalization has not changed the
real-line jump kernel.

## STA5. Exact focal lift and the actual common state field

The deterministic stable integral defining Ztilde has control measure

    g(s)^(-sigma)du(s)=ds.

Its increments are therefore independent, stationary, and have the
stated standard symmetric stable characteristic exponent. The
deterministic stable integrability norm is finite up to T, despite
the divergent pointwise factor 1/g. Its cadlag extension at T is
legitimate. All identities can first be proved on [0,T-eta] and
then passed to T.

The bounded actual coefficient remains predictable under the
deterministic increasing time change. Stochastic integral
associativity gives dY_(u(t))=g(t)dV_t for t<T. Since g is continuous
of finite variation, integration by parts contains no quadratic
covariation correction and gives

    d[Y_(u(t))-g(t)V_t]=V_t dt.

Thus X is the actual kinetic position and is continuous. The finite
cadlag V has g(t)V_t->0, while Y_(u(t))->Y_U, proving X_T=Y_U.
The pre-jump identity Y_(u(t)-)=X_t+g(t)V_(t-) yields precisely the
displayed common STATE-FIELD row. Its multiplier remains in [1/2,2]
at every physical time and phase point; a single chosen value at T
has no compensator effect.

No independent Gaussian component of the physical endpoint and no
additional path-law selection is inserted. The conclusion is a real
singular terminal spatial law for an actual conservative kinetic law.

## STA6. Optional smooth initial phase strengthening

This is an independent consequence, not needed for the audited source.
One may remove the initial velocity delta while preserving the terminal
conclusion. Choose a nonnegative compact C-infinity function phi on R
whose 2pi-periodization s(y)=sum_m phi(y+2pi m) is strictly positive.
For example its positive interior can contain one closed fundamental
period. Then

    p0(y)=phi(y)/(2pi s(y))

is a compact smooth probability density with uniform circle
periodization. Take Y0 with density p0 and independent V0 with any
compact smooth probability density q0. Run the SAME Y equation and
coefficient, set

    V_t=V0+integral_0^t b_s dZtilde_s,
    X_t=Y_(u(t))-g(t)V_t.

Then X0=Y0-T V0 and the initial joint phase density is

    p0(x+T v) q0(v),

which is C-infinity and compactly supported. The modulo initial law
is still uniform, so every stage and terminal argument is unchanged.
The exact endpoint identity remains X_T=Y_U, hence terminal spatial
singularity also occurs from a smooth compact phase initial density.

This strengthening still does not produce positive-time singular
occupation or contradict the backward Holder target.

