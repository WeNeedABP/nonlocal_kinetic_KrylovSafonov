# Independent audit of the fixed-physical-time potential rectangle criterion

Date: 2026-11-09 UTC. Auditor: /root/native_regularization.
Source: ../notes/fixed_physical_time_potential_rectangle_closing_criterion.md
Exact source blob: 69127e75d8c458e52af236d9be511b51efe55ca8.
Result: **NO_GAP_FOUND in the written conditional criterion**.
This is not an audit of a coefficient potential, a native application,
or the target theorem.

## Reconstructed calculation

Write D=partial_tau-partial_t. The two hypotheses are

    D R <= J+h0 R+nu,
    J <= -partial_tau Q+h1 R+xi,

with Q>=0 and the second derivative taken at fixed physical t.
Adding gives partial_tau(R+Q)<=partial_t R+hR+nu+xi.
No partial_t Q has appeared, so no temporal regularity of Q or its
coefficient label is needed at this algebraic step.

For w(t)=exp(-ct), integration by parts in the ACTUAL physical
variable gives

    int_0^T w partial_t R
       =exp(-cT)R(T,tau)-R(0,tau)+c int_0^T w R.

The two physical faces and their signs match FPRC5. The Q contribution
has only its two copy-age faces. With Sbar=Rbar+Qbar, nonnegativity
gives Rbar<=Sbar, the initial physical face is favorable, and the
remaining terminal face is at most B exp(-cT). Hence

    dSbar <=(h+c)Sbar d tau+B exp(-cT)d tau+dm,

where the total positive variation of m is bounded by the assumed
weighted positive error. This uses the positive part of nu+xi,
as stated, and does not silently require an independent estimate for
each signed contribution.

Measure Gronwall on [delta,tau_*] gives

    Sbar(tau_*) <=exp(A_*)[
       Sbar(delta)+e_alpha(T)+B tau_* exp(-cT)].

Taking exactly the assumed fine-face trace sequence proves FPRC8.
The displayed source uses a liminf bound, which suffices: select the
sequence realizing that liminf before applying the same uniform
positive-age Gronwall estimate. All coarse-age evaluations require
the stated valid trace.

## Horizon and application scope

The fixed-horizon order of choices is correct only with a clock and
coarse lower floor independent of the subsequently selected T.
The source explicitly includes this premise and permits the vanishing
native-error constants to depend on that one fixed T. After choosing T
so that the residual terminal face is less than half the coarse floor,
the fixed-T native limit yields the contradiction.

The alternative varying horizon is explicitly conditional on the full
set of uniform trace/error/clock/floor estimates. AHB's favorable
algebra alone is not treated as supplying those estimates.

For an application, the same actual prior, observation and complete
signed current are required in both inequalities. The source does
not infer the current bound from a coefficient-posterior minimization
argument, does not omit a receiving refit, and does not assert that
the finite fine-face of Q vanishes merely because Q is bounded.

## Conclusion and remaining gate

FPRC supplies a valid sufficient criterion and a useful relaxation:
a fixed-physical-time copy derivative is enough after exponential
physical-time averaging. Its central analytic premise FPRC2 remains
unproved for the native current. This audit does not replace that
premise or supply a fine-face estimate for any proposed Q.

The reconstruction is independent of the author's proof wording and
uses no numerical evidence. It is ordinary mathematical review, not
formal verification.

