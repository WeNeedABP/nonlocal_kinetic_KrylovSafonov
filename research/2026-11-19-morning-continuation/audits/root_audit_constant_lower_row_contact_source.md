# Root audit of LRS32

Date: 19 November 2026 UTC. Reviewer: `/root`.

Reviewed the complete `notes/receiving_constant_lower_row_contact_source.md`,
Git blob `83d0d9c242c1f88cb2d42d2ff8632b2f689086c8`, against the actual
source and record identities in UGL32, SXF32, SER32 v1.1 and SMU32.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope.** This is written
mathematical review, not formal verification or a solution of the full target.

## Exact scalar reserve

For `a<=b`, `g=b-a>=0`, and `q0=lambda/2`, the identity

    q0*a-k*b=-(k-q0)*b-q0*g

gives

    q0*a-k*b <= Lambda*b_- -(lambda/2)(|b|+g)
              <= Lambda*b_- -(lambda/4)(|b|+|a|+g).

The last inequality uses `|a|<=|b|+g`; it retains all three costs at
once. The generator's paired factor is one half, so the final reserve
is `lambda/8` for each of the three full integrals. At a true contact,
comparison with the two fixed-center contact-velocity perturbations
gives `b>=-2 A_Q |w|^2`, including the cancellation of the linear
penalty terms. Nonnegative ORIGINAL receivers give `b>=-2 h_contact`.
Thus `b_-<=2 min(A_Q |w|^2,U)` globally in the mark, with no unpriced
outer tail. Splitting the radial integral at `sqrt(U/A_Q)` gives exactly
the stated constants `1/(2-sigma)+1/sigma` and exponent `1-sigma/2`.

## Law, ties, and exits

At a fixed classical stage the included-annulus calculation needs only
the original field's Hessian to omit its inner integral. It never bounds
the envelope's negative singular curvature by a classical Hessian.
The active-branch free-flight identity applies almost everywhere along
each absolutely continuous flight. Taking the minimum of the COMPLETE
nonnegative original-contact cost, before passing the annuli to zero,
is legitimate: compactness of the contact set and continuity at each
fixed radius prove the claimed interchange of monotone limit and minimum.

The slowed generator has a continuous full constant-row limit on smooth
tests. The spare subcritical receiving moment supplies the endpoint
uniform integrability needed for literal jump overshoots. The source
supermartingale is constructed and made class D before honest stopping.
Consequently no discontinuous exit-time functional is passed through a
weak limit. Before the exit the law is the actual additive stable law,
and the same additive law can be continued afterward for coupling.

The predictable minimizing contact can be used in positive compensation.
Since `int g=2 int G` and `q0=lambda/2`, half of the expected complete
realized gap sum is paid by the retained `lambda/8 int g` reserve.
The first record's actual shifted old-contact height is therefore paid;
substituting only the new minimizing receiver is unnecessary.

## Short-time budget and synchronous records

The stopped live height moment is bounded by the nonnegative stopped
endpoint moment, hence by the complete height-plus-residue quantity S.
Concavity gives `S(t)<=b+A*t+K*int_0^t S(s)^theta ds`. Its supremum obeys
`M<=b+A*t+K*t*M^theta`, which proves the displayed bound

    M(t)<=2(b+A*t)+(2*K*t)^(2/sigma).

The extra zero-birth term is `C A_Q t^(2/sigma)=o(t)` for every fixed
`sigma<2` and fixed metric. Normalizing a mass-m packet first gives the
factor m in front of its own nonlinear time debit; no hidden inverse
record mass is lost.

The SER record labels have the same actual receipt time t and the same
free endpoint y at the actual final time h. Under one fresh stable path
L, both final positions are literally `y+int_0^(h-t)L_s ds`. Their final
velocity difference is their received velocity difference. The two
marginals carry exactly the LRS source law. Removing source exits and
terminal heights above H costs at most the sum of the two marginal
failure masses; no density, overlap modulus, or independent-path
approximation enters this equality.

## Native parameter order and limitation

For identical initial positions, genuine pre-record mass is proportional
to `eta*h`, and the zero-birth pre-record source has the same factor.
Choose the structural height H first, then L, eta, b and delta to make
the final ORIGINAL contacts closer than `exp(-L)`. Only then choose h
to pay the fixed-metric constant-law debit and the prequiet estimate.
The classical index tends to infinity at these fixed parameters before
the native exponent tends to zero. This validates the contradiction
`1<=exp(-alpha*L)+2*alpha*(H+c0)` in the exact unit-sharp native scope.

The all-constant-row variant retains the finite-stage birth divided by
`eta*h`, and only removes it in that prescribed classical limit. Its
additional pre-record debit tends to zero after division by record
mass because `2/sigma-1>0`. This is a valid optional simplification.

For spatially separated general anchors, the required record rate and
received velocity difference have different scaling. A velocity-only
normalization still does not supply the structural zero-birth source
used here. LRS32 therefore extends the SAME-POSITION sharp-native gate
to every order; it does not yet enlarge the unrestricted theorem ranges.
