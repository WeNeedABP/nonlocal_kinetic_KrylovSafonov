# Root audit of the quadratic focus boundary and time sign

Date: 19 November 2026 UTC. Auditor: `/root`.

Complete candidates read and checked:

- QFA32, `../notes/receiving_quadratic_focus_age_penalty.md`, blob **`36606a2ef259af3169a07daa49c81c1df52f164a`**.
- QAF32, `../notes/alternative_quadratic_focus_penalty_boundary_term.md`, blob **`dd612080a9f6c85355ad096caeb410f610eb2e4b`**.
- ITS32, `../notes/alternative_interior_sharp_pair_time_sign.md`, blob **`7267e72b1ebdb36101e4bb68ffa85173ea8f2297`**.

**Verdict: NO GAP FOUND** in these geometric and sign statements. They audit and correct root's proposed zero-age repairs; none supplies a general sharp-family normalization.

For the quadratic age factor, substitute X=x^2 in the original monotonicity calculation. The exponents become beta/2 and alpha/(2k), preserving their strict order. This proves the selected normalized-age upper bound. The logarithmic radial derivative stays positive because alpha-sigma beta>0. At a strictly positive fixed focus the free-transport derivative changes only the remaining-age factor and is nonpositive. Its potentially large magnitude is favorable in an upper source inequality; a two-sided structural bound is neither needed nor proved. The full velocity action has its stated uniform scope when A^k epsilon<=1 and after fixed inner flattening.

At a general unit zero-age pair, differentiating the sheared distance gives `(A^N/k)|xi|^(N/k-2)(xi.zeta)`. The new quadratic age penalty contributes no linear term, but this distance derivative survives. Substitution of `q=A|xi|^(1/k)` gives exactly `(A^k/k)q^(N-k)|zeta| cos(angle)`. A denominator minimum over nonnegative ages imposes the nonnegative sign at zero, not a vanishing derivative. The existing small-q certificate leaves a positive power of A in this product. Thus it cannot be discarded after division by a receiving mass proportional to the working time.

For xi=0 the first spatial contribution is of order h^(N/k), with N/k>2; the age contribution is quadratic. Both divided by h vanish at fixed parameters. Orthogonality also removes the linear term, with its actual second-order coefficient retained. Stationarity of a genuinely interior positive-age minimizer can pass to a vanishing limiting derivative under the stated fixed-parameter convergence. An arbitrary near-maximizing sequence does not have this stationarity.

I independently reconstructed the time-maximization sign in research time. The high anchor has only an upper bound on its original nonlocal action, while the low anchor has only a lower bound. The PDE identifies outgoing shear as minus their action difference. Consequently the result is a lower bound for shear, and gives no upper bound for the nonnegative zero-age debit. An original-time extension cannot turn these one-sided action bounds into two-sided ones. Large original curvature might still enter a different joint estimate, but it is not paid by the proposed scalar argument.

The positive-age source/receiving bridge is separately established by PAF32 and its independent audit. These three notes correctly isolate the remaining mixed zero-age case rather than claiming the quadratic penalty resolves it.

