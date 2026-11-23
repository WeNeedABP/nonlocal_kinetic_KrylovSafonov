# Independent audit of SRJ36 v2

Date: 2026-11-21 UTC. Auditor: `/root/height_particles`.

Candidate: `../notes/current_same_receiver_observer_jensen_gap.md`, exact
Git blob `91938dc8f0d3c5d7d19e9561bda0be3855fd001d`.

**Verdict: NO_GAP_FOUND in the stated exact scalar and frozen-observer
scope.** This is not an audit of a complete copy-clock payment, a
physical-time differentiation with a changing normalization, or the
target theorem. All of those remain outside the candidate's claims.

## 1. Independence and version

The auditor authored the DHC36 scalar antecedent and previously audited
JRC36. The new same-receiver decomposition, exact curvature measure,
conditional observer normalization, and variance consequences in SRJ36
were independently reconstructed here. The author and root had already
identified the KL interpretation; the auditor did not co-develop it.

The frozen v1 was `70b389c7976cacac71feaa9b7e6e890488e2eed5`.
The auditor requested one precision correction: when Q=2e the lower
endpoint exp(-Q/2) equals the true scalar boundary exp(e-Q). The v2
candidate expressly interprets the curvature comparison almost
everywhere and records the absence of a boundary atom. No mathematical
formula changed. The author preserved the exact v1.

## 2. Exact integration before scalar minimization

Put a=A_0 dP/dy, b=ra, rbar=E_P r and

    Phi(r)=inf_(Y>=0){r g(Y)/g(H)+b_H(Y-H)}.

For one actual physical receiver Y, the integrated actual objective is
the same objective with sending and receiving weights A_0 and A_1.
Consequently subtracting the separately minimized objectives from the
integrated one gives exactly

    integral R_y(Y)dy
       =R_int(Y)+g(H)A_0[Phi(rbar)-E_P Phi(r)].

This proves J4 and J5, including their sign and original factor
g(H)A_0. No change of receiver, physical row, or height law enters the
calculation. A conditional distribution of the actual Y can be
integrated afterwards. If an actual tangent objective has infinite
expectation, the equality is read as an equality of nonnegative
extended remainders plus the finite displayed Jensen term; it does not
authorize subtraction of two infinite actual currents.

The elementary bound -b_H H<=Phi(r)<=r proves integrability of Phi
under E_P r<infinity. In particular no hidden log-ratio moment is
needed for J4 or J8.

## 3. Curvature and all-tail identity

For Q=e^(1+epsilon H), the interior minimizer satisfies

    Q_*=Q+log r,
    Y_*' =1/[epsilon r(Q+log r)],
    g'(Y_*)=-epsilon exp[-(Q+log r)]/T(1).

Envelope differentiation therefore gives exactly

    -Phi''(r)=kappa(Q)/[r^2(Q+log r)]

on r>r_0=e^(e-Q). On 0<r<r_0 the active constraint is Y=0 and
Phi is affine. Both branches have derivative g(0)/g(H) at r_0, so
there is no curvature atom. This independently verifies J6, including
the factors r^2 and Q+log r.

Subtract the affine continuation of the boundary branch. Its remainder
is minus the integral of (r-s)_+ against the nonnegative curvature
measure. This measure has finite mass: its lower endpoint is positive,
its denominator Q+log s is at least e, and its tail is of order
1/(s^2 log s). Thus each pointwise representation is valid. Averaging
it and cancelling the affine part proves

    Phi(E r)-E Phi(r)
       =integral_(r_0)^infinity
          kappa(Q)[E(r-s)_+-(E r-s)_+]
          /[s^2(Q+log s)] ds.

Tonelli applies to the nonnegative call-option differences, with finite
value also guaranteed by the preceding integrability bound. All small
and large ratios remain represented. The separate log-curvature
identity in J9 starts at zero and can diverge; it cannot replace J8
globally.

## 4. Conditional KL, variance, and Hellinger

If Q>=2e and |log r|<=Q/2, then Q/2<=Q+log r<=3Q/2 and
Q<=kappa(Q)<=Q+1. These imply the constants 2/3 and 3 in J10.
At Q=2e the single boundary endpoint has no curvature atom, so the
closed-interval concavity comparison remains valid. Comparing with
the curvature of log proves both sides of J11.

The receiving observer law is exactly P'=rP/rbar. Hence

    KL(P||P')=log rbar-E_P log r.

It includes the same frozen test as P; it is neither a bare noise law
nor a changed physical transition. For E={|log r|<=Q/2}, conditioning
P' on the same event gives r P_E/E_(P_E)r. Decomposing the total
concavity gap into its two within-event gaps and the gap between
conditional means proves J13 with the necessary factor P(E). The
complementary contribution stays nonnegative and has not been
discarded under an unstated smallness claim.

For A=log r on E, differentiating
Lambda(t)=log E_(P_E) exp(tA) gives Lambda''(t)=Var_(P_t)(A).
The integral Taylor formula at zero proves exactly

    KL(P_E||P'_E)=integral_0^1(1-t)Var_(P_t)(A)dt.

Bounded A justifies each derivative. Jensen applied to
exp[(1/2)log(dP'_E/dP_E)] gives KL>=-2 log Aff, and
-log Aff>=1-Aff gives the stated squared Hellinger bound. The
local expansion J16 also checks: cancellation of the linear Taylor
terms leaves -(1/2)Phi''(1) times the variance of the first-order
ratio increment. Its dominated second-order hypotheses and Q>e are
essential and are expressly retained.

## 5. Scope of the retained reserve

The original current factor is g(H)A_0, followed by the original
physical source and mark measure. It is part of the same actual
nonnegative excess used in JRC/SMH, so the candidate correctly forbids
counting that entire excess twice. A fixed age weight can be included
in the observer measure without changing the argument, since the
same physical receiving Y is used for every artificial output and
age. A changing global overlap normalization requires its own exact
derivative; SRJ36 makes no claim to have paid it.

Finally, the candidate correctly distinguishes variance of the
observer ratio from its magnitude. A large constant ratio has zero
Jensen gap. Thus neither the KL comparison nor its local score
interpretation alone gives an estimate of the complete adverse copy
clock. This is a substantive remaining obligation, not a consequence
of the audited identities.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
