# Independent audit of the Lagrangian free-phase Holder theorem

Date: 2026-10-28. Auditor: `/root/lph_audit`.
Source audited: `lagrangian_phase_kernel_exact_holder.md`, blob
`ad4d4fe21876c13a7cee6fb7d2435bcfb098491b`.
Verdict: **NO_GAP_FOUND**, relative to the explicitly cited, separately
audited original-classical sharp-failure and exact-label reduction.
This is a proper coefficient-class theorem, not a resolution of the
unrestricted authoritative target.

The auditor read the full authoritative target, LPH, FPH, SFH, LTF,
the complete NDF proof, the LTF independent audit, and the XIH
original-classical/marked-channel interface audit. The points below
independently reconstruct the new compactification and the interfaces
where extra hypotheses could otherwise enter.

## 1. Output normalization, invariance, and nondegenerate pencils

The left normalization by `(CC^T+DD^T)^(-1/2)` changes only the Borel
base argument of the coefficient. It does not transform physical
increments or alter the original ellipticity constants. The resulting
set `CC^T+DD^T=I`, `CD^T=DC^T` is genuinely compact and its limits
remain full row rank. No unbounded inverse of C or D individually is
used in this step.

Expanding the stated Galilean substitution gives a constant base
translation plus

    r^(1+sigma) C (x'-t'v') + r(D-t_* C)v'.

The cancellation of the two terms involving `r^sigma t'v_*` is exact.
The transformed isotropy identity is the old one multiplied by
`r^(2+sigma)`; the two `t_* CC^T` contributions cancel. Time/velocity
reflection and simultaneous physical orthogonal rotations preserve the
same identity. Thus the extra coefficient class survives the actual
failure construction, including rescaling around moving velocities.

For a compact limit, `(D-iC)(D^T+iC^T)=I` is a right-inverse identity
for a square complex matrix. Consequently `det(D-tC)` is a nonzero
polynomial, even when C or D is singular. This rules out precisely
the all-times-singular pencil that would obstruct the safe-interval
argument. Uniform convergence of C_n,D_n gives uniform invertibility
of their pencils on any closed interval avoiding the finitely many
limiting real roots.

## 2. The matrix order and pathwise straightening

Write `B0=D-t0 C` and `H=B0^(-1)C`. The identity
`B0 C^T=C B0^T`, premultiplied by `B0^(-1)` and postmultiplied by
`B0^(-T)`, gives `H=H^T`. This requires the inverse on the LEFT;
commutation of C,D is not being assumed.

Thus `A=B0^(-1)(D-tC)=I-(t-t0)H` is symmetric and commutes with H.
Starting at I, it cannot acquire a nonpositive eigenvalue on the
connected safe interval without becoming singular. Compact convergence
therefore gives uniform positive upper and lower eigenvalue bounds,
and bounded first derivatives of `M=A^(-2)`.

For the actual semimartingale paths `X'=V`, define

    W=AV+HX,        Y=A^(-1)X.

The product rule has no quadratic correction because the matrices are
deterministic C1 and X is continuous finite variation. It gives
`dW=A dV` and

    Y'=A^(-1)V+A^(-1)H A^(-1)X=A^(-2)W.

Also `CX+(D-tC)V=B0 W` exactly. These equalities hold at jumps and
between them. The transformed coefficient is independent of Y, and
the deterministic transport M satisfies all LTF assumptions.

An additional way to check the algebra is to diagonalize H by a
physical orthogonal matrix O. After the allowed left output change
`O^T B0^(-1)` and physical rotation `(X,V)=(O x,O v)`, the phase
components are

    h_j x_j + [1-(t-t0)h_j] v_j.

For `h_j=0` this is just `v_j`. For `h_j!=0`, another invertible
output-row scaling makes it `x_j+(t0+1/h_j-t)v_j`. Thus every fixed
Lagrangian pair is an orthogonally arranged mixture of scalar focal
coordinates and complementary velocity coordinates. The compact
normalized-pair argument pays the uniformity when these alternatives
degenerate or change along a sequence.

## 3. Kernel, truncation, and literal Markov family

The jump map is `z=A(t)w`, so the Jacobian is `|det A|^(-1)` and
there is NO time-change factor. The density in LPH5.3 follows directly.
The eigenvalue bounds give the same positive uniform stable constants
as SFH4.4. Evenness survives an invertible linear increment map.
The change between centered Euclidean and transformed truncations
has an integrable odd integrand on a bounded symmetric annular region,
so it introduces no drift. The finite-variation cancellation above
accounts for the entire remaining drift.

The formal generator alone would not justify a Markov assertion for
an arbitrary selected weak law. LPH correctly works before the limit:
the additive driver and finite proposal marks undergo deterministic
linear changes, and their acceptance depends only on `(t,W,z)`.
The same recursively defined time-inhomogeneous velocity family therefore
governs all starting states and tags. The ellipsoidal small-jump cutoff
does not affect the actual stable comparison used by NDF/LTF.

## 4. Classical interfaces and exact limiting tag

At every t, the map `[C,D-tC]` has rank d, since it is `[C,D]`
composed with an invertible phase shear. Repairs of the Borel
coefficient can therefore be made in its allowed `(t,phase,w)`
variables. Fubini in linear coordinates pays the representative issue.
Equation/source exceptional sets are instead paid by the finite-stage
phase absolute continuity, as in XIH; they are not repaired through
an extra position-dependent coefficient.

The small-increment replacement and the single fixed even finite
channel preserve the displayed phase class. The separately audited
marked no-count construction selects the SAME designated residual
law through both approximation limits. Thus the limiting binary
classifier belongs to the actual law approximated by the raw laws
used for LTF. No equality of arbitrary weak martingale solutions,
nor a Markov property of the limit, is used.

## 5. Fourier limit, support, and uniformity

Conditioning on the full state and initial tag at the deterministic
restart time leaves the common raw velocity family. LTF is uniform
in its starting velocity; arbitrary starting positions contribute only
unit Fourier phases. Therefore the tagged Fourier estimate is valid
for the entire restart mixture, without a bounded-velocity restriction
or conditioning on a future event.

Positions in the designated limit are continuous, and the deterministic
matrices converge uniformly. Tagged spatial laws consequently converge
at every deterministic time in the safe interval. Passing the common
integrable Fourier majorant gives smooth tagged densities there.
The exact-label segregation holds at almost every such time, while
the audited actual-tube support theorem gives full spatial support
under each positive initial tag. Continuous nonnegative densities of
positive mass and full support cannot be mutually singular, producing
the required contradiction.

The safe interval and Fourier constants may depend on the convergent
failure subsequence. This is sufficient: any purported failure of a
structural estimate supplies such a subsequence, and the contradiction
requires one interval of positive length, not prescribed quantitative
Fourier constants. The conclusion remains uniform over all original
unnormalized matrix pairs.

The assumptions `rank[C D]=d` and `CD^T=DC^T`, and the absence of a
separate current-velocity argument, must remain explicit. General
phase projections and general measurable `(t,x,v)` coefficients are
not covered by this audit.
