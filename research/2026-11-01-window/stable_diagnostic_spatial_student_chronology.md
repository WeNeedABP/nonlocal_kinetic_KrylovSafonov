# The changing spatial Student scale has an exact chronological term

Date: 2026-11-02. Author: `/root/stable_diagnostic/audit_entropy`.
Status: actual two-time observation identity and exact telescope scope;
independent audit requested. This keeps the changing background term
and identifies what is still missing from a time/amplitude rectangle.

## PSC1. The spatial-scale generator and its dissipation

Use the independent product background p_S(x)p_R(v), a fixed selected
upper-q clock with int q nu(dq)<infinity, and the actual terminal-Doob
pair. The observation parameters do not enter any physical acceptance
rule or future value. At fixed s,t, clock and other parameters, RCA's
isotropic spatial generator is

    partial_S p_S=L_S^x p_S,
    L_S^x=S Delta_x(I+S|D_x|)^(-1).

It is a genuine even Levy generator. Put

    J_S^x(U)=-DH(U)[L_S^x U]>=0.

The same common generator acts after any additional Gaussian
convolution. Rational covariance differentiation in the x factor
gives the exact derivative and mass bound

    partial_S H(U)=-J_S^x(U),
    0<=J_S^x(U)<=C_d N/S.                          (PSC1)

These statements hold on each retained clock fiber, with its own
recent mass N. No label or prior is changed while S is differentiated.

Take S(ell)=ell^beta, beta=3/2, with ell=t-s. Define the nonnegative
additional scale dissipation

    D_S(s,t)=S'(ell) E J_(S(ell))^x(U(s,t)).

Then

    0<=D_S(s,t)<=C_d beta E N_(s,t)/ell.            (PSC2)

This is a mass/ell estimate, not a uniform mass/h estimate as ell->0
with h fixed. For CNP's normalized near-log powers the same statement
has the factor p(1+K)^(p-1), bounded in their chosen capped regime.

## PSC2. Its opposite signs in the two chronological derivatives

Apply the finite-band weak proof FWC directly to the kernel with the
smooth changing scale S(t-s), on compact positive-lag strips. Its
explicit kernel derivative adds the term below; no Sobolev trace on
an arbitrary parameter graph is inferred solely from W1,1 regularity.
Let C_state denote the TSO actual terminal-Doob state terms and retain
the actual incoming-prior/heat notation of FCB. With Gaussian devices
already removed at fixed positive S by PSR, the two weak identities are

    partial_s F
       =P_R+C_state+L_v(Ubar)-B_Palm+D_S,
    partial_t F
       =T_weight-L_tilt(M0)-D_S.                   (PSC3)

The plus sign in the current derivative follows from
partial_s ell=-1 and partial_S F=-J_S. The terminal derivative has
the opposite sign. All clock/Palm averages in these expressions are
the actual ones. In particular the terminal sources remain values
projected to current s, not receiving-source measures at terminal t.

Adding the equations along a fixed lag cancels D_S EXACTLY. Thus
the same PRV/TSO/PSR assembly gives the critical physical-current
identity with coefficient one. The favorable -D_S in the terminal
equation cannot be counted again after its +D_S current counterpart
has been removed. The choice S=ell^(3/2) pays fixed-cutoff response
errors, but does not itself provide an extra negative physical term.

## PSC3. What its scale telescope actually contains

At fixed current s and epsilon<L, terminal integration of PSC3 gives

    integral_epsilon^L D_S(s,s+ell)dell
       =F(s,s+epsilon)-F(s,s+L)
          +integral_epsilon^L T_weight(s,s+ell)dell
          -integral_epsilon^L L_tilt(s,s+ell)dell.  (PSC4)

Thus the scale contribution has a true telescope only after the
actual prior/source and terminal-clock heat terms are retained.
It does not telescope by itself for variable terminal priors.

The constant-prior, no-future-clock calibration is decisive for signs:
then dF/dell=-D_S, so the integral is exactly F(S(epsilon))-F(S(L)).
The fine entropy appears with coefficient ONE. At fixed h its finite
cap makes this a finite entropy difference, but that difference may
be precisely the unknown entropy in the small-h problem.

The independent upper bound PSC2 integrates to
C N log(L/epsilon) for bounded N. It diverges as epsilon->0, so
it cannot replace the exact endpoint by a paid O(1/h) constant in
the ordered fixed-h limit. Integrating with a smooth weight w merely
gives

    integral w D_S
       =w(epsilon)F_epsilon-w(L)F_L+integral w' F
                            +integral w(T_weight-L_tilt).    (PSC5)

Any small endpoint coefficient introduced by a choice of w comes
with its actual interior and source weights; dividing to recover
the original endpoint restores the same issue. No absorption is
implied by the logarithmic mass estimate alone.

