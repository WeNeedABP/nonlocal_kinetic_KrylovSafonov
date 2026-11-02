# Hinge entropy primitives have a BV lift through the inverse chart

Date: 2026-11-02. Author: /root/rank_source.
Status: auxiliary candidate; independent reconstruction requested.
The entropy source is absolutely continuous in time with bounded
conditional density. The argument retains the unresolved receiving
velocity trace.

## HBC1. Precise inputs

Use CPP/MCC's actual finite-global-second-moment law and WHOLE ordinary
graph. In addition, assume V is L2-continuous at deterministic times;
this holds for the bounded-jump stable auxiliary laws with bounded
bracket density. Let c be fixed. Choose a smooth convex function eta
satisfying, for some finite a_eta,

    0<=eta'<=1,
    r_+ <=eta(r)<=r_++a_eta.                         (HBC1)

For example, convolve r_+ with an even compactly supported probability
density. Assume the actual jump generator source obeys

    0<=L eta(V_t-c)<=C_eta

in its predictable compensation sense. A bounded second derivative
and a uniformly bounded jump bracket density pay this assumption.

Let w=u-c, and define the cumulative entropy and source by

    C(t,m)=E[eta(V_t-c) 1_(R_t<=m)],
    s_eta(t,m)=E[L eta(V_t-c) | t,R_t=m],
    G(t,m)=integral_0^m s_eta(t,r)dr.

Then 0<=G<=C_eta and G(t,.) is uniformly Lipschitz. The actual observed
entropy balance described in HBC6 gives a positive Radon current j with

    D_t C=G ell-j,
    D_m C=eta(w) ell,
    0<=j<=Pi.                                      (HBC2)

These are aggregate entropy-potential statements. No BV assumption on
an individual actual rank is used.

Use the Galilean saddle potential H^c=H-c t m. It has the same Pi and Z,
and mixed derivative w. Directly mollify H^c and C with the SAME positive
two-dimensional mollifier. Write pi_e,q_e,w_e for the derivatives of
H^c_e, and

    C_e=rho_e*C,
    b_e=(C_e)_m=rho_e*eta(w),
    (C_e)_t=G_e-j_e.

The chart is

    S^c_e=(t-(H^c_e)_t,m+(H^c_e)_m),
    z_e=(S^c_e)^(-1),
    Dz_e=[[alpha_e,beta_e],[-beta_e,delta_e]],
    J_e=det Dz_e=1/D_e,
    D_e=(1+pi_e)(1+q_e)+w_e^2.

Take any common chart Y and its limit z as in MCC.

## HBC2. Uniform continuity of the entropy primitive

The function C has a continuous representative on the buffered
time--mass strip, including exceptional deterministic times at which
the whole graph may fail. For fixed t, Cauchy--Schwarz and uniformity
of R_t give

    |C(t,m)-C(t,n)|
       <=[E eta(V_t-c)^2]^(1/2) |m-n|^(1/2).

The square moment is uniformly bounded. For fixed m, L2 continuity of
V and pathwise continuity of R imply continuity in t of the defining
expectation; the event R_t=m has probability zero. The displayed
uniform mass modulus upgrades this to joint continuity on compact
sets. The actual expectation supplies this representative even at
exceptional nongraph times. The identity D_m C=eta(w) ell in HBC2
only concerns ordinary spacetime points.

Consequently

    C_e(z_e(.)) -> C(z(.)) locally uniformly on Y.    (HBC3)

This fixes the completed-chart entropy primitive uniquely; no value
of the ordinary Borel field u on a singular pressure carrier is chosen.

## HBC3. The positive hinge compensation

Jensen and HBC1 give

    b_e>=eta(w_e)>=(w_e)_+,
    0<=j_e<=pi_e.

Differentiating the smooth composition gives

    partial_a(C_e circ z_e)
       =G_e alpha_e-b_e beta_e-j_e alpha_e,

    partial_b(C_e circ z_e)
       =G_e beta_e
          +[b_e(1+pi_e)-j_e w_e]/D_e.              (HBC4)

The last numerator is NONNEGATIVE. If w_e>=0, it is at least
w_e(1+pi_e)-pi_e w_e=w_e; if w_e<0, both terms in
b_e(1+pi_e)-j_e w_e are nonnegative. This sign retains the correlation
between the two transformed terms. Estimating pi_e beta_e alone would
lose it.

For the other derivative,

    j_e alpha_e=j_e/D_e+j_e q_e/D_e,
    0<=j_e/D_e<=pi_e/D_e=delta_e-J_e<=1.

On compact chart sets the second contribution has L1 norm at most
the base integral of pi_e q_e, which tends to zero by CPP. Also

    integral |b_e beta_e|dy
       =integral |b_e w_e|dt dm

on the corresponding preimage, and this is uniformly bounded by
the local L2 bounds for b_e and w_e. The source term is bounded.
Thus the a-derivatives have a uniform local L1 bound.

