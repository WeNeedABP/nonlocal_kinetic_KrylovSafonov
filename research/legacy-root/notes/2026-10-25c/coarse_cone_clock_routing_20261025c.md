# Coarse cone transport can hide the label in the clock

Date: 2026-10-25. Author: /root/solution_overlap.
Status: complete auxiliary counterexample; independent audit requested.

This note tests a proposed finite-bin comparison, not the authoritative
nonlocal kinetic target. The comparison keeps two separated transport cones
and a common positive reset rate, but permits the conditional transport
velocity in each cone to depend on the label. That loss of the original
common microscopic kernel is substantial: even uniform BV clock-test bounds
and a common spatial lower density in a fixed clock bin do not repair it.

## CCR1. Two actual finite-switch laws

Fix T>0, q>0, and 0<r<1/2. The two modes have nominal velocities
c_+=1 and c_-=-1. Let epsilon>0 and define a Borel periodic vector field
b_epsilon as follows. In the half-open cell

    [k epsilon-epsilon/2, k epsilon+epsilon/2)

put b_epsilon(y)=-r sign(y-k epsilon), with b_epsilon(k epsilon)=0.
The left cell endpoint is assigned to this cell, so its drift is +r.
Its specified forward flow is

    Phi_h(y)=k epsilon
             +sign(y-k epsilon)(|y-k epsilon|-rh)_+.

This is a Borel semigroup, solves y'=b_epsilon(y) almost everywhere, and
reaches epsilon Z in at most

    delta_epsilon=epsilon/(2r).                         (CCR1.1)

The choice at repelling cell boundaries is explicit. We do not appeal to
uniqueness of an arbitrary discontinuous ODE.

For labels i=0,1 set theta_0=0 and theta_1=epsilon/2, and define

    a_{i,j}(t,x)=c_j+b_epsilon(x-c_j t-theta_i).

Uniform cone transversality holds:

    1-r <= a_{i,+} <= 1+r,
    -1-r <= a_{i,-} <= -1+r.                            (CCR1.2)

Use the same rate-q Poisson law for both labels. At every Poisson event,
replace the mode by a fresh independent fair choice from {+,-}; choosing the
old mode is allowed. Between events, apply the displayed flow in coordinates
y=x-c_j t-theta_i. This specifies an actual piecewise deterministic Markov
law for each label. Both laws may start from the same position and mode.
No spatial Jacobian or differentiability of a_{i,j} is assumed.

The mode-resolved measures p_{i,j}(t,dx) satisfy, in distributions,

    partial_t p_{i,j}+partial_x(a_{i,j}p_{i,j})
          =q/2 (p_{i,-j}-p_{i,j}),                     (CCR1.3)

or equivalently the left side plus q p_{i,j} equals q rho_i/2, where
rho_i=p_{i,+}+p_{i,-}. This follows directly from the pathwise chain rule
between switches and the Poisson compensator. Thus the example obeys exact
cooperative transport, rather than only a supersolution inequality.

## CCR2. Vanishing clock-position overlap

Let the time-position occupation measure be

    nu_i(A)=E_i integral_0^T 1_A(t,X_t) dt.

Its total mass is T. Define the moving grid set

    E_i={ (t,x): x-c_j t-theta_i belongs to epsilon Z
                      for at least one j in {+,-} }.

After every mode reset, and also after initialization, the current moving
grid is reached in time at most delta_epsilon. Until the next reset the
path stays on that grid. If N_T is the number of Poisson events, then

    nu_i(E_i^c) <= delta_epsilon E(N_T+1)
                =epsilon(qT+1)/(2r).                  (CCR2.1)

Same-mode grid lines from the two labels never meet. Opposite-mode lines
meet only at times satisfying

    2t belongs to epsilon(Z+1/2).

Consequently E_0 intersect E_1 lies in countably many time slices and has
zero nu_i measure, since the time marginal of nu_i is Lebesgue measure.
For any common submeasure m<=nu_0,nu_1, split its mass over E_0 and E_0^c:

    mass(m) <= nu_1(E_1^c)+nu_0(E_0^c).

