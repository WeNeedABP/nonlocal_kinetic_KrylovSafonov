# Independent audit: even depression and contrast budget

Date: 2026-10-28. Author: /root/final_coupling_audit/log_power_check.
Audited source: `coupling_pair_even_depression_obstruction.md`.
Status: accepted as a necessary condition for the PCS/PSR safe
controlled generator criterion, with no obstruction to the original
equation or to all possible couplings asserted.

At z=0 the drift coefficients vanish, S(0)=1, and theta is odd.
The centered log increment is therefore exactly

    g(eta)=log S(eta)+[psi(theta(eta))+psi(-theta(eta))]/2-psi(0).

The selected increment has numerator 2g(u), giving the coefficient
lambda*2^(sigma+1)/sigma in EDO2. The PSR reflection term is precisely
the negative part of the same g times a weight between zero and the
stable kernel. Thus e>=0 excludes strict negativity for every
admitted action. An arbitrary odd periodic correction has e=0 and
is covered; no amplitude or derivative restriction on that odd
correction was used.

In fact the proof gives the slightly sharper qualitative necessary
condition that g(eta)<0 for at least one finite eta. The stated
condition A>0 is a weaker consequence and is valid.

I independently checked the integral constants. With c=B/2 and
r_0=(A/c)^(1/2), both A r_0^(-sigma) and c r_0^(2-sigma)
equal D=A^(1-sigma/2)c^(sigma/2). Hence

    integral_R min(A,c eta^2)|eta|^(-1-sigma)deta
      =2D[1/(2-sigma)+1/sigma]
      =4D/[sigma(2-sigma)].

The selected negative lower bound is
-lambda*2^(sigma+1)D/sigma. Adding the maximal favorable reflection
lower bound gives
-lambda*2^(sigma+1)(4-sigma)D/[sigma(2-sigma)], as in EDO7.
The positive residual lower bound follows from log S(eta)>=log|eta|
and e>=-A: its tail integral is 2 exp(-sigma A)/sigma^2.
Dividing the resulting necessary strict inequality by 2lambda/sigma^2
gives both displayed contrast budgets EDO8 without a missing factor.

The use of a stable-kernel upper bound on the negative reflection
weight reverses no sign: multiplying a nonpositive integrand by a
smaller nonnegative weight makes the contribution less negative.
The estimates therefore are lower bounds for every admitted safe
action, including reflection-only and omitted-selection actions.
They do not require simultaneous realizability of independently
extremized residual and common densities.

Uniformly bounded A and B cannot meet EDO8 as the contrast tends to
infinity. Allowing these quantities to depend on the contrast leaves
the construction problem open, exactly as the source states.
