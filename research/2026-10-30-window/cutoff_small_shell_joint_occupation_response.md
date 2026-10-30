# A small shell has a vanishing joint spatial occupation response

Date: 2026-10-30. Author: `/root/fixed_cutoff`.
Root proposed the scalar Gram/action comparison and independently
reconstructed the one-dimensional resolvent scaling used below.
Status: complete auxiliary theorem; independent audit requested.

Exact probability input: GQA,
`cutoff_scalar_gram_quadratic_action.md`, frozen
`ae9105d05414ada52e2324c29c989b9ae4b5a1a8`, independently audited in
`scalar_audit_scalar_gram_action.md`,
`423c82035d19a7f96f9c299de0a77b0507382bfd`.

Finite action already implies equivalence with the scalar reference,
hence absolute continuity of joint occupation. The new conclusion here
is a DELTA-SMALL quantitative comparison of joint (t,x) occupation,
uniform over arbitrary predictable feedback inside the small shell.
The positive scalar history and the short observation horizon are
essential stated hypotheses. General kernels do not acquire them merely
by being stable-comparable.

## SJO1. One-dimensional primary theorem

Fix 0<sigma<2, a0>0, tau>0, L<infinity, and 0<delta<=1. Put

    p=1+sigma,  H=delta^sigma,
    J=[a,b],   a>=tau,   b=a+L H.

Let P be any actual even stable kinetic law, with no continuous velocity
martingale and zero symmetric-truncation drift. Assume its row equals
a0 before a, differs from a0 only during J and at marks |w|<=delta,
and obeys the deterministic pathwise quadratic-action bound

    integral_J integral |k_t(w)-a0|^2/a0 nu(dw)dt<=A,
    nu(dw)=|w|^(-1-sigma)dw.                              (SJO1.1)

The initial phase distribution is arbitrary. Let P0 be scalar a0-stable
with the same initial law. Write

    m_P(dt,dx)=1_J(t)dt Law_P(X_t)(dx),
    m_0(dt,dx)=1_J(t)dt Law_0(X_t)(dx).

Their difference has a density r on J x R satisfying

    ||r||_(L2(dt dx))
       <=C_(sigma,a0,tau,L) [exp(A)-1]^(1/2)
                                      delta^((1+sigma)/2). (SJO1.2)

Consequently, for any Borel set K of finite Lebesgue measure,

    H^(-1) ||m_P-m_0||_(TV(J x K))
       <=C_(sigma,a0,tau,L) |K|^(1/2)
                          [exp(A)-1]^(1/2) delta^(1/2).   (SJO1.3)

For an arbitrary predictable one-shell perturbation bounded by
epsilon rho(w/delta), with 0<=rho<=1 supported in {1/2<|w|<1}, its
duration at most L H gives A<=C epsilon^2. Thus the right side of
(SJO1.3) is at most C epsilon sqrt(delta) for bounded epsilon. No phase
regularity, sinusoidal representation, fixed focal target, or initial
phase moment is used.

## SJO2. Scalar reference, density bound, and exact martingale duality

GQA's inverse change of measure constructs a scalar reference P0 from
the GIVEN actual law. Its forward density Z is one up to time a and
satisfies

    E_0 Z_b^2<=exp(A),
    E_0 integral_a^b integral Z_(s-)^2 theta_s(w)^2
                                    a0 nu(dw)ds
                       =E_0 Z_b^2-1<=exp(A)-1,
    theta=(k-a0)/a0.                                     (SJO2.1)

The equality is the stopped square identity for its square-integrable
likelihood martingale, followed by monotone localization. The support
of theta is contained in J x {|w|<=delta}.

Under P0 the phase density p_s^0(x,v), from any initial probability, has
the uniform bound

    ||p_s^0||_infinity<=C_(d,sigma,a0) s^[-d(sigma+2)/sigma].
                                                               (SJO2.2)

For completeness, the scalar increment characteristic function is

    exp[-a0 c_(d,sigma) integral_0^s |eta+r xi|^sigma dr].

Norm equivalence for vector-valued affine functions gives a lower bound
c[s|eta|^sigma+s^(1+sigma)|xi|^sigma] in its exponent. Its Fourier
integral is therefore bounded by the right side of (SJO2.2). An arbitrary
initial law only mixes translations of this density. In particular
p_s^0<=C_tau for s in J, without any initial moment assumption.

