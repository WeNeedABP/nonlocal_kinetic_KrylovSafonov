# Independent audit of the constant-initial-color positive-current estimate

Date: 2026-10-26. Reviewer:
`/root/clock_hessian/general_prior_passive`.
Candidate: `constant_initial_color_positive_current_bound_20261026b.md`,
frozen git blob `826878cff0d1f02d94e7feb541be68d03bc4fb18`.
Dependency read: FHP, frozen
`653720384456ed3692ba3bc63b8c25e5154eb595`.
Verdict: NO_GAP_FOUND in CIC1--4's stated auxiliary scope.

The complete candidate was read and its identities, q integral,
subprobability normalization and actual stopped-martingale estimate were
reconstructed independently. This is not a review of a full target proof.

## Reconstructed positive bound and all-q integration

With the PRE posterior kept fixed, expanding the two squares gives

    T_q=E(F-m(O))^2-E(F-m(O+J))^2.

The endpoint loss is nonnegative regardless of dependence between the
hidden color/state and its passive jump. Thus (T_q)_+ is bounded by the
preconditional variance V_C, which is at most the unconditional color
variance. No post-jump posterior has been substituted in that formula.

For fresh centered odd Lipschitz Brownian marks independent of the external
Gaussian, FHP supplies the second bound C q/A_h (and the trivial bound).
The preconditional variance depends on the copied covariance but NOT on
q. For V_C>0, splitting at q=A_h V_C, with constants absorbed if needed,
gives explicitly

    integral q^(-1-alpha) min(V_C,q/A_h)dq
       =A_h^(-alpha)V_C^(1-alpha)
                              [1/(1-alpha)+1/alpha].

Both endpoints converge because 0<alpha<1. If V_C=0 the positive current
vanishes identically. The fixed amplitude interval only affects constants.

## Stable averaging and killed mass

Using V_C<=Var_P(F) before averaging is legitimate even though V_C and
A_h are dependent. The all-q bound becomes
C Var_P(F)^(1-alpha) E A_h^(-alpha)=C Var_P(F)^(1-alpha)/h.
Integrating h over [h_0,H] gives exactly the retained log(H/h_0).
The positive part is inside the copy expectation, as claimed.

For a subprobability mass m>0, normalize it and use
Var_(P/m)(F)<=D/m, where D=integral|F-c|^2dP. Perspective first variation
is degree-one homogeneous in the prior, so the factor is
m(D/m)^(1-alpha)=m^alpha D^(1-alpha). It is at most D^(1-alpha) for
m<=1. The zero-mass case is zero. No inverse survival factor remains.

## Actual stopped color identity

Under the candidate's explicitly assumed original source/martingale
identity and square-integrability, the inequality

    E|F(r wedge tau,Z_(r wedge tau))-c|^2
        <=2 E M_r^2+2 eta^2 r^2
        <=2 E_original+2 eta^2 r^2

requires no independence or orthogonality between martingale and source.
Restricting to alive trajectories only decreases this nonnegative square.
Substitution into the subprobability estimate and integration in physical
time gives CIC3.3 with the stated T factor and exponent 1-alpha.
The use of the ORIGINAL bracket energy is explicit; no auxiliary receiving
kernel or copied-clock energy is substituted.

## Scope and remaining interfaces

The estimate is valid for a constant initial color and for the actual
stopped martingale/source identity as stated. Localization must retain its
exit/cutoff contributions; those are not implicitly bounded here. A mixed
initial color generally adds a non-small variance, as the candidate says.
The factor log(H/h_0) is not uniform as h_0 tends to zero. Hence this result
does not by itself settle the microscopic copied-horizon interval, the
common-observation receiver comparison, or the unrestricted Holder target.
No material gap was found in those correctly delimited conclusions.