## PSC4. A genuine mass-sized amplitude-defect potential

There is a more precise useful difference identity. Fix two finite
Gaussian clock amplitudes 0<theta0<=theta1, leaving every physical
prior and the Student background the same. Write

    E(s,t)=F_theta0(s,t)-F_theta1(s,t)>=0.

PSG4 at S=ell^(3/2) and the fixed upper-q clock gives

    0<=E(s,t)<=C N_* (theta1-theta0)[1+ell/R^2]    (PSC6)

when the conditional recent masses are bounded by N_*, as for the
actual future-only source family. This is a bounded potential even
when the individual entropies grow. Subtracting the two terminal
identities and integrating gives exactly

    integral_epsilon^L (D_S^theta0-D_S^theta1)
       =E(s,s+epsilon)-E(s,s+L)
           +integral_epsilon^L (T_theta0-T_theta1)
           -integral_epsilon^L (L_tilt^theta0-L_tilt^theta1). (PSC7)

TSO13--14 imply

    T_theta0-T_theta1=-E/h+O(1/h)

after the actual mass bounds, uniformly in positive observation
parameters. Hence the ENDPOINT and terminal-source portions of
PSC7 are paid by mass and a finite interval length divided by h.

The signed tilted-heat difference in PSC7 is still present. No
monotonicity of a common relative heat LOSS under additional heat
is asserted, and no comparison of the two spatial currents follows
from the bound on E. Subtracting the current equations produces
the corresponding actual current difference and current heat/Palm
terms; it does not turn either one into zero.

PSC7 therefore supplies an exact mass-sized amplitude-defect
potential, with its remaining directional heat term displayed. A
complete rectangle must use that term and its current-side partner
in a genuine signed telescope or coercive estimate. The present
calculation does not establish such a rectangle or a strict current
coefficient. It explains precisely why changing S can be paid at
finite logarithmic scales while its unrestricted endpoint still
returns the original entropy with coefficient one.

## PSC5. A finite-cap check that the remaining heat loss has no monotone sign

For an auxiliary scalar observation, let

    mu=(delta_(-a)+delta_a)/2, nu=delta_a, a>0,
    F(t)=H_psi(mu*G_t,nu*G_t), t>=0.

The latent cap is two. Write B for the equally likely sign and
p_t(Y)=P(B=+|Y), Y=Ba+sqrt(t)Z. Then r_t(Y)=2p_t(Y), and

    F(0)=psi(2)/2,   lim_(t->infinity)F(t)=psi(1)<psi(2)/2.

The large-time limit follows after rescaling Y by sqrt(t), with the
bounded ratio providing domination. Since psi is log3-Lipschitz
on [0,2], conditional Jensen and the Bayes sign classifier give

    0<=F(0)-F(t)
       <=4 log3 E min(p_t(Y),1-p_t(Y))
       =4 log3 Phi(-a/sqrt(t))=O(exp(-c/t)).

Thus F'_+(0)=0 although F strictly decreases at some positive time.
It cannot be convex. Equivalently the relative heat losses
L_q(t)=F(t)-F(t+q) cannot all be nonincreasing in the preliminary
heat time t. More concretely, choose u>0 with F'(u)<0. For sufficiently
small q, L_q(u)>=c_u q whereas L_q(0)=O(exp(-c/q)).

This is a capped common-Gaussian static calibration, not an actual
kinetic cohort or a pair with a prescribed positive Student base.
It verifies that the signed tilted-heat difference left in PSC7
cannot be assigned a favorable sign merely because the two Gaussian
observations are ordered and commute.

The nonmonotonicity also occurs with a positive Student background.
Let F_S(t) denote the same scalar experiment with an additional
independent p_S observation. For every fixed t>=0,

    F_S(t)->F(t) as S->0,

by the common-channel approximate-identity argument and cap two.
Choose fixed q,u exhibiting the strict inequality L_q(u)>L_q(0)
above. Convergence at the four times 0,q,u,u+q preserves that strict
inequality for every sufficiently small S>0. For any prescribed
positive Student scale S_*, a simultaneous rescaling of the atom
separation and the Gaussian times realizes one of these examples,
since F_(S_*,a)(t)=F_(S_*/a,1)(t/a^2).

Add an independent common velocity prior and the unchanged p_R
velocity observation. For Gaussian heat in the spatial coordinate,
the velocity factor integrates out, giving precisely the independent
product-Student class. This extension disproves a blanket relative-
heat-loss monotonicity assertion even in that observation class.
It remains a static calibration; it does not identify this pair with
the particular tilted heat faces of an actual kinetic cohort.
