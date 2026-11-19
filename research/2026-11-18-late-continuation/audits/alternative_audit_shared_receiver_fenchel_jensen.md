# Independent audit of the shared-receiver Jensen decomposition

Date: 2026-11-18 UTC. Reviewer: `/root/alternative`.
Candidate: JFR31 v1, `../notes/root_shared_receiver_fenchel_jensen_decomposition.md`,
Git blob **`d5296d9044b43a88d21bf6321aec3f7378963195`**.

**Verdict: NO_GAP_FOUND in the exact algebra and its stated NEX31
application.** The candidate was read completely. NEX31 v2 was previously
independently reconstructed at blob
`e8a992132cb017d23a6b8964dc206e2e3069eff5`; that audit is
`alternative_audit_truncated_exponential_full_mark_v2.md`, blob
`a70bc0385d1a1b4d87f81e4d290ecd9f6ec606d7`.
The optional NWB31 input is used only through the abstract bounded
population-derivative/observation interface stated here; this note is
not a separate complete audit of NWB31.

## Algebra and one receiver

Direct expansion gives

\[
\int F\,da
 =B\psi(Y')-A\psi(Y)-A\psi_Y(Y)(Y'-Y)
   -(\psi(Y)+b)C+b(B-A).
\]

Subtracting `A F(B/A;Y,Y')` leaves exactly
`(psi(Y)+b)[A log(B/A)-C]`. Jensen supplies the nonnegative sign.
The receiving value is genuinely one common value in every term.
All legitimate endpoint subgradients preserve this algebra and the
underlying NEX nonnegativity.

For the pure exponential the rewritten remainder is
`h phi(log R-k Delta Y)`. The common receiver can make its aggregated
first term zero by `k Delta Y=log(B/A)`, while the Jensen term remains.
Thus the displayed infimum and its interpretation are exact.

## Native backprojection and mark limits

At fixed physical source and color, the population derivative depends
on the actual populations, output and horizon, and does not depend on
the latent source variable subsequently integrated. Replacing the source
by `z+(0,w)` in the observation kernel therefore gives exactly
`B_i=H_i(t,z+(0,w))`, with the same multiplier and the same time interval.
No post-mark population is substituted and no original law is changed.

On a positive age floor the bounded population derivative makes both
`A` and `B` finite. The pure fast kernels have a global uniform
logarithmic shift bound at each fixed mark; it also controls the
weighted logarithmic integral `C`. The source-field and observation
derivatives are bounded at the fixed classical stage. The finite
observation restrictions and finite mark annuli used in the source are
therefore legitimate. Nonnegative full-mark remainders pass by
Tonelli/Fatou. These statements preserve the separate classical-limit
and true-exit obligations of NEX31.

## Small-mark covariance and accounting

The physical mark changes the chart by `D_r w`, so the linear
logarithmic shift is `-D_r^T grad log G dot w`, with the stated sign.
In `log E_pi exp(log R)-E_pi log R`, the mean quadratic Taylor term
cancels; the remaining second-order term is one half the covariance of
that linear score. This proves JFR10 under the stated fixed-stage
integrable derivative bounds. Conditional covariance over horizons gives
JFR11 without any independence premise.

Finally, aggregating the logarithmic term and additive truncated-loss
defect cancels exactly the corresponding part of the Jensen reserve.
The resulting expression is JFR12. The two proposed accounting choices
are legitimate separately, and charging the same Jensen gain in both
would be invalid. The source explicitly avoids that duplication.

The remaining shape-dilation expression is JFR13. None of the checked
identities gives it a favorable sign, differentiates the backprojected
multiplier for free, or proves the signed native gate. The candidate's
scope restrictions are essential and are retained by this audit.