The meet of the two occupation measures therefore satisfies

    mass(nu_0 wedge nu_1) <= epsilon(qT+1)/r -> 0.       (CCR2.2)

The same estimate bounds overlap after restriction to any clock bin.
The velocities remain uniformly bounded, and all paths from x_0 remain in
[x_0-(1+r)T,x_0+(1+r)T]. The vanishing overlap is not an escape to infinity.

## CCR3. A uniform BV clock-test family still holds

For any real BV function psi on [0,T], form

    M_{i,psi}(B)=E_i integral_0^T psi(t)1_B(X_t) dt.

It has a BV spatial density m_{i,psi}, with constants independent of epsilon:

    ||m_{i,psi}||_infinity
          <= (qT+1)/(1-r) ||psi||_infinity,             (CCR3.1)

    ||D_x m_{i,psi}||_TV
          <= C_r [TV(psi)+(qT+1)||psi||_infinity],     (CCR3.2)

    ||m_{i,psi}||_L1 <= T||psi||_infinity.              (CCR3.3)

Indeed, each interval of constant mode is strictly monotone in space.
It consists of at most two affine pieces: capture at speed c_j+r or c_j-r,
followed by motion at speed c_j. Every speed has absolute value at least
1-r. The change-of-variables density on a piece is

    psi(t(x))/|speed|.

Its interior variation is bounded by (1-r)^(-1) times the variation of
psi on that time piece; its two endpoint jumps cost at most
2(1-r)^(-1)||psi||_infinity. Summing over the at most 2(N_T+1) pieces,
then averaging, proves CCR3.2. Variations on disjoint time interiors sum
to at most TV(psi); endpoint values of a BV representative affect none of
the occupation measures. Each entire mode interval contributes at most
(1-r)^(-1)||psi||_infinity at a spatial point, proving CCR3.1 after averaging.
The L1 estimate is immediate, also for signed psi.

Thus a bounded operator BV(time) -> BV(position) of the precise type
appearing in PWR2.4 does not imply conditional clock affinity. This example
does not satisfy the nonlocal kinetic moment hierarchy; that hierarchy is
additional information which a positive argument could retain.

## CCR4. A common spatial lower density in a fixed clock bin

Take T=3, x_0=0, and initial mode -. Put

    J=[3/2,5/2],     I=[-1/10,1/10],     epsilon<=1/10.

Let G be the event of exactly one Poisson reset in [0,3], its time lying
in [19/20,21/20], and its new mode being +. Its probability is

    p=q exp(-3q)/20.                                  (CCR4.1)

On a mode interval, the difference from its nominal straight flight has
absolute value at most epsilon/2. Consequently on G, for t in J,

    |X_t-(t-2S)| <= epsilon.

At the left endpoint of J, X_t<=-3/10; at its right endpoint, X_t>=3/10.
Throughout J the actual speed lies in [1-r,1+r]. The monotone coarea formula
therefore gives, for every Borel B subset I,

    integral_J 1_B(X_t)dt >= |B|/(1+r) on G.

For both labels the spatial marginal of nu_i restricted to J dominates

    [p/(1+r)] 1_I(x) dx.                              (CCR4.2)

This lower density, the positive bin length, the separated cones, and the
BV constants are fixed while the joint clock-position overlap tends to
zero by CCR2.2. Within-bin clock synchronization cannot be inferred from
these data alone.

## CCR5. Exact scope for the kinetic research problem

The example rules out a proof which replaces each label's conditional
velocity in a bin by an arbitrary measurable cone-bounded field and then
uses only cooperative switching, BV clock tests, and common spatial
crossing. It does not refute a theorem for the same transport fields under
both labels, and it is not an admissible stable-jump kinetic counterexample.

In the original problem, transport is always v and the kernel is shared.
Conditional cone velocities are posterior averages under that same law;
they are not freely selectable coefficients. A useful next positive
comparison must preserve this relation, use the additional full kinetic
moment equations, or obtain clock affinity before making the coarse
two-cone reduction. No original small jumps have been deleted to draw a
conclusion about the target: the finite-switch system here is explicitly
an auxiliary comparison test.
