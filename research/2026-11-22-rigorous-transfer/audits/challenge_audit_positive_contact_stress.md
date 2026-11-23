# Independent audit of the positive contact stress and exact current

Date: 22 November 2026. Auditor: `/root/proof_challenge`.
Reviewed identifier: **PCS35**.

## Exact source and verdict

Current note:
`notes/contact_positive_stress_and_original_row_current.md`,
Git blob `e7b1b3e8f7b97a8f38760bfdf7058e213dcbae7f`.

Initially reviewed bytes:
`ff38813524f8275e322b7bc2758a8997d2addb49`, preserved at
`versions/contact_positive_stress_ff38813.md`.
The two clarifications in the current version specify the operator norm
in P10 and the admissible strict-contrast choice lambda<c<=Lambda in
the calibration. No proof changed.

**Verdict: NO_GAP_FOUND in the stated auxiliary identity and calibration.**
This result makes the contact/reference current exact as a distribution
and separates the unpaid original-row residual. It does not supply
original occupation, decoder transfer, or the target estimate.

## 1. Positive Taylor stress

For h=y-z, Taylor's integral formula is

    phi(y)-phi(z)-grad phi(z) dot h
      =int_0^1 (1-a) h^T D^2 phi(z+a h)h da.

Averaging over the barycentric contact kernel removes the linear term.
This proves P1--P2, with no contact selection derivative or Jacobian.
The matrix measure is positive semidefinite because every integrand
is a nonnegative scalar multiple of h tensor h. Integrating its trace
over a gives exactly one half of the quadratic displacement, proving P3.

The distributional identity P4 has a positive sign: a second
distributional derivative acts on a test by its second derivative.
The GQL35 live displacement bound and Qbar>=m_*I give
`trace mass S_r<=E_alpha/m_*`. Time integration gives P5.
These are estimates for the unnormalized live subprobabilities.

## 2. Forward commutator and true exit source

Let P denote the forward operator
`partial_r+div(Cz .)-L_lambda`. For a smooth test its negative
distributional adjoint is
`A_lambda=partial_r+Cz dot grad+L_lambda`.
The complete constant operator commutes with every phase derivative.

The affine transport identity is

    D^2[(Cz) dot grad phi]
       =(Cz) dot grad D^2phi+C^T D^2phi+D^2phi C.

Equivalently,

    P(partial_a partial_b S_ab)
       =partial_a partial_b
          [P S-CS-S C^T]_ab.

This verifies both the ordering and the minus signs in P8. Testing the
identity gives P9 directly. The positive stress and the operator norm
bound then yield P10 with the displayed constant.

For the live stopped occupation, the full-space forward defect is
initial mass minus the actual exit measure, including the chosen horizon.
This remains true for a jump exit: stopped Dynkin evaluates the test
at the real receiving point. Even though that point is outside the
live region, it must be retained in the full-space distribution. The
note uses this convention. Tests compactly supported in the open time
interval remove the initial and horizon faces but not interior exits.

The discussion of endpoint traces is also correct. Applying a
distributional time derivative to the stress does not prove that this
derivative is a finite measure. Without specified contact endpoint
traces the open-time interpretation is the valid one. If traces exist,
the distributional derivative keeps rather than deletes them.

## 3. The independent original-row residual

With the actual source row evaluated at each contact y,

    J_k=(L_k^*-L_lambda)mu

has exactly the weak expression P11. Subtracting this term from the
constant-row equation gives P12 with sign -J_k. Source increment
evenness permits the symmetric second-difference representation;
no receiver symmetry is used. For compactly supported smooth tests
the small marks are integrable by second derivatives and the large
marks by boundedness. Every receiving mark is kept.

The small stress controls the difference current only in the
negative-order topology displayed in P10. It neither bounds J_k
nor authorizes pairing that current with a changing native feature
whose required derivatives are unbounded. The source note states
these limitations explicitly.

## 4. Zero-cost calibration

For G=1 and F=0, p-G is itself convex. Thus Gamma=p-1, U=1, and the
identity contact kernel is genuine. All the stated feature-specific
resources vanish, and S=0 with mu=rho.

When Lambda>lambda choose lambda<c<=Lambda. For the full constant
lambda reference law and the constant original row c,

    P_c rho=(lambda-c)L_1 rho.

For a point-source reference, or generic localized smooth data, the
reference Fourier transform is nonzero at a nonzero velocity
frequency, while L_1 has multiplier -c_sigma|eta|^sigma. Hence the
right-hand side is nonzero. This confirms P13 and its sign.

The calibration is admissible for every strict contrast and shows
exactly that vanishing feature resources cannot identify an entire
original-row law. It does not show failure of a feature-specific
comparison, nor failure of the target. The equal-row case has J_k=0,
as it should.

## 5. Unresolved use of this identity

The note correctly leaves two separate obligations:

1. Strengthen or exploit the stress current enough to test the actual
   changing native observable.
2. Pay the original-row residual, or prove a comparison that does not
   require identifying the contact lift with the original occupation.

The first is not supplied by small quadratic transport cost alone.
The second is independent, as the constant-field calibration shows.
These are precise boundaries of PCS35, not a refutation of all
contact/current approaches.