Take a real or complex g in C_c^infinity(J interior x R^d), extended by
zero in time outside J, and define the scalar future occupation test

    u_g(s,x,v)=integral_0^(b-s)
        [P_h^X g(s+h,.)](x+h v)dh,       a<=s<=b,         (SJO2.3)

where P_h^X has spatial Fourier multiplier

    exp[-a0 c_(d,sigma)|xi|^sigma h^(1+sigma)/(1+sigma)].

Under the scalar law, the martingale for
F_g=integral_a^b g(t,X_t)dt has jump
u_g(s,X_s,V_(s-)+w)-u_g(s,X_s,V_(s-)). Product with the likelihood
martingale gives the exact identity

    E_P F_g-E_0 F_g
      =E_0 integral_J integral Z_(s-) theta_s(w)
                 Delta_w^v u_g(s,X_s,V_(s-)) a0 nu(dw)ds. (SJO2.4)

This is proved first for smooth bounded g by the actual compensated
martingale formula and the product rule; all displayed test derivatives
are bounded on the finite horizon. Square-integrable localization then
gives (SJO2.4). No differentiability of the perturbed row is involved.

Cauchy--Schwarz and (SJO2.1) reduce its absolute value to

    [exp(A)-1]^(1/2)
       [E_0 integral_J integral_(|w|<=delta)
                   |Delta_w^v u_g(s,X_s,V_s)|^2 a0 nu(dw)ds]^(1/2).
                                                               (SJO2.5)

Thus the remaining task is an estimate under the EXACT scalar law.

## SJO3. The scalar short-horizon resolvent energy

Extend the test in (SJO2.3), for purposes of Fourier analysis only, by

    U_g(s,x,v)=integral_0^(L H)
                  [P_h^X g(s+h,.)](x+h v)dh,   s in R.

For s in J this agrees with u_g because g vanishes after b. Taking
Fourier transforms in (s,x) gives, with either consistent Fourier sign
convention,

    U_hat(omega,xi,v)=g_hat(omega,xi)
       integral_0^(L H) exp[i h(omega+xi.v)]
                              exp[-c0|xi|^sigma h^p]dh,
    c0=a0 c_(d,sigma)/p.                                 (SJO3.1)

For d=1, Plancherel in v after the change of variable xi v gives the
exact energy multiplier, up to the fixed Fourier-normalization factor,

    S_delta(xi)=1/|xi| integral_0^(L H)
              exp[-2c0|xi|^sigma h^p] I_delta(h xi)dh,
    I_delta(q)=integral_(|w|<=delta)
                             |exp(i q.w)-1|^2 nu(dw).     (SJO3.2)

The point xi=0 has zero velocity difference and is harmless. The same
formula will be used below for a one-dimensional velocity coordinate
parallel to xi in any dimension. Isotropy makes I_delta depend only
on |q|. Its elementary bounds are

    I_1(q)<=C min(|q|^2,|q|^sigma),
    I_delta(q)=delta^(-sigma) I_1(delta q).                (SJO3.3)

Put xi=delta^(-p) zeta and h=delta^sigma r. Then

    S_delta(xi)=delta^p /|zeta| integral_0^L
                 exp[-2c0|zeta|^sigma r^p] I_1(r zeta)dr.
                                                               (SJO3.4)

For |zeta|<=1, use I_1(r zeta)<=C r^2|zeta|^2 to bound the
remaining factor by C_L|zeta|. For |zeta|>=1, the full stable bound in
(SJO3.3), followed by extending r to infinity, gives

    C |zeta|^(sigma-1) integral_0^infinity
                   r^sigma exp[-2c0|zeta|^sigma r^p]dr
                         =C |zeta|^(-1).

Therefore, for every sigma in (0,2),

    sup_xi S_delta(xi)<=C_(sigma,a0,L) delta^(1+sigma).    (SJO3.5)

Plancherel in (s,x), then in the one velocity coordinate, now gives in
dimension one

    integral_(R_s x R_x x R_v) integral_(|w|<=delta)
                          |Delta_w^v U_g|^2 nu(dw)ds dx dv
                     <=C delta^(1+sigma)||g||_2^2.        (SJO3.6)

One can insert spatial frequency cutoffs 1/N<=|xi|<=N first. The
formula is then ordinary Plancherel; (SJO3.5), Fatou, and approximation
give (SJO3.6). This avoids assuming that U_g itself is globally L2 in
v at zero spatial frequency. Only its displayed velocity differences
are estimated.

