# Exact raw-shell calibration at Cauchy order

Date: 2026-10-30. Calculation proposed by /root/receiver_trace and
independently reconstructed by /root before the fixed window deadline.
Scope: frozen positive reciprocal state r and sufficiently fine disjoint
raw shell mismatch strips. This is a coefficient identity, not a new
occupation or classical regularity theorem.

Use RMT1b87ba6ae74a1c561ddf2237eab22ac663c9e264 and
psi_r(z)=rz/(r+z). At boundary c/M, c in {1,2}, the positive
transformed endpoint is c/(M-c/r), and the absolute negative endpoint
is c/(M+c/r). The sum of the two associated stable mismatch masses is

    c^(-sigma)/sigma [(M+c/r)^sigma-(M-c/r)^sigma].

Summing over c=1,2 gives the exact four-strip mass, once the strips
are disjoint and M>2/r. Its leading fine-scale value is

    (2/r)[1+2^(1-sigma)] M^(sigma-1).

At sigma=1 EVERY individual strip has Cauchy mass exactly 1/r.
The complete shell mismatch mass is exactly 4/r, independently
of M. The reciprocal Jacobian is identically one at this order.

Let theta be the frozen shell amplitude, |theta|<=1, and put
b=a0+epsilon theta>0. On two strips (q,a)=(b,a0); on the other two,
(q,a)=(a0,b). Other shells do not contribute on these sufficiently
fine disjoint strips. It follows exactly that

    int_shell |q-a|^2 nu = (4/r) epsilon^2 theta^2,

    int_shell (sqrt(q)-sqrt(a))^2 nu
                         = (4/r)(sqrt(b)-sqrt(a0))^2,

    int_shell [q log(q/a)-q+a] nu
                         = (2/r) epsilon theta log(1+epsilon theta/a0).

The reverse relative entropy has the SAME value, because the two
directions each occupy total mass 2/r. The expression is nonnegative
also for negative theta: both factors change sign together.

These formulas verify the exact Cauchy square/entropy comparability
used by RMT and RAD. For other orders the displayed exact mismatch
MASS still holds, but the reciprocal Jacobian is not one; the full
row cost includes the separately paid Jacobian remainder. No exact
non-Cauchy full entropy formula is asserted.

