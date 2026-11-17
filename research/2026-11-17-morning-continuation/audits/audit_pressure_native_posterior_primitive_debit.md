# Independent audit of the native posterior time score and primitive payment

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.
Verdict: **NO_GAP_FOUND**, scoped to NPD27 version 1.

Reviewed source:
`notes/joint_current_native_posterior_time_score_and_primitive_debit.md`,
Git blob **bc0f8c53b73aa4bf24ce5bed02b9bdc8ee67abbe**.

## Exact quotient derivatives

The ordinary cohort has no immigration on the declared interval. Since
velocity jumps leave X fixed, the two copied spatial densities obey
rho_t=-j_y and m_t=-n_y for the ACTUAL ordinary currents. Differentiating
r=m/rho gives the negative conditional time-score covariance in NPD5.
The spatial quotient derivative has the stated positive sign. No
coefficient derivative or receiving-prior substitution is involved.

With p=P(I=1|Y), the absolute sign residual has contributions
2p(1-p) from each original color. Their first-moment bounds therefore
give M_(1,epsilon) times 4p(1-p)=1-r^2 exactly. BAM's bound is used
separately inside the two declared original colors, with the same
original birth mixture and without revealing its anchor. The strict
moment margin beta+p_*<D+2sigma is explicitly retained.

Positive Student density and finite actual first moment justify the
fixed-width copied equations. BAM bounds the resulting quotient
derivatives uniformly in the output. This also justifies differentiating
the outer BFM convolution; no zero-width derivative passage is required.

## Same-position ambiguity and translation

For either fixed s in {-1,1},
1-r^2=(1-sr)(1+sr)<=2(1-sr). The outer convolution is positive, so
the temporal bound in NPD9 is paid by the SAME raw-position deficit
1-sH. The spatial bound can be checked independently by differentiating
the outer kernel after subtracting the constant s. Its relative
derivative is bounded by C/epsilon. The two estimates hold pointwise
for each sign, and hence at the actual immutable original sign.

The Student translation estimate follows from

    epsilon^2+(z+u)^2
       <=C[1+(|u|/epsilon)^2](epsilon^2+z^2),

and the analogous reversed inequality. Applying the appropriate ratio
to the NONNEGATIVE integrand 1-sr yields NPD12. No cancellation was
used to improve this factor.

## Whole primitive kernel

For the real even smooth Fourier cutoff, its inverse transform p is
Schwartz with integral one. The primitive K0 has derivative delta_0-p,
a jump of size one at zero, and rapidly decaying tails because p is
even and its half-line integral is 1/2. Thus K0 and all its fixed
polynomially weighted absolute values are integrable. Scaling gives

    ||K0(N.)||_1=C/N,
    integral |K0(Nu)|(1+|u|/epsilon)^beta du
       <=C N^(-1)[1+(N epsilon)^(-beta)].

The derivative of K0(N.) is delta_0-Np(N.), so the full low-pass face
in NPD13 has the correct normalization. A spatially constant c(t)
commutes with the convolution. Combining the pointwise material
derivative payment with the translated deficit proves NPD14 exactly
at its stated scale cost. P_N may have a signed kernel; the source
does not falsely claim a positivity or contraction property for it.

## Physical identity and remaining face

The DPC test G f_c has transport

    (G_t+cG_x)f_c+G_x h_c-c'G partial_(r_v)f_c.

The collision is G L_q^g f_c because G depends only on time and actual
position. This reconstructs all signs in NPD15, including the c' term.
The full-row bounded-test estimate and the actual positive-age spread
are the PFM inputs, not conditional spread at raw position.

Replacing s_I H by 1-(1-s_I H), using 0<=h_c<=1, then bounding the
primitive terms gives NPD16. The complete signed low-frequency term
E[s_I(P_N H)h_c] remains on the left. Substituting BAM and d_H=4B
gives the powers in NPD17. No Fourier mode count or coefficient l1 norm
is inserted, but neither this low face nor the polynomially weighted
Brier integral is shown small by the unweighted PFF budget.

Finally, expanding rho_t and m_t gives
r_t+u r_y=-rho^(-1)(rho c_col)_y. One integration in y gives NPD19
with signs +r u_y and -c_col(log rho)_y. The ordinary parent j,n
determine this derivative. The literal receiver's different instantaneous
velocity means cannot replace them while retaining the same H.

## Scope

The note gives a genuine priced bound for the native posterior's
material primitive, stronger than leaving that term unspecified. It
does not establish a scale-uniform bound, a small low-frequency face,
or time-space communication for an arbitrary Borel limiting decoder.
The source's stated non-closure conclusion follows from its ledger.

Inputs checked at their exact versions: BAM27 v1
411ff2a60d1f636cd59959d7b51bb281222bd43a; BFM27 v1
39a1ff4cade45301f1fdc73e7da96d0ac794f923; DPC27 v1
af378f9bd27c6896fff430b0b6e63b94767a63d9; PFM27 v1
9fcdd85a97f805e670c945fbc02c61395c7ac308. Their full original-law,
moment, and fixed-positive-age hypotheses are retained here.
