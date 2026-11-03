# Audit of the robust OU oscillation and Euler-residual estimates

Date: 3 November 2026. Auditor: `/root/trace_geometry`.

Source: `copy_robust_euler_residual_ou_oscillation.md`,
blob `529cda9dbb6b8eef57bd51ee11650cff5436d89d`.

Verdict: **NO_GAP_FOUND** in ERF1--6, using the independently audited
AHO and VHO inputs. I reconstructed the barrier with weighted error,
the absolute-residual shifts, the dilation identity, and the escaping
weighted-norm calibration. The final source includes the requested
precision on the prescribed-time slice in ERF5.

## 1. Weighted residual and compact oscillation

The Lyapunov calculation at p=2gamma gives the structural exterior
bound `(M^+-B)rho^(2gamma)<=-(gamma/sigma)rho^(2gamma)` after fixing
one sufficiently large radius, uniformly for small gamma. The barrier

    W=M+[2N+2sigma H/gamma](rho^(2gamma)-1)

dominates F on the interior compact and at infinity. At a positive
global maximum of F-W, the drift and second-increment comparisons
hold while the reaction term is bounded using the ACTUAL value
`F<=N rho^gamma`. This gives exactly the strict contradiction in
ERF5. The positive reaction is not handled by an invalid comparison
principle. Applying the same argument to -F proves the lower bound.

Multiplication of the barrier coefficient by the power difference
costs `C(gamma N+H)`, since
`rho^(2gamma)-1<=2gamma rho^beta log rho`. This pays both the excess
on a fixed enlarged support and the complete receiving tail away from
the comparison base. The compact nonnegative cutoff consequently has
one-sided source `C(gamma N+H)`. VHO's actual fixed-set comparison
then proves the stated compact oscillation estimate. All constants
may depend on the fixed output compact but are uniform in gamma,N,H.

## 2. The absolute-residual normalization is distinct and valid

After setting the weighted norm to one, a residual at most
`epsilon gamma/sigma` makes both F+epsilon and -F+epsilon zero-error
upper solutions for `M^+-B+gamma/sigma`. Their exterior comparisons
give `M>=3/4-epsilon`. If the compact minimum were at least epsilon,
the second comparison would imply F>=epsilon everywhere; F-epsilon
would then be a nonnegative lower supersolution with positive reaction.
The audited one-sign theorem forces F=epsilon, contradicting norm one.

Thus m<epsilon and the compact gap is at least
`3/4-2epsilon=1/2`. The tail excess and ordinary comparison source
are O(gamma), so the same fixed-set estimate gives the contradiction.
Scaling recovers ERF8. This reasoning uses an UNWEIGHTED source bound;
it does not incorrectly infer weighted-norm control from ERF2 alone.

## 3. Exact Euler sign, factor, and slice hypothesis

At t=-1, the Euler defect is

    E_gamma U=-sigma U_t+(1+sigma)y U_y+z dot U_z-gamma U.

Solving for U_t and adding z_1 U_y gives exactly

    (partial_t+v_1 partial_x)U
                  =BF-(gamma/sigma)F-(1/sigma)E_gamma U.

The factor 1/sigma and the sign in ERF9 are therefore correct. The
weighted and absolute residual estimates then give ERF10--11.

The final source now states that the neighborhood sandwich must hold
pointwise classically or in the patched-viscosity sense, or that the
specified receiving-tail/transport continuity justifies promotion of
an a.e. equation. An a.e. source representative by itself does not
select a prescribed time slice. This is the correct scope.

For the logarithmic-dilation family, direct differentiation gives
the extra term `-(1/sigma)partial_s F_s`. A VERIFIED Lipschitz bound
in that variable supplies a bounded touching time slope under a
quadratic time penalty and hence a slice source. The note correctly
does not infer that bound from small-power growth or continuity.

## 4. The escaping-norm example has the claimed small weighted defect

For `F_n=rho^gamma chi((log rho-L)/W)`, with L=1/gamma and
W=1/gamma^2, the weighted norm is one and every fixed compact is
eventually in its zero region. The drift/reaction cancellation leaves

    rho^gamma[(gamma/sigma)chi/D
                    -(chi'/(sigma W))(1-1/D)].

After division by rho^gamma this is bounded by
`C gamma exp(-2L)+C/W`. At rho>=exp(L/2), directional derivatives
up to order two have the displayed powers of rho, uniformly in n;
the stable small/large-mark split bounds the weighted generator by
`C exp(-sigma L/2)`. Below that region F_n is zero and any nonzero
receiver requires a mark of size at least c exp(L). Its entire
receiving integral is exponentially small as well. The total
weighted defect is therefore o(gamma).

The transition occurs at exponentially large rho and has no fixed
compact oscillation. Its unweighted drift error is not small. Thus
the example is consistent with both the compact estimate and the
absolute-source norm estimate; it does not contradict the homogeneous
zero-source theorem.

## 5. Limits retained

The exact GPO growth Liouville problem is still stronger than the
homogeneous or small-Euler-defect subclass. Averaging logarithmic
dilations need not retain compact nonconstancy or the two-sided Pucci
inequalities. The strict-contrast forward-semigroup calibration in
ERF7 correctly illustrates the latter: the mean starts at zero but
has a nonzero order-one time derivative, whereas its velocity second
increments are order t. It is explicitly a forward calibration, not
an ancient target counterexample.

The completed result is a quantitative necessary Euler defect for a
noncollapsing normalized slice, together with the stated conditional
exclusion. No such defect estimate has been proved for the original
sharp family, and no target resolution is inferred here.