Multiply (SJO3.6) by the phase-density bound C_tau from (SJO2.2),
and insert it in (SJO2.5). The result is

    |integral g d(m_P-m_0)|
       <=C_tau [exp(A)-1]^(1/2) delta^(p/2)||g||_2.

Hilbert-space duality proves (SJO1.2). Cauchy--Schwarz on J x K, whose
Lebesgue measure is L H |K|, then proves (SJO1.3).

## SJO4. All dimensions after a controlled velocity stop

In dimension d>=1, rotate v so its first coordinate is parallel to a
nonzero xi. The integrand in (SJO3.1) and its velocity difference depend
only on that coordinate. For B>=1,

    integral_(|v|<=B) |Delta_w^v U_hat|^2dv
       <=C_d B^(d-1) integral_R
                    |Delta_w^v U_hat(v_parallel)|^2dv_parallel.

Thus exactly the same argument gives

    integral ds dx integral_(|v|<=B)dv integral_(|w|<=delta)
                      |Delta_w^v U_g|^2 nu(dw)
                <=C B^(d-1) delta^p ||g||_2^2.           (SJO4.1)

Follow the GIVEN actual law until its first velocity exit from the ball
of radius B after a, and continue with fresh scalar noise. Denote this
spliced law by P^B. If the incoming velocity already lies outside the
ball, switch immediately at a. Before the exit jump its pre-jump
velocity is inside the ball, so the perturbation under P^B is supported
at |V_(s-)|<=B. The jump causing exit is included; this is the predictable
stopped interval. Its action remains at most A.

Apply GQA and (SJO2.4) to P^B. The second factor in (SJO2.5) is now
restricted to |V_(s-)|<=B, so (SJO4.1) gives

    ||density(m_(P^B)-m_0)||_(L2(J x R^d))
       <=C_tau B^((d-1)/2) [exp(A)-1]^(1/2) delta^(p/2).
                                                               (SJO4.2)

This part holds for every initial probability. To pay the stop
quantitatively, suppose additionally |V_0|<=M almost surely and b<=T_*.
For B>=2M+1, the standard actual stable maximal estimate, obtained by
splitting jumps at B/4 and applying the L2 maximal inequality to the
smaller compensated jumps, yields

    P(velocity exit before b)<=C_(sigma,Lambda,T_*,M) B^(-sigma).
                                                               (SJO4.3)

This estimate applies to the given law, with arbitrary predictable
even rows; no moment of its large stable jumps is used. Couple P and
P^B by the stopped path and fresh scalar continuation. Their time
occupation measures on J x K differ in total variation by at most
2 L H times the exit probability. Combining this with (SJO4.2) gives

    H^(-1)||m_P-m_0||_(TV(J x K))
       <=C [B^(-sigma)
           +|K|^(1/2) B^((d-1)/2)
                              [exp(A)-1]^(1/2) sqrt(delta)].
                                                               (SJO4.4)

For bounded A, finite |K|, and fixed compact initial velocity support,
choose B proportional to delta^[-1/(2sigma+d-1)] (and at least 2M+1).
This gives the uniform all-dimensional rate

    H^(-1)||m_P-m_0||_(TV(J x K))
                              <=C delta^[sigma/(2sigma+d-1)].
                                                               (SJO4.5)

The exact B-dependent bound (SJO4.4) retains the amplitude dependence
and can be optimized further when A is small. In dimension one no stop
is necessary: (SJO1.3) is stronger in hypotheses and retains its explicit
factor [exp(A)-1]^(1/2).

## SJO5. What this does and does not resolve

The comparison concerns the JOINT time-space occupation measure, with
arbitrary bounded Borel tests on J x K after density. Its conclusion is
stronger than convergence of individual Fourier coefficients, time-erased
occupation, or weak convergence of endpoint laws. In particular a single
small shell of bounded action cannot retain an order-one normalized
joint occupation discrepancy on a kinetic-length window after the stated
fixed scalar history, even with arbitrary predictable feedback.

SAC nevertheless has a pure endpoint at its accumulation time. There is
no conflict: endpoint evaluation is not controlled by the occupation
norm, and the full cascade has unbounded total available quadratic
action. Inserting all earlier phase-dependent shells also destroys the
literal scalar-history hypothesis of SJO1. A justified weighted or
iterated comparison is needed to pass that interface; it is not supplied
by the single-shell theorem alone.

The unrestricted research target and the fixed-cutoff spatial-tag gate
therefore remain open after this result. The specific new estimate is a
quantitative delta-small joint occupation response for a full actual
finite-action shell, with its initial-history and horizon costs explicit.
