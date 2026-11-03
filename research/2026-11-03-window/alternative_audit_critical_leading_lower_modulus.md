# Independent audit of the critical-leading lower envelope

Date: 3 November 2026. Auditor: `/root/alternative_mechanism`.

**Verdict: NO_GAP_FOUND.** The complete frozen target is
`communication_critical_leading_kato_lower_modulus.md`,
`f396e154f9bfa550a06532c3067e3e5df8b1e95c` (CKL).
Its KRL base construction was independently reconstructed in
`alternative_audit_kinetic_radius_sharp_lower.md`,
`f1e8bda3a13af120e98fe32de01c83e8b5830286`.

Set `ell=|log a|` and `u=log L`. The logarithm of the new
envelope is `u^2/(2ell)-beta u log u`. Direct differentiation
gives the stated eventually positive logarithmic derivative
`[u/ell-beta(log u+1)]/L`; its second derivative ratio is
`O(u^2/L^2)`. Thus the envelope is eventually increasing, its
relative derivative tends to zero, and the fixed small core
can enforce the same amplitude monotonicity and derivative
bounds as KRL. The finite extension below that range adds
only fixed constants to the signed-primitive estimate.

For `L'=aL+1-a`, one has
`log L'=u-ell+O(1/L)`. The exact difference calculation uses

    u log u-(u-ell)log(u-ell)
           =ell log u+ell+O(1/u).

It follows that

    log[A(L)/A(L')]=u-beta ell log u+O(1).

The additive `1-a` shift contributes `O(u/L)`, which tends
to zero and does not alter either term. Hence the two-sided
ratio `A(L)/A(L')` is indeed comparable to
`L(log L)^(-beta ell)`.

On the final logarithmic interval of length comparable to
`L/log L`, the envelope changes by only a fixed factor; its
logarithmic derivative there is `O(log L/L)`. The absolute-sine
response consequently retains KRL's lower bound
`c [L/log L] A(L')`. The complete finite-radius, translation,
position and departure errors are still exponentially small
in `L` relative to their `A(L)` factor, and remain negligible
against this response. The actual residual/response ratio is
at most `C(log L)^(1-beta ell)`, tending to zero precisely
under the stated strict condition `beta ell>1`.

Thus one fixed core enforces the original strict contrast.
The FULL original-profile response, including the spatial
bump and nonzero departure, still makes the PDE correction
exact. The classical profile, global exterior bounds and
uniformly bounded true forcing remain in KRL's checked scope.
The action majorant `C rho_0^(-a sigma)` and the joint kinetic
density calculation are independent of the old envelope's
strict leading-coefficient inequality, so the same reference
Kato power holds in every dimension.

At the two kinetic bump points, the fixed bump amplitude
still dominates the background difference. For physical
distance `delta_r=r^(1+sigma)`,

    log L_r=T_r-log(1+sigma)+o(1),
    T_r=log log(e^e/delta_r).

Substitution gives
`log A(L_r)=c_theta T_r^2-beta T_r log T_r+O(T_r)`.
The retained `-C_beta T_r` in the lower bound is therefore
necessary and correctly present. Fixed data normalization
and kinetic dilation do not alter either the leading square
or the `T log T` coefficient.

For any proposed subtraction coefficient `beta'>1/ell`,
choosing the construction's `beta` strictly between `1/ell`
and `beta'` makes the ratio to that proposed modulus grow
like at least `exp[(beta'-beta)T log T-C_beta T]`, hence
diverge. No conclusion is claimed at `beta=1/ell`, where
the residual/response upper bound no longer tends to zero.

The result is a lower envelope at the exact leading coefficient
for the normalized extra power-Kato class. It is not an optimal
second-order modulus, and it remains compatible with every
strict positive subendpoint and the unresolved unrestricted
authoritative target.
