# Independent audit of stopping births and changed actual futures

Date: 2026-11-04. Auditor: `/root/defect`.
Source: `comm_stopping_birth_continuation_trace.md` (SCT), Git blob
`80c4f946edcb5c09caf5edc2f5f36aec0225bea2`.
Verdict: **NO_GAP_FOUND at the stated auxiliary scope.**

The whole source was read. Its actual stopping-birth comparison,
defective tagged-density domination, maximal consequence, stopped
entropy identity, and prefix-reweighting charge were independently
reconstructed. The Gaussian terminal test and the incoming population
are retained exactly as specified; no rough-field budget is transferred.

## 1. Conditional tails at an actual stopping birth

For `rho in [tau-h_0,tau]`, write
`Y=X_rho+(tau-rho)V_rho`. Kinetic integration gives

\[
 |X_\tau-Y|\le h_0\sup_{\rho\le t\le\tau}|V_t-V_\rho|.
\]

The post-rho large-jump compensator above radius
`a=K h_0^(1/sigma)` is bounded conditionally by
`C Lambda h_0 a^(-sigma)`. The small compensated velocity martingale
has conditional quadratic variation at most
`C Lambda h_0 a^(2-sigma)`. Conditional Doob at threshold proportional
to a gives the same `C K^(-sigma)` bound. Every finite annular drift
cancels by evenness; the full stable tail need not have a first moment.
The martingale estimate is not conditioned on the absence of future
large jumps. This proves SCT6 and, separately on its own actual law,
SCT7 for the honestly constructed new continuation.

Only the stopped prefix distribution is shared. No common feedback,
common future noise, Markov property, or initial density is used.
The new law's existence, upper bound, transport identity, and drift
convention remain explicit hypotheses.

## 2. The Gaussian factors and tagged domination

The exact lower translation inequality at width `2ell` is

\[
 g_{2\ell}(z-B)\ge
       2^{-d/2}\exp(-|B|^2/(4\ell^2))g_{\sqrt2\ell}(z).
\]

It follows by completing the square. Averaging it on the original
conditional event of probability at least one half gives SCT8 with
its stated `c_*`. The event is then gone; it is not a new prefix law.

For the new displacement, the upper translation identity gives

\[
 g_\ell(z-B)\le
       2^{d/2}\exp(|B|^2/(2\ell^2))g_{\sqrt2\ell}(z).
\]

On `|B|<=K ell` this yields SCT10. After integrating over the new
good event and dropping that event on the nonnegative upper side,
the unchanged prefix law and SCT8 give
`q_i^good<=c_*^(-1)2^(d/2)exp(K^2/2)p_i`, separately for both tags.
The actual new bad mass is at most `C K^(-sigma)`. This proves SCT9--12
without reusing an original occupation bound under a changed law.

For the deterministic old Gaussian posterior b, its old absolute
binary loss is `2r`. Since `I` is binary and `0<=b<=1`, integrating
the observation before or after taking `|b-I|` gives the same result.
Thus the new terminal test's loss is at most
`C exp(K^2/2)r+C K^(-sigma)`. With `K^2=log(1/r)` this gives the
stated logarithmic modulus; with r=0, send K to infinity. The original
posterior is used as a competitor when bounding the new observation's
own Bayes risk, and the two posterior functions are not identified.

## 3. Optional purity and the maximal estimate

Attach one fixed deterministic additive reference after each original
stopping rho. Its conditional terminal mean is exactly
`u^a(rho,X_rho,V_rho)`. Conditional binary linearity therefore proves
SCT15 uniformly over stopping births. The reference may be selected
after the deterministic original posterior is known, but it remains
one fixed deterministic reference in the following maximal argument.

For this reference, the smooth spatial terminal test and the bounded
additive characteristics make `u^a(t,X_t,V_t)` cadlag. Stop at its
first wrong-label excursion above epsilon, capped at tau. On the
event that the time supremum exceeds epsilon, its value at the
first-entrance stopping time is at least epsilon; equality at an
entrance boundary suffices. Applying SCT15 at this stopping time gives

\[
 P\left(\sup_{\tau-h_0\le t\le\tau}|u^a(t,Z_t)-I|>\varepsilon\right)
                          \le\min(1,\eta(r)/\varepsilon).
\]

Layer integration on `[0,1]` then gives exactly
`eta(r)[1+log(1/eta(r))]`, with the limiting conventions in the source.
No random choice from a family of references is made, and the argument
does not turn a supremum of expectations into an expectation of a
supremum without this stopping step.

## 4. The random entropy strip has its actual indicators

For fixed delta>0, the terminal test's smooth bounds give full
small-mark quadratic and large-mark bounded integrability. Applying
stopped Ito to `phi_I^delta(u^a(t,Z_t))` is therefore legitimate. Its
drift is

\[
 \phi_I'(u^a)(L_k-L_a)u^a+
 \int[\phi_I(u_w^a)-\phi_I(u^a)-\phi_I'(u^a)(u_w^a-u^a)]k\nu.
\]

The pre-jump tag remains immutable. This verifies both the sign and
the full nonnegative heat in SCT17. Actual indicators of the interval
`[rho_0,rho_1]` remain inside the expected path integral; it is not an
integral of an already averaged deterministic-time expression with
random endpoints.

Each endpoint entropy expectation is between zero and
`delta+eta(r)log((1+delta)/delta)`. Their difference is bounded by this
same interval length. The assertion concerns the expectation of the
signed stopped expression, not its total variation or its positive
heat separately.

## 5. Prefix weighting, time scale, and the stronger companion

If the new prefix has density H with `0<=H<=L` and `E H=1`, multiply
the conditional old comparison by the birth-measurable H. Its weighted
old tagged terminal density is at most L times the unweighted one.
The new conditional tail remains bounded by `C K^(-sigma)` after
averaging this probability prefix. Thus the stated factor L is exactly
the additional charge; a rare-event normalized prefix is not free.

The chosen terminal test and time are fixed before any replacement.
The limit order remains h_0, then alpha sufficiently small in the
admitted logarithmic range. A fixed h_0 supplies a fixed terminal risk,
not a vanishing error as alpha alone tends to zero.

The separately audited HOC note
`root_heavy_tail_conditional_density_comparison.md`, blob
`f48f8b8558ed459614e476a29af5af268e0f3ce5`, obtains linear loss transfer
for a different, heavy-tail terminal observation. SCT's stopping,
maximal, and stopped-entropy arguments apply verbatim to that test with
`eta=Cr` (capped at one). This is a consequence of its already proved
stopping-birth estimate, not a change to the Gaussian SCT statement.

Neither version creates incoming cross-color overlap or pays the
earlier positive buffered signed entropy excess. Those obligations
remain outside this audit's conclusions.
