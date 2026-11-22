# Independent audit of the joint-sum exponential Euler reserve

Date: 22 November 2026. Auditor: `/root/proof_challenge`.
Source: `notes/contact_joint_sum_exponential_euler_reserve_and_paid_baseline.md`, exact **e931d184520bf4403fc4a43a425889f346d9c717**. Its predecessor `40f21d9313659b532e4f5edd8a21926c3fbe4ad5` was read completely; the current normalization correction was then inspected.

**Verdict: NO_GAP_FOUND in the stated finite-current and actual-baseline scope.** Neither a rough-row current nor covariance-copy closure is proved by this result.

## Reconstructed calculations

For `f(r)=r^p+(1-r)^p`, the total Euler tests are `T0=f+(1-r)f'`, `T1=f-rf'`. Their derivatives are `(1-r)f''` and `-rf''`; hence the coefficient of the second derivative of the posterior cancels. The remaining completed local density is exactly `-P f''[1+r(1-r)f f''/(T0T1)]|grad r|^2`.

Expanding the numerator gives `B=(1-p)f^2+p^2 r^p(1-r)^p/[r(1-r)]`. Also `T0T1-B=-r(1-r)ff''`. Dividing its displayed `W` by `r^p(1-r)^p/[r(1-r)]` gives the sum `r^p(1-r)^(2-p)+r^(2-p)(1-r)^p+r^2+(1-r)^2`, at most two by weighted AM-GM. This proves the literal fraction `p/(2-p)`.

For `omega=rT0/f`, direct differentiation gives `omega'=B/f^2>0`. The derivative of the oriented logarithmic current is exactly `f''(r')f(r')/[T0(r')T1(r')]*(omega(r)-omega(r'))`. Its sign is negative to the left of `r` and positive to the right, establishing the full oriented constant-floor sign. The rough sender arrays are not replaced by a common posterior coefficient.

The function `H_p(a,b)` is concave and homogeneous: each summand is a weighted geometric mean of the positive linear forms `a+b` and `a` or `b`. This proves the Jensen-gap sign for the same Gaussian/source prior. At an unobserved source the capped-pair identity reduces the baseline to `F_p(D)=H_p(exp(-beta D),ell)`. Its logarithm is the sum of two log-sum-exponential functions, so it is convex and decreasing, with derivative between `-beta F_p` and zero. The exact convex chain together with `AD<=C` therefore gives `A F_p(D)>=-beta C F_p(0)`. The two variation bounds follow from the actual baseline upper bound and the initial deficit, with the correct signs for subtracting that baseline. The parameter p must remain fixed for this ledger, as the source states.

For the mass-subtracted shape, expansion at zero gives `S0=p r^(p-1)-p+(1-p)r^p+O(r^2)` and `S1=(1-p)r^p+O(r^2)`. Adding the exact curvature term produces `-p(1-p)^2 r^p+(1-p)r^(2p)+o(r^p)`, while the denominator is asymptotic to `p(1-p)r^(2p-1)`. Thus the negative rare-posterior fraction in J15 is genuine.

## Inspected correction and remaining gate

The source originally wrote `T_i=1+O_b(p)`. For its unnormalized entropy, `f` tends to two and the correct statement is `T_i=2+O_b(p)`. The current version makes exactly that correction, already identified by root. No derivative or reserve formula changes.

The paid calendar variation does not create a relative current for the nonnegative Jensen gap `Z=N-U`. The full rough-row remainder, covariance copy, and any varying-p baseline derivative remain separate obligations. The audit does not assert the authoritative Holder target.
