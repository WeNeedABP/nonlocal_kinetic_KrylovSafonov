# Small inverse powers: cap error and the honest native limiting interface

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **SPL34**.
Status: elementary exact estimates and a scoped limiting interface.
This note does not claim that the small-power absolute history is
summable; a new source/action payment is needed for that term.

## 1. Uniform cap error for every positive power

Use the actual original height H>=0 and its increasing concave cap
rho_M(H)=MH/(M+H). Let tau,M>0 and

    g_p(H)=(1+tau H)^(-p),       p>0.

Put m=tau M, a=(1+tau H)^(-1), and
b=(1+tau rho_M(H))^(-1). Direct algebra gives

    b-a=(1-a)^2/(m+1-a),       0<=a<=b<=1.

The displayed expression is decreasing in a, so

    0<=b-a<=1/(m+1).

For 0<p<=1, subadditivity of x^p yields the SHARP bound

    0<=g_p(rho_M(H))-g_p(H)<=(1+tau M)^(-p).             (SPL1)

Sharpness follows by H increasing to infinity. For p>=1, the derivative
of x^p on [0,1] is at most p, giving

    0<=g_p(rho_M(H))-g_p(H)<=p/(1+tau M).               (SPL2)

Thus a uniform valid error is C_p(1+tau M)^(-min(p,1)). The earlier
p/(tau M) estimate used in our p>=1 notes must not be silently applied
to p<1. It would contradict the H-to-infinity limit.

## 2. Actual bridge and Hellinger error

On any unchanged original endpoint/bridge law let

    U_M(s)=E[rho_M(H_end)|F_s],
    g_M(s)=(1+tau U_M(s))^(-p).

Conditional Jensen and SPL1 imply, when 0<p<=1,

    g_M(s)<=E[g_p(H_end)|F_s]+(1+tau M)^(-p).           (SPL3)

This estimate does not assume a Markov bridge, a state-only conditional
height, or convergence of an original physical law. The original
receiver is inside the conditional expectation.

For one common finite raw carrier of mass at most M0, let n_i be the
uncapped endpoint-dominated observed populations and n_i^M the capped
bridge populations. The extra term in SPL3 is bounded by delta_M times
the same raw observed population, delta_M=(1+tau M)^(-p). Square-root
subadditivity and output Cauchy--Schwarz show that the additional
Hellinger risk is at most

    C M0 (sqrt(delta_M)+delta_M)
          <=C M0 (1+tau M)^(-p/2).                    (SPL4)

A risk-log envelope adds at most a structural multiple of
sqrt(delta_M) log(e/delta_M). At a FIXED alpha and a fixed positive
fine age epsilon_alpha, integrating the scalar mirror bound dr/r over
[epsilon_alpha,R] costs only the finite log(R/epsilon_alpha). Therefore
this cap error disappears as M increases, provided M is sent to
infinity before alpha decreases and no fixed-M floor is dropped early.

## 3. Positive large-jump action survives by Fatou, not by bounded T

For a fixed original law and channel, U_M increases to U by conditional
monotone convergence; hence g_M decreases to g and the positive
observed populations converge. Wherever both limiting populations are
positive, their Hellinger first-variation ratios and the ULR34 cosh
integrand converge pointwise. The ULR integrand is nonnegative, so
Fatou retains its limiting integral even if it is infinite. No uniform
uncapped bound on T_i is needed for that positive passage.

When native j limits are taken before M, as required to kill the true
exit bound at a fixed cap, a limiting physical law need not be selected.
One may instead retain the relevant nonnegative source/action reserves
as successive scalar liminf quantities, exactly as in
`duality_native_scalar_rectangle_passage.md`, blob
**97725f5aba90a47abb6f12a175cf5fc1ebc954b5**. This identifies a numerical
inequality, not an unproved limit-process representation of the action.
The common-carrier finite-cap bound on first variations remains the
justification for each finite-stage chain rule and for summing true
exit masses linearly.

## 4. What p<1 changes, and what it does not

The algebraic power Young inequality, the finite Hellinger height
completion, and the unrevealed finite-rate ULR34 reserve hold for every
p>0. For 0<p<1 the ULR exponent 1/(p+1)>1/2 produces the stronger
coherent cross-affinity amplification studied separately by root.
SPL1--4 show that cap removal itself does not prevent that choice.

The native positive fine-face classifier also still tends to zero:
with polynomial epsilon_alpha and logarithmic height threshold
z proportional to log(1/alpha), its power term is of order z^(-p/2)
for Hellinger. This goes to zero for every p>0.

However the corresponding ABSOLUTE risk-log history envelope is not
integrable at arbitrarily fine ages for small p. The previous
large-power scalar history theorem cannot be invoked unchanged. A
small-power proof must keep the large-jump/source reserve in the same
signed package and prove that it pays the otherwise divergent history,
or establish a different current-history estimate. The positive action
and its potentially divergent uncapped limit are an opportunity for
that argument, not a proof that the needed uniform upper bound already
holds.
