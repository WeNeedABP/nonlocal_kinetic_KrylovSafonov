# Independent audit of the predictable-bracket product extension

Date: 2026-10-26. Reviewer: `/root/alternative_analysis/flatness_independent`.
Verdict: **NO_GAP_FOUND in the bounded-martingale extension**.

Frozen source: `bounded_martingale_bracket_moment_audit_20261026b.md`
(BM), author/reconstructor `/root/alternative_analysis`, Git blob
`34036d30da9e10def37b29c86fc9cbd1bc49844f`.
The entire file was read. PEM itself was independently audited in
`posterior_energy_moments_control_independent_audit_20261026b.md` at
its frozen source `5e494cdde8a2e303602f995abfa8845ec2e9e9de`.
The reviewer received the proposed product route before the BM file
was written and independently checked its jump terms and localization;
this is a proof audit, not independent discovery of the route.

Let A=<F>, V=F(1-F), and g be an increasing smooth function. The full
jump product rule gives

    d(g(A)V)=V_- dg(A)
       +g(A_t)(1-2F_-)dF-g(A_t)d[F].

The right-endpoint value g(A_t), rather than g(A_(t-)), is essential:
it absorbs the jump cross term. It IS a predictable integrand because
A is predictable, even when A has predictable jumps. Thus the
compensator identity legitimately replaces d[F] by dA after expectation.
Dropping the nonnegative terminal product and using V_-<=1/4 gives
the displayed factorial recursion for g(A)=A^(n-1).

For an increasing cadlag A, each jump obeys

    A_t^n-A_(t-)^n<=n A_t^(n-1)Delta A_t,

so right-endpoint Stieltjes integration has the claimed direction
integral A_t^(n-1)dA_t>=A_T^n/n. Continuous increments give equality.
The base moment EA_T<=EV_0 follows directly from bounded martingale
variance. These yield E A_T^n<=n!4^(1-n)EV_0.

Localization is also valid. The jumps of a predictable increasing
cadlag process can be exhausted at predictable stopping times. At
such a time, bounded-martingale optional sampling gives conditional
mean F_-, and

    Delta A=E[(Delta F)^2|F_-]=Var(F|F_-)<=1/4.

Stopping at the first bracket level m therefore bounds the stopped
bracket by m+1/4. Its product integrands are bounded, and their
stochastic integrals have zero expectation. Apply the finite recursion
to the stopped martingale and then use monotone convergence (or Fatou
at an intermediate step) to remove the stop.

For g(A)=exp(theta A), the jump inequality

    exp(theta A_t)Delta A_t
       >=[exp(theta A_t)-exp(theta A_(t-))]/theta

is equivalent to theta a>=1-exp(-theta a), a>=0. Combining it with
the product identity yields exactly

    E[exp(theta A_T)-1]
                    <=theta EV_0/(1-theta/4),  theta<4.

The same localization proves the exponential estimate without assuming
it in advance. The tail and real-moment consequences follow directly.
The stated linear deficit factor cannot generally become its p-th
power: Brownian motion stopped on leaving [0,1], started at epsilon,
has probability 2epsilon of first reaching 1/2 and then a fixed
positive chance of acquiring a fixed additional amount of bracket.

For PFG, interior squared jumps are a nonnegative submeasure of the
full quadratic variation. Their predictable compensator is the time-
integrated interior Gamma by the audited actual-jump representative.
Compensating the remaining nonnegative variation proves pathwise
predictable domination A_int<=A. Therefore all BM moments apply to
that original energy. No equality with the bracket under a changed
likelihood law is inferred.

BM's likelihood constants and growing-rate expansion agree with the
separately checked PEM calculation. The extension genuinely includes
predictable bracket jumps, while PEM's original A_int was continuous.
It remains an energy/control-transfer result and provides no spatial
overlap or target Holder theorem. No correction was required.