Write T_e for the nonnegative second term in the b-derivative in
HBC4. For a nonnegative compact chart cutoff chi,

    integral chi T_e
      =-integral (C_e circ z_e) partial_b chi
                         -integral chi G_e beta_e.

Uniform boundedness of C_e, G_e and Dz_e bounds the right-hand side.
This gives a local total-variation bound for the b-derivatives. With
HBC3 it proves

    C circ z belongs to BV_loc(Y).                  (HBC5)

This is a BV conclusion, not an unjustified global Lipschitz claim.

## HBC4. Exact paid derivative in the first chart direction

After extraction, the bounded densities

    ell_e=j_e/D_e

converge weak-* to ell_eta, with

    0<=ell_eta<=delta-J.                             (HBC6)

The term j_e q_e/D_e vanishes in L1. Strong L2 convergence of
b_e to eta(w) and of w_e to w, together with MCC's ordinary-mass
pushforward, gives

    b_e beta_e dy -> eta(w(z)) w(z) J dy.            (HBC7)

The density on the right is bounded: on {J>0},
J<=1/(1+w(z)^2), while eta(w)<=w_++a_eta; it vanishes on {J=0}.

The source term has the precise limit

    G_e alpha_e dy -> G(z) alpha dy.                (HBC8)

Here is the point that makes G(z) legitimate on the Z lift. Split
alpha_e=J_e+q_e/D_e. The first term follows from strong L1 convergence
of G_e and MCC7. For the second, on each buffered base mass strip
the m-integral of q_e(t,m) is bounded uniformly in t and e, because
the endpoints of Q are uniformly bounded there. Approximate
G in L1(time; C(mass)) by continuous functions, using its uniform
Lipschitz modulus in m. The error paired against q_e is bounded by
that L1(C) error times the uniform slice-mass bound. Continuous
approximations pass through z_e uniformly. This proves HBC8 and
identifies the limit with the actual continuous-in-m representative
G(t,m), for almost every relevant t. No continuity of the kernel
in physical variables is assumed.

Therefore the first distributional derivative is the bounded density

    partial_a(C circ z)
      =G(z) alpha-eta(w(z)) w(z)J-ell_eta.           (HBC9)

Together with HBC3 this identifies ell_eta uniquely; different
subsequences cannot choose a different pressure-entropy lift in this
chart. No receiving-velocity substitution has been made.

Similarly G_e beta_e dy ->G(z) beta dy. The positive measures T_e
have a locally finite limit nu_eta, and

    D_b(C circ z)=G(z) beta dy+nu_eta,
    nu_eta>=0.                                     (HBC10)

The positive measure nu_eta may contain a singular part. Its removal
or identification is not proved by the ordinary-source calculation.

## HBC5. Why this still does not close the source contradiction

The chart now carries a genuine continuous BV entropy primitive. Its
first-direction derivative is bounded and explicit, and the remaining
direction has a positive measure after subtraction of a bounded source
term. These facts use the hinge sign and the full CPP product limit.

They do not say ell_eta=eta'(w)(delta-J). In a free smooth/Cantor
calibration the pressure entropy flux is a secant between crossing
velocities and need not equal a derivative at the ordinary graph
velocity. Nor has nu_eta been proved absolutely continuous or supported
only on a particular collapsed set.

The next action is to exploit the entire family of hinge centers and
the bounded, absolutely continuous actual source while respecting
these distinct traces. A single fixed hinge BV lift does not establish
renormalization of u, energy conservation, or the target estimate.

## HBC6. Aggregate current input from actual spatial observation

For completeness, the input HBC2 has the following direct construction.
Physically observe X+epsilon N as in CPP, leaving V unchanged. Let
C^obs_epsilon be the cumulative conditional eta(V-c) in its uniform
rank variable, and G^obs_epsilon the cumulative conditional actual
generator source. The actual entropy balance and the smooth quantile
change give

    D_t C^obs_epsilon
       =G^obs_epsilon-j^obs_epsilon,

    j^obs_epsilon
       =rho_epsilon Cov(eta(V-c),V | observed position)
                                      evaluated at Q_epsilon.

For two independent draws from that conditional velocity law,

    0<=[eta(v-c)-eta(v'-c)](v-v')<=(v-v')^2.

The standard two-copy covariance formula therefore gives
0<=j^obs_epsilon<=pi^obs_epsilon. CPP's coupled-uniform-rank
conditional-expectation operator gives strong convergence of the
cumulative entropy and source. MAP/WCP gives weak convergence of
pi^obs_epsilon to Pi. The distributional identity uniquely determines
the limiting j, and the domination passes to give 0<=j<=Pi. The mass
derivative converges to eta(w) under the whole graph. This proves
HBC2 without restricting the original martingale law to a subpopulation.
