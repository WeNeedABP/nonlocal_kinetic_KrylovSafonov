# Root audit of the logarithmic pressure smoothing-boundary estimate

Date: 2026-11-17 UTC. Reviewer: /root.
Candidate EPG26 v1:
notes/native_log_pressure_endpoint_cutoff_and_smoothing_power.md,
blob 27c4f6f8b47ea5ab0afc9c5dfabb71cbbfb36aac.
Verdict: NO_GAP_FOUND at the positive Gaussian-age and stated
critical-scaling scope. No zero-noise production is certified.

Root read the complete candidate and reconstructed every estimate.
The complete LME, HMP, NPB and NML inputs had already been read,
including Serre's primary measure theorem and the separate audits.
Root suggested investigating this endpoint bootstrap; that dependence
is disclosed. The complete cutoff and exponent proof was independently
reconstructed after the worker supplied its frozen text.

## Weighted entropy and the physical cutoff

For w^2<=C chi, the half-half determinant product and Cauchy--Schwarz
give int w m^(1+1/(2d))<=C sqrt(B_plus N). The choices w=chi and
w=|chi'| obey this for chi=psi^2. Jensen uses the probability
wm/W_w, since the mass of m at every physical time is one.
The elementary bound log_+m<=log(1+m^(r_*-1))/(r_*-1) proves
the displayed positive-entropy estimate.

For Z=(det C)^(-1/d), on chi>0,
log_+Z<=log(1+sqrt(chi)Z)+(1/2)|log chi|.
Both chosen weights satisfy w sqrt(chi)<=C chi. Jensen and
Z<=tr(C^(-1))/d therefore give the pressure-log estimate.
The integral of |chi'| |log chi| is finite: |chi'|<=C sqrt(chi),
and sqrt(x)|log x| is bounded near zero on the finite support.
The zero-cutoff set has w=0. The uniform lower bound for J then
gives both assertions of EPG7, including the absolute value in
the cutoff-derivative term.

Integrating J_t against the compact physical cutoff gives
-int chi'J, so moving this term to the other side yields EPG8
with its stated sign. The flux and ridge share the heat budget;
the ridge cost eta^(-1) is bounded by eta^(-s_p) for eta<=1.
Absorbing C log(1+N) into a fixed small fraction of N gives EPG9.
Optimizing the remaining scalar eta gives EPG10 with
gamma=s_p/(s_p+1). No physical endpoint was silently erased:
the entropy identity uses its explicit cutoff, while NPB still
contains its genuine time-face divergence.

## Gaussian observation monotonicity

For the same V and increasingly noisy Y, conditional total
covariance gives C_2>=E(C_1|Y_2). Matrix inverse reverses order
and is operator convex. Its vector variational characterization
gives the Jensen step without a commutation assumption.
Taking traces, actual output expectations and the fixed
nonnegative time weight proves N(a_2)<=N(a_1).
The positive ridge ensures all expressions are defined before
any limit.

## Positive-age entropy bound and pressure rate

For large Jbar, EPG7 supplies an exponential lower bound for N.
EPG10 then gives -Jbar'>=c exp(c'Jbar).
At any positive fixed preliminary parameters, Jbar is finite
and absolutely continuous. While it stays above the threshold,
the derivative of exp(-c'Jbar) is bounded below by a positive
constant. Discarding its nonnegative initial value and taking
the starting auxiliary age to zero gives
Jbar(a)<=C+C log_+(1/a). Below threshold the same estimate is
immediate. No uniform Jbar(0) premise is needed.

Integrate EPG9 over [a/2,a]. The monotonicity of N gives
(a/2)N(a) on the left. The integrated heat metric is exactly
Jbar(a/2)-Jbar(a). Its upper bound uses the preceding logarithm
and the uniform lower entropy edge. Optimizing eta yields

    N(a)<=C[(1+log(1/a))/a]^((p-2)/(2p-6)).

The powers for p=6 and finite larger p are correct. Constants
are not asserted uniform as p tends to infinity or dimension
changes. Fixed a permits removal of the preliminary Student
width/ridge by convergence of Gaussian-smoothed actual moments
and Fatou; the resulting observation still contains Gaussian
noise. This is not a zero-noise result.

## Spatial-scale calculation and limitations

NPB plus the negative determinant bound gives
int_I m^(r_*)<=C a^(-gamma/2)log(1/a)^(gamma/2).
At epsilon=r and a=r^2 the total observation is r times a fixed
probability kernel. Its positive probability of displacement
at most r bounds actual occupation of B_r by a constant times
observed occupation of B_(2r).

Holder on that fixed-time strip and spatial ball gives power
[d(r_*-1)-gamma]/r_*=[1/2-gamma]/r_*.
It is negative for every finite p, tending formally to zero.
The logarithmic factor remains. The note correctly claims no
positive concentration gain, density theorem, overlap or target
resolution from this particular chain.

Root's later TRP26 true-last-reset certificate reaches the critical
epsilon^(-1) inverse-pressure bound directly, without this finite-p
power loss. It does not contradict EPG and does not convert either
estimate into a uniform zero-noise budget. The two results have
different proofs and explicit limits.

This is an internal written mathematical audit, not formal
verification or external expert certification.
