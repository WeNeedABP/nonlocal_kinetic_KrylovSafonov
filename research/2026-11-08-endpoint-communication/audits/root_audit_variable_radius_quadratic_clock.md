# Root audit: one variable-radius protocol and its quadratic clock

Date: 2026-11-09 UTC. Reviewer: `/root`.

Reviewed the full MQC source, `notes/variable_radius_multiplicative_quadratic_clock.md`, frozen blob `021621f312450332d6b11667fe54fc8842ccb0a0`, and the stated MAS/GSB/AHB/LHP inputs. The root suggested examining a critical finite-square/infinite-linear protocol; the author supplied the terminal construction and exact identities. The audit is a reconstruction with that prior contribution disclosed.

## Checks

The source is selected along ONE fixed-L protocol, with predictable radius `R(L-s)` and deterministic count compensator. The directed derivative fixes L; a radius jump changes the future channel, not the existing population. This distinction removes selection faces only for this particular construction. Its phase source is the same weighted prior convolved with the actual additive source, and the complete row includes that source exactly once.

The stochastic exponential has exact second moment `exp(int f^2/kappa)`. Finite total quadratic clock gives a bounded L2 martingale and hence an L2 terminal limit. The martingale `int g(dN-kappa ds)` also converges; the sum of `log(1+g)-g` is absolutely convergent because its absolute value is bounded by a constant times the sum of g squared. Thus the terminal likelihood is strictly positive, not merely nonnegative, and its conditional mean remains one. No deterministic lower floor is asserted when the linear clock diverges. The second-moment difference gives the displayed terminal-tail bound.

The conditional tag identity proves the exact additive source sign `S=-f D_Gamma` for the immutable bit on the SAME weighted population. It does not apply to a live field without its actual POSTvalue terms. The finite-floor logarithmic identity retains this negative source as an additional nonnegative lower-pressure term. It makes no claim that the separate limiting positive and negative currents are absolutely integrable.

The complete-row addition is at most `g_0 lambda_*/2` times the stable measure. Its even drift perturbation costs at most `g_0 lambda_*/4` times full absolute curvature, leaving the native TSC margin. The range and field budgets are rebuilt on each such complete diagonal law. The terminal change of measure is legitimate by the preceding L2 construction; it does not replace the original law/profile pair silently.

For `R(r)^sigma=r` and `f=epsilon chi/[r log(e/r)]`, the linear clock diverges while `int f^2/kappa <= epsilon^2/c_*`. The likelihood tail is bounded by a constant divided by `log(e/r)`. The source row perturbation tends to zero although its total extra event count is infinite. At coarse copy one, f has been zero throughout the entire previous diagonal history, so the coarse population is exactly ordinary. Positive-copy endpoints and all four spatial faces are retained. Fixed-physical-time convergence follows by a finite earlier-history interval plus the uniform L2 terminal tail; it is not inferred from a nonexistent finite count at zero.

## Verdict and limit

**NO GAP FOUND in MQC's stated auxiliary claims.** It removes selection jumps for one specific radius protocol and gives a favorable source sign even with an infinite linear clock. It does not give a uniform positive floor, a finite absolute phase-current integral, or the missing upper bound on the original copied covariance current. The matched-scale birth estimate still behaves like `1/tau`; finite quadratic likelihood cost alone does not integrate that estimate.

