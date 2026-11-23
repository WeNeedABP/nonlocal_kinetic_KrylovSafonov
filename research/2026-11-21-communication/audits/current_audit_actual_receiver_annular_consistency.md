# Independent audit of ARC36

Date: 2026-11-21 UTC. Reviewer: `/root/contact_current`.
Verdict: **NO_GAP_FOUND** in the stated annular and finite-measure scope.

Frozen target: `notes/particle_actual_receiver_annular_height_consistency.md`,
Git blob `68bd1d02038f387a3ab02e8ad6e334d7c266a85e`.
The reviewer did not propose or write ARC36's annular estimate, its actual
receiver convergence, or its bounded-output consequence. The reviewer did
author the antecedent HCA36 square-root reserve calculation; that provenance
is recorded rather than described as independent antecedent research.

## 1. Mark scaling and the pointwise estimate

Set `ell=sqrt(g)` and, on the declared sending state, put
`E_r(xi)=E[(ell(Y)-ell(H))^2 | w=rho xi]`. The physical scaling is

    nu(d(rho xi))=rho^(-sigma)nu(dxi).

Consequently `int_A E_r k(rho xi)nu(dxi)<=rho^sigma a(z)`.
The algebraic identity

    g(Y)-g(H)=2sqrt(g(H))(ell(Y)-ell(H))+(ell(Y)-ell(H))^2

first bounds the absolute conditional mean by
`2sqrt(g(H) E_r)+E_r`. Cauchy--Schwarz on the finite annulus, whose
dimensionless row mass is at most `Lambda nu(A)`, proves A3 with exactly
the displayed powers of `rho` and `g(H)`. The argument never exchanges
the original receiving law for an optimizing receiver or assumes that
the measurable rows themselves converge.

For every finite H and positive eta, strict continuity and decrease of
`ell` give a positive gap away from `[H-eta,H+eta]` on the nonnegative
height axis. On the upper half-line the gap is bounded below by
`ell(H)-ell(H+eta)>0`; the lower branch, when nonempty, has the analogous
bound. This proves A4. No uniform gap in H, or selected-time trace, is
inferred.

## 2. Spacetime total variation

After multiplication of A3 by g, the right side is

    2sqrt(Lambda nu(A) rho^sigma g a)+rho^sigma a.

Cauchy--Schwarz in the same physical source-time measure proves A5 from
the stated finite quantities `M_g` and `A_*`. This is convergence of the
two declared positive source-time/mark measures in total variation. It
does not divide by a risk, normalize on a small posterior carrier, or
produce a uniform bound for `a/g`.

## 3. Bounded-output annular current

At a fixed output, the frozen factor beta is unchanged by the physical
source mark. On the declared compact normalized noise and mark sets,
strict positivity and continuity of the normalized observer give
`K_post<=C K_pre`. Thus the absolute replacement error is bounded by
`C K_pre beta E|g(Y)-g(H)|`, with the same sending-output restriction.
The physical annular measure contributes `rho^(-sigma)=h^(-1)`.
The preceding annular estimate followed by source/output Cauchy--Schwarz
therefore gives

    Error_R <= C [2h^(-1/2)sqrt(D_R A_R)+A_R].

This verifies A8 and the stated definitions of `D_R,A_R`. It is important
that this is a restriction of a fixed-output mark integral. It is not
the generator of a test whose source-dependent cutoff is differentiated
or evaluated anew at the receiver. ARC36 makes the former claim only.
The assumed bounded normalized phase translation includes the exact
kinetic forecast shift if the chosen observer uses that convention.

A9 follows directly when `a/g<=M` on the retained source set. Young's
inequality gives A11, with constants allowed to depend on the compact
output/mark region and on eta. Compensators, the other mark annuli,
the physical height tangent, and the unbounded output region are not
included in this finite-annulus estimate.

## 4. Scope of the missing normalization

The bad-carrier bound A10 is ordinary Markov inequality in the positive
measure `g dmu`. It contains no lower bound on an h-dependent posterior
risk. The note correctly leaves `A_R/D_R` uncontrolled and does not
spend the same actual height debit twice. Its final alternatives are
research obligations, not consequences of A3--A11.

For HSP applications, finiteness of the ordinary physical square-root
activity remains the separately established reserve premise. Singular
vertical activity need not have a physical mark representation and is
not inserted into `J_z`. None of this audit upgrades an ordinary
source-time statement to a trace at an exceptional stopping time, or
supplies compatibility of a native diagonal with the full physical
current construction.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
