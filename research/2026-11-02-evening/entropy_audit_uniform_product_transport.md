# Audit of the source-paid product-observer transport estimate

Date: 2026-11-03. Auditor: `/root/entropy_gate`.
Reviewed source: `copy_uniform_product_transport_from_original_receiver.md`,
Git blob `506c15098ecd078ec38fd0e51fb6dfb0b48e4519`.
Result: **NO_GAP_FOUND** in UPT1--4, with the scope stated there.

## Reconstruction

The fixed removed-channel law and the original receiver estimate are FCT's,
not a new martingale assertion about the receiver. I checked FCT1--6 and the
NBM2--4 classifier and logarithmic-block calculation against their saved
proofs. Restricting their nonnegative receiver deficit to a genuinely alive
population only decreases its time integral. The deficit can be integrated
in time before applying Markov's inequality; no uniform-in-time estimate is
needed.

At a fixed physical time, the joint prior of `(X,V,Z,J)` is held fixed.
The independent spatial noise is then the only varying observation channel.
In particular, conditioning on the retained `Z` does not alter the stable
noise semigroup or the nonnegativity of its band debit. The sharp spatial
modulus, evaluated at that same observed `Z`, supplies the classifier with
constants independent of `Z`. It gives the bounds `bar r(s)<=C/s` through
the sharp window and `bar r(s_alpha)<=C alpha`. The direct Holder estimator
gives the exponential continuation. Integrating the minimum of that
exponential and `C alpha` yields `O(log(e/alpha))` for its final risk tail.

For the half-noise decomposition, if `A` and `m` are the fine and coarse
conditional means of any bounded real mark `J`, conditional orthogonality
gives

    E(m-A)^2 = e,
    E(2J-m-A)^2 = 4r-3e.

Binary-valuedness is not used in these two identities. The bounded hidden
velocity produces a mean-zero score of size `C_R/h` on the second noise.
The fine perspective `2JA-A^2` is independent of that second noise, so its
subtraction is valid even though `J` need not be a live martingale. This
proves the absolute square-root transport response estimate. After time
Cauchy--Schwarz, each logarithmic block `[a,2a]` costs `O(a^(-1/2))`; the
last tail costs `O(sqrt(alpha log(e/alpha)))`. These are genuine telescopes
for the one fixed conditional spatial channel.

Finally, under the full spatial-noise score,

    |2Ib-b^2-(2Jm-m^2)|
      <=2|I-J|+2|b-m|,
    E|b-m|<=E|I-J|.

Consequently the actual immutable-tag response differs from this passive
receiver response by at most `C_R alpha/h` after integration in time.
Its integral over `[alpha^p,exp(-S)]` is `O_{R,p}(alpha log(e/alpha))`.
All exponents and changes from `dh` to `ds= -dh/h` in UPT8--10 agree.

## Scope retained

The receiving mark is used only in a frozen passive response and in a
comparison estimator. No live equation for it is asserted. The conclusion
is uniform microscopic transport control on a polynomial prelimit window
with a fixed genuine velocity localization. It does not extend the
comparison down to zero horizon, remove velocity localization, change an
actual stopping face, or determine the sign or size of the remaining
macroscopic mixed information current. In particular ARE's complete
boundary cancellation is unchanged.
