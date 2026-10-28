# Temporal regularization of phase-smooth endpoint sandwiches

Date: 2026-10-28. Author: `/root/reset_trace`. Status: complete auxiliary
candidate; fresh independent audit requested. This is a sequence-closure
and approximation result. It does NOT assert pointwise viscosity stability
under weak-star convergence of arbitrary measurable time coefficients.

The phase-envelope input is TPC in
`counterexample_probe_time_endpoint_phase_closure.md`, frozen blob
`370cfc709fa12e2b428d088f91da293e5870ca27`. The fixed-endpoint construction
is FMA, frozen `0555f5f3aedb0e39aa44a9bc5773610c102ce375`. Both sources
are retained with their exact scopes.

## TET1. Input and conclusion

Use physical half-centered generators, T=partial_t+v.grad_x, and
nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2. Let l(t,w),b(t,w) be deterministic
measurable functions of time and increment, even in w, with

    lambda<=l(t,w)<=b(t,w)<=Lambda.

Write M_t^+ and M_t^- for their exact upper/lower extremals. Fix a
bounded continuous u on a time/spatial strip with all receiving velocities.
On every smaller compact equation neighborhood assume the following
one-sided approximation property, supplied by TPC for its classical
sequence limits. There are U_j^+,U_j^- with norms at most M+o(1),
M=||u||_infinity, converging locally uniformly to u, continuous in time,
smooth in phase with all phase jets locally continuous in time and
globally bounded on a smaller time/spatial strip, and satisfying

    T U_j^+ <= M_t^+ U_j^+ + H+epsilon_j,
    T U_j^- >= M_t^- U_j^- - H-epsilon_j,                (TET1.1)

in distributions, where epsilon_j->0 and H>=0 is constant.
The global phase-jet bounds may depend arbitrarily on j.

Then on each prescribed interior compact cylinder there are bounded
classical functions w_j converging uniformly to u, with norms at most
M+o(1), satisfying

    T w_j=L_(k_j)w_j+h_j,          |h_j|<=H,             (TET1.2)

on a fixed neighborhood of that cylinder. Their coefficient interval
is a TEMPORALLY AVERAGED interval:

    l_(tau_j)(t,w)<=k_j(t,x,v,w)<=b_(tau_j)(t,w),
    l_h=rho_h *_t l,       b_h=rho_h *_t b,

for a smooth nonnegative time mollifier and widths tau_j->0. Below a
single mollifier width is denoted h; h_j in (TET1.2) is the scalar source.
Every k_j is even in w and obeys the original lambda/Lambda bounds.
No claim that k_j lies in the unaveraged time interval is made.

If there is a deterministic even reference a(t,w) between l and b with

    esssup_t int [(a-l)^2+(b-a)^2]|w|^(-d)dw<=D,        (TET1.3)

then every k_j satisfies EDH with reference a_h=rho_h*_t a and the
same global budget D. Consequently the uniform EDH estimate transfers
to u. All approximation parameters may depend on the time coefficients;
the transferred estimate depends only on the structural data and D.

## TET2. A continuous commutator with vanishing time integral

Work on nested compact time intervals, with the convolution taken only
inside the outer one. Extend the endpoint/reference triple outside the
outer interval by l=a=b=lambda. This preserves all bounds and (TET1.3).
Let

    dmu_2(w)=(1 wedge |w|^2)nu(dw).

This is a finite measure. The endpoint functions minus lambda belong
to L1(dt;L1(mu_2)) on the extended time line. Define

    E_h(t)=C_J int rho_h(t-tau)
          [||l(tau,.)-l_h(t,.)||_(L1(mu_2))
             +||b(tau,.)-b_h(t,.)||_(L1(mu_2))]dtau,  (TET2.1)

where C_J bounds the centered second differences of both fixed
phase-smoothed U_j by C_J(1 wedge |w|^2). It is finite and may depend
on j. At this stage j is fixed and h tends to zero afterward.

For fixed h, E_h is continuous. Indeed time translation of rho_h is
continuous in L1, all endpoint values are uniformly bounded in
L1(mu_2), and l_h,b_h are continuous as L1(mu_2)-valued functions.
The triangle inequality gives those three continuity payments directly.

Also

    ||E_h||_(L1(dt))->0.                               (TET2.2)

For example replace l_h(t) by its defining average in the norm and
use Jensen/triangle inequality. The resulting double average is
bounded by the supremum of
`||l(.-s,.)-l(.,.)||_(L1(dt mu_2))` over |s|<=2h, after subtracting
the constant lambda. Translation continuity of L1 proves convergence.
The same holds for b. No uniform modulus over the coefficient class,
and no pointwise continuity of its original time sections, is assumed.

## TET3. Temporal Jensen error and source correction

Fix one pair U^+,U^- from (TET1.1), and let U_h^+/-=rho_h*_t U^+/-. On
a fixed compact base cylinder, temporal convolution commutes with T.
For the lower operator, split

    M^-_(l_h,b_h)(U_h)-int rho_h(t-tau) M^-_(l(tau),b(tau))U(tau)dtau

into the Jensen defect at the FIXED averaged endpoints l_h(t),b_h(t)
and the endpoint-change error. The latter is at most E_h(t) in absolute
value by the second-difference bound used in TET2. The former is
nonnegative by concavity and bounded by

    C Lambda int rho_h(t-tau) int
             |delta_w U(tau,z)-delta_w U(t,z)| nu(dw)dtau.

