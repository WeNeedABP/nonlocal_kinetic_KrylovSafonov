# A nonlinear defect bound for the tolerant actual law

Date: 28 October 2026. Author: `/root/entropy_approximation`.
Status: auxiliary derivation, author checked; separate review requested.
This sharpens TCC's linear forcing debit. TCC's certificate obstruction
remains restricted to that displayed linear-forcing/Markov upper bound;
it is not asserted for the sharper calculation below or every possible
first-moment argument.

## NDC1. Use the nonnegative receiving defects before taking expectations

Use CDT4/TCC's original full multiplier A+k, residual contrast
Delta=Lambda_*-lambda_*, source |g|<=H_0 alpha, initial defect at most
D alpha, and actual finite tolerant channel with a=L alpha and tolerance
omega(w). Write U=|F_alpha-I| and y(t)=E_Q U_t/alpha.

Only removed inward paired increments can increase the defect. On
that part of the removed channel,

    0<-(1-2I)delta_w^2F_alpha<=min(L alpha omega(w),2U).

The first bound is the tolerance criterion; the second uses nonnegative
receiving defects. Discarding the favorable outward contribution gives
the actual a.e. mean-drift inequality

    y'(t)<=H_0+(Delta/2)int_E min(L omega(w),2y(t))nu(dw). (NDC1.1)

To justify the expectation step, u -> min(L alpha omega,2u) is concave,
so Jensen bounds its expectation by its value at E U. At every fixed
finite annulus all drift integrals are integrable and y is absolutely
continuous. The same integrated inequality follows by localization
under the source-envelope version. No replacement of the actual law
or of its coefficient occurs.

The simpler CDT/TCC estimate replaces the minimum by L omega. NDC1.1
retains its defect dependence and may be strictly sharper.

## NDC2. Radial powers give an explicit bound uniform in the finite cutoff

Let p>sigma, theta=sigma/p, and choose

    omega_p(w)=min(|w|^p,1).

Extending the integral in NDC1.1 from the finite annulus to all increments
is legitimate: omega_p is integrable against nu near zero. Put
A_d=|S^(d-1)| for the normalization nu(dw)=|w|^(-d-sigma)dw. A direct
radial split gives, for every y>=0,

    int min(L omega_p(w),2y)nu(dw)
       <=A_d 2^(1-theta)[1/(p-sigma)+1/sigma]
                                             L^theta y^(1-theta). (NDC2.1)

For 2y<=L, split at r_0=(2y/L)^(1/p). The inner integral is
L r_0^(p-sigma)/(p-sigma), and the outer integral is
2y r_0^(-sigma)/sigma; their sum is exactly the right side after
including A_d. For 2y>=L, the left side equals
L A_d[1/(p-sigma)+1/sigma], and the right side is no smaller.

Let

    c_p=(Delta A_d/2)2^(1-theta)
                                      [1/(p-sigma)+1/sigma].

Then y'<=H_0+c_p L^theta y^(1-theta). For 0<=t<=T, the elementary
integral comparison (or its regularized proof with y+eta) yields

    y(t)<=[(D+H_0 T)^theta+theta c_p L^theta t]^(1/theta). (NDC2.2)

Indeed replace D+H_0 t in the integrated inequality by D+H_0 T and
compare with the explicit solution of z'=c_p L^theta z^(1-theta).
This estimate is independent of the finite annulus and its proposal or
removal rate. It therefore remains available for an annulus depending
on alpha, before any limiting change of law is asserted.

When H_0=0 and D>0, its sharper form is

    y(t)^theta<=D^theta
          +[Delta A_d 2^(-theta)/(p-sigma)]L^theta t.   (NDC2.3)

The inequality is a bound, not an assertion that the actual mean follows
this scalar ordinary differential equation. At D=H_0=0, equivalence of
each finite changed law already gives the zero defect inherited from the
original nonnegative martingale; the non-Lipschitz scalar comparison alone
should not be used to assert that uniqueness.

## NDC3. The large-power limit recovers the finite-band exponential scale

Fix a velocity radius R_0 in (0,1), take L=R_0^(-p), keep D>0 and H_0=0,
and send p to infinity. Then L^theta=R_0^(-sigma) and theta=sigma/p.
The right side of NDC2.2 has the exact limit

    [D^(sigma/p)
       +Delta A_d 2^(-sigma/p)R_0^(-sigma)t/(p-sigma)]^(p/sigma)
       --> D exp[(Delta A_d/sigma)R_0^(-sigma)t].        (NDC3.1)

This follows by expanding the logarithm around one. The rate is exactly
Delta nu{|w|>R_0}. Meanwhile L omega_p(w) tends to zero for |w|<R_0
and to infinity for |w|>R_0. Thus the limiting tolerance homogenizes
the fixed exterior band, while the interior still has the zero-tolerance
outward-sign thinning and is not homogenized in full,
and the defect certificate recovers its finite-band exponential scale.

Taking p large with a much larger L can make y/L very small, but the
bound on y itself then grows. NBM's microscopic trace depends on y,
not only on y/L. Hence a small retained-set ratio cannot be inserted
into the microscopic trace while dropping this accompanying growth.
This calculation does not rule out a different parameter choice or
additional signed/conditional information; it identifies the exact
tradeoff for this explicit radial-power family.

## NDC4. What is newly available

NDC1.1 is an actual nonlinear feedback inequality that improves the
linear source envelope used in TCC. It can be combined with the retained
event U>L alpha omega/2 and the exact old-posterior current instead of
restarting from an exponential likelihood bound. The radial-power
calculation is a concrete test of that refinement, not a target solution.
Any further improvement must keep both the mean defect controlling the
microscopic trace and the retained-channel ratio controlling the
macroscopic current.
