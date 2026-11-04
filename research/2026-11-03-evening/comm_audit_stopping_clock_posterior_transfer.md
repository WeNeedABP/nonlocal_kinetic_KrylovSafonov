# Independent audit of weighted stopping-clock posterior transfer

Date: 2026-11-04. Auditor: `/root/communication2`.

Audited WPT: `root_stopping_clock_posterior_transfer.md`, exact Git
blob **`b6f067e40b3dd2e81150c0072da9d5a4898917eb`**, 6757 bytes.
The complete WPT and its complete HOC input were read. HOC is frozen
at **`f48f8b8558ed459614e476a29af5af268e0f3ce5`** and already has the
independent receipt recorded in WPT.

Verdict: **NO_GAP_FOUND within the explicit sufficient-clock scope.**

## Conditional law and weights

At each original stopping birth rho_j, both actual future observed
densities are compared by HOC9 to the same polynomial kernel centered
at X_(rho_j)+(tau-rho_j)V_(rho_j). The fixed terminal tau, the strip
length and the common upper characteristic bound make the comparison
constant uniform over j, retained histories and replacement futures.
The existence of each replacement continuation is explicitly assumed;
the argument does not manufacture one from a formal multiplier.

Because W_j and I are measurable at that birth, multiplying the
conditional comparison by W_j 1_(I=i) and integrating the nonnegative
posterior loss is legitimate. For the [0,1]-valued posterior b and a
binary tag, averaging the independent observation is exactly

\[
 \int |b(y)-I|p_{\beta,\ell}(y-x)dy
                   = |(p_{\beta,\ell}*b)(x)-I|.
\]

The symmetry of the observation kernel gives the displayed convolution.
The old side is an expectation on the entire original future. The
observation used there is independent of the original probability space
and is absent from every birth filtration, as required in WPT1. Thus
the j-th old quantity really is E[W_j L], with the same terminal loss
L for every j. Tonelli and truncation give WPT2 with A=sum_j W_j. No
independence among the stopping times or weights is used.

## Integrability payment

The common old loss satisfies 0 <= L <= 1 and E L=2r. For
1<p<infinity, Holder and L^(p/(p-1)) <= L yield

\[
 E[AL]\le\|A\|_p(2r)^{1-1/p}.
\]

For bounded A the same calculation gives 2r times its supremum norm.
The elementary split at A=M gives 2Mr+E[A 1_(A>M)]. These are exactly
WPT3--WPT4. The stated distinction between a uniformly integrable
family and a mere uniform first-moment bound is necessary. The example
in WPT is a correct illustration of this distinction and is not used
as a kinetic counterexample. Dividing by the old birth mass is the
correct additional cost for normalization.

## Optional maximum and entropy

For one fixed deterministic additive reference, the backward function
of the common smooth terminal test produces a bounded cadlag adapted
wrong-label process. Its expectation at every original stopping time
is at most eta=min(1,Cr) by HOC. Stopping at the first excursion above
a threshold a gives probability at most min(1,eta/a). Integrating this
tail over a in (0,1) proves

\[
 E\sup_{\tau-h_0\le t\le\tau}|u^a(t,Z_t)-I|
          \le\eta+\eta\log(1/\eta).
\]

There is no supremum over different reference rows in this argument.
For eta=0 the conclusion follows by the same tail bound. This is the
SCT stopping argument with HOC's improved error, as WPT says.

The convex entropy chord bounds phi_i^delta(z) by delta plus the
wrong-label error times log((1+delta)/delta). Multiplication by each
nonnegative prefix weight and use of WPT3 gives WPT7. The constant
term is delta E A because the original stopped-prefix weight law is
retained by every continuation. No positive heat is discarded and no
random-bound Dynkin integral is replaced by an unstopped density.

## Scope

WPT supplies a sufficient condition for one fixed deterministic terminal
posterior under changed short futures. It does not prove a representation
of a singular clock by these stopping births, a clock moment bound,
positive incoming overlap, or a trace at an unobserved random terminal
time. Its last section states these remaining obligations explicitly.