Its supremum on the compact cylinder is a number eta_h tending to zero.
For |w|<1 use local time continuity of D_v^2 U and its integral
second-difference formula. On 1<=|w|<=R use local time continuity of U.
The tail |w|>R is bounded by C M R^-sigma. First choose R large, then
h small. All receiving sets used for the first two parts are compact.
This argument uses the FIXED phase smoothing and does not demand a
uniform modulus for the original unsmoothed sequence.

The convex upper-operator defect has the opposite algebraic sign but
the same absolute bound. Distributional convolution of (TET1.1) hence
gives smooth time/phase functions satisfying

    T U_h^+ <= M^+_(l_h,b_h)U_h^+ +H+epsilon_j+E_h(t)+eta_h,
    T U_h^- >= M^-_(l_h,b_h)U_h^- -H-epsilon_j-E_h(t)-eta_h.
                                                               (TET3.1)

The convolution is smooth in time and in phase, and the right-hand
operators are continuous, since l_h,b_h are uniformly time-continuous
in w and the phase jets pay the stable singularity. Thus these
distribution inequalities hold pointwise on the interior cylinder.

Choose h after j so that the integral of E_h and eta_h are as small as
needed. A continuous nonnegative function on the compact time interval
has a smooth nonnegative majorant with arbitrarily small additional
integral: smooth it uniformly and add its uniform approximation error.
Let d_j(t)>=epsilon_j+E_h(t)+eta_h be such a majorant, and put

    Q_j(t)=int_(t_0)^t d_j(s)ds.

The sup norm of Q_j tends to zero along a diagonal choice. Therefore

    A_j=U_h^+-Q_j(t),       B_j=U_h^-+Q_j(t)

still converge locally uniformly to u and have norms M+o(1). Since
time-only additions have zero centered velocity difference, they satisfy

    T A_j-M^+_(l_h,b_h)A_j<=H,
    T B_j-M^-_(l_h,b_h)B_j>=-H.                         (TET3.2)

This integrated correction is the crucial use of L1-in-time smallness.
A pointwise uniform coefficient commutator is neither proved nor needed.

## TET4. One classical equation between the barriers

Perform the ordered barrier patch of TVA2/FMA on A_j,B_j, using large
receiving radius, compact phase cutoffs, small constant shifts, and
affine time corrections to pay the vanishing patch error. They become
global smooth ordered barriers, with strict gap, norms M+o(1), and the
same source bound H on a fixed desired neighborhood. All constants may
depend on j. The time-averaged endpoint functions remain fixed in this
construction.

There is a small extension of FMA4: the additive baseline is now the
DETERMINISTIC TIME-DEPENDENT density l_h(t,w)nu(dw). Its additive
independent-increment process exists by the deterministic Poisson
construction with zero symmetric drift. In moving coordinates y=x-tv
the probability convolution evolution has multiplier

    exp[-int_s^t psi_(l_h(r,.))(eta-r xi)dr].            (TET4.1)

It is positive, contractive, derivative commuting, and strongly
continuous on BUC, exactly as in FMA. Uniform stable upper bounds pay
stochastic continuity; smoothness of l_h in time is more than is needed
for these evolution properties.

Cut off only the nonlinear gap g_h=b_h-l_h below a small increment
epsilon, and smooth its positive part by p_eta as in FMA3. The actual
selector is

    k=l_h+g_h 1_(|w|>epsilon)
       {theta beta(delta_w w_j/eta)+(1-theta)beta(-delta_w w_j/eta)}.
                                                               (TET4.2)

It is between l_h and b_h exactly. Temporal derivatives of the averaged
endpoints are bounded uniformly in w at each fixed h. Thus the finite
nonlinear operator is continuous in time, globally Lipschitz after the
temporary cap, and order preserving after addition of C Id. The
convolution Picard equation and barrier comparison give a solution
between the barriers and make the cap inactive.

Phase derivatives are taken on receivers, never on the measurable
increment endpoints. The compact barrier parts and the bounded kernel
coefficients give the same (1+|v|)^(-d-sigma) tails of nonconstant jets
as FMA4. Temporal differentiation of l_h,g_h is harmless at fixed h.
Consequently the moving-coordinate BUC^k continuity, derivative induction,
and classical time equation follow exactly as in the audited FMA proof.
The exterior correcting sources vanish on the desired cylinder, so the
final source is bounded by H exactly. This proves (TET1.2).

## TET5. The reference budget survives and the scope is precise

Set a_h=rho_h*_t a. Averaging preserves l_h<=a_h<=b_h, evenness, and
the original bounds. Pointwise Jensen for the two-component vector gives

    (a_h-l_h)^2+(b_h-a_h)^2
       <=rho_h*_t [(a-l)^2+(b-a)^2].

Tonelli and (TET1.3) yield the same GLOBAL logarithmic budget D at every
averaged time. Every selector (TET4.2) consequently has remainder square
at most this quantity relative to a_h(t,w). The latter is a rank-one
Hilbert factor permitted by EDH, with norm product at most Lambda.
Its arbitrary time dependence causes no loss in the EDH constants.

EDH therefore applies uniformly to the classical approximants. Passing
their compact uniform limit gives the bounded-source estimate for u.
For sharp growing profiles, apply TPC6 at each fixed large clipping
radius and use the same equal-time scaling as FMA: the source debit
R^(alpha-sigma) becomes R^alpha after dilation, while the estimate
gains R^-gamma. The global time-section budget remains invariant under
increment dilation and unchanged under a time reparametrization.

Thus this supplies the missing classical-sequence closure for deterministic
time-dependent endpoint intervals with a uniform global square budget,
provided TPC's original-sequence premises hold. It does not assert that
a pointwise viscosity sandwich using an arbitrary measurable time
representative has those premises. Nor does it treat endpoints depending
on position or velocity. No unrestricted target conclusion is asserted.
