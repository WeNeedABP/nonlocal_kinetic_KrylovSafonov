# Uniform large-parameter quadratic clocks at every stable order

Date: 2026-10-28. Author: /root/general_closure.
Independent algebra and confinement reconstruction: /root and
/root/conditional_rank. Separate audit requested.
Range: 0<sigma<2, every velocity dimension d.

This pays the large-parameter alternative left open by SDF5 in
conditional_rank_subcritical_smooth_drift_fourier.md. The all-order
extension uses DMT's exact transformed truncation drift in
coupling_smooth_velocity_coordinate_maximal.md. Together with the
bounded-parameter alternatives, it supplies a uniform-parameter Fourier
mechanism for the QPH coefficient class. The
unrestricted measurable-kernel problem is not asserted here.

## QLP1. Exact coefficient class and normalization

Use the QPH raw original laws, with original velocity V having zero
symmetric-truncation drift, no continuous martingale part, and X'=V.
Their increment kernel is

    kappa_n(Y_n,V_1+a_n+q_n t,V_perp,w),
    Y_n=X_1+a_n t+(q_n/2)t^2,

with arbitrary Borel dependence on the displayed variables and the
original even stable bounds. The harmless a_n shift in the second
argument can be absorbed into kappa_n. Thus this is the accelerated
autonomous class kappa(Y,V+q_n t e_1,w), and contains historical QPH
as the case independent of its longitudinal accelerated velocity.
There is NO separate physical-time or original-V_1 argument. The raw
finite interlacing regularizations and the removed fixed finite
channel retain this form. The extension of the original-classical
realization is specified in QPU2 of quadratic_phase_uniform_exact_holder.md.

Suppose

    L_n=|a_n|+|q_n| -> infinity,
    c_n=a_n/L_n -> c,   d_n=q_n/L_n -> d,
    |c|+|d|=1.

Pass to a subsequence for these two limits. Write

    phi_n(t)=c_n t+(d_n/2)t^2,
    b_n(t)=c_n+d_n t,
    phi(t)=c t+(d/2)t^2,  b(t)=c+d t.

Because b is not identically zero, choose a positive interior physical
time interval J on which b has one sign epsilon in {+1,-1} and

    0<m<=epsilon b(t)<=M<infinity.

Shrink J with buffers if necessary. The same bounds, with slightly
weaker constants, hold for b_n on J for all large n. This single
normalization covers q_n of either sign, a_n/q_n tending to infinity,
q_n bounded while |a_n| tends to infinity, and q_n tending to infinity
with any relative affine slope. No division by q_n or d_n is used.

## QLP2. A global signed velocity map and the exact closed clock

Choose one global smooth diffeomorphism h:R->R, increasing if epsilon=+1
and decreasing if epsilon=-1, with |h'| bounded above and below by
positive constants. Require h(s)=s^2/2 on a fixed signed interval
containing all b_n(J) with a positive margin. Such an h is obtained by
continuing its derivative smoothly to nonzero constants of the same
sign outside a slightly larger signed interval.

Define

    theta_n=Y_n/L_n=phi_n(t)+X_1/L_n,
    y_n=epsilon theta_n,
    s_n=V_1/L_n+b_n(t),
    E_1^n=L_n h(s_n)-L_n c_n^2/2-d_n Y_n,
    E_perp^n=V_perp.

On the retained quadratic branch,

    E_1^n=b_n(t)V_1+V_1^2/(2L_n)-d_n X_1,       (QLP2.1)
    s_n^2=c_n^2+2d_n theta_n+2E_1^n/L_n.        (QLP2.2)

Choose a fixed compact y interval inside epsilon phi(J), and kill E^n
on first exit from a fixed ball D in E-space. For any fixed such ball,
the inverse relation in (QLP2.2) lies in the chosen signed branch for
all sufficiently large n, uniformly over the retained y interval.
In particular

    s_n=epsilon sqrt(c_n^2+2d_n epsilon y_n+2E_1^n/L_n),
    dy_n/dt=epsilon s_n=|s_n|,

and the clock speed is bounded above and below uniformly.

The ordinary time/drift terms cancel exactly. At subcritical order
this can first be read as the pathwise finite-variation calculation
ds_n/dt=d_n between the pure jumps, Y_n'=L_n s_n, and

    dE_1^n/dt=L_n h'(s_n)d_n-d_n L_n s_n=0

while alive. At every order the precise semimartingale payment is
given below; no jump-compensation drift is discarded. A velocity jump w induces

    z_1=L_n[h(s_n+w_1/L_n)-h(s_n)],
    z_perp=w_perp.                                  (QLP2.3)

This is a GLOBAL diffeomorphism of the jump marks, with global
biLipschitz and Jacobian bounds independent of n. Hence the transformed
clock-time kernel is stable-comparable, uniformly in n. It need not
be increment-even.

For the all-order drift calculation use the accelerated W coordinate
and clock y. Its original clock-time jump kernel remains even, with
the uniformly bounded multiplier 1/|s_n|. Its deterministic drift is
L_n d_n epsilon/s_n. The time-dependent velocity diffeomorphism is

    Phi_y(W,V_perp)
      =(L_n h(W/L_n)-L_n c_n^2/2-d_n L_n epsilon y, V_perp).

Its first component has derivative h'(s_n)=s_n while alive, so
partial_y Phi+D Phi*(L_n d_n epsilon/s_n,0)=0 exactly. Its global second
velocity derivative has norm at most C/L_n, and its derivative
singular values have uniform positive upper and lower bounds. DMT
therefore identifies the ACTUAL drift for truncation z 1_(|z|<=r) as

    b_r^n=PV integral F_n(w) 1_(|F_n(w)|<=r)
           kappa_n(L_n epsilon y,L_n s_n,E_perp,w)/|s_n| dw,
    |b_r^n|<=C L_n^-1 r^(2-sigma),                    (QLP2.4)

where F_n is the complete map in (QLP2.3). DMT's symmetric membership
mismatch estimate proves this for every 0<sigma<2, including sigma=1
without a large-jump first moment. It yields the uniform small-scale
maximal estimate required by the receiver/Fourier proof. For sigma<1
the equivalent uncompensated pure-jump description agrees with the
finite-variation calculation above.

Most importantly, the full transformed receiver law is closed in
(y,E). The departure s is determined by y,E via (QLP2.2), the original
phase argument is Y_n=L_n epsilon y, the accelerated longitudinal
velocity is W=L_n s_n, the transverse velocity is E_perp, and
(QLP2.3) determines the entire receiver map and its Jacobian from
these quantities. The original kernel contains no hidden original-V_1
or physical-time argument. This proves closure BEFORE taking a
limit, including jumps that cause killing.

The Markov assertion has an actual construction payment, stronger than
closure of a formal generator. In the accelerated variables

    W=V_1+a_n+q_n t,

the raw state (Y_n,W,V_perp) is an autonomous strong Markov family:
Y_n'=W, W has deterministic drift q_n and the original velocity jumps,
and the coefficient is kappa_n(Y_n,W,V_perp,w). Its additive stable
baseline and finite accepted residual interlacing are exactly those
of the raw QPH construction. On the retained signed branch, the
positive additive-functional time change y=epsilon Y_n/L_n gives an
inhomogeneous Markov (W,V_perp) family on the y-planes. The map from
(y,W,V_perp) to (y,E) is globally invertible in W by the chosen h.
The standard strong-Markov time change and this invertible coordinate
change therefore give the consistent killed E family required by DMT4.
No uniqueness claim for an independently introduced rough transformed
SDE, and no Markovian-projection inference from a closed generator,
is needed.

The global monotone h is essential. The unrestricted quadratic map
would have a second receiver branch. With the chosen h, the inverse
of the retained E interval is exactly the intended signed s interval;
jumps to its other side are killed and cannot re-enter through a
spurious square-root branch.

## QLP3. Renormalized arrival coordinates retain nondegenerate transport

Let T_n be the inverse of phi_n on J, with the selected signed branch.
This is well defined even if d_n=0. Set

    U_1^n=L_n[t-T_n(theta_n)],
    U_perp^n=X_perp.

For theta in the retained interval put

    A_n(theta)=c_n^2+2d_n theta,
    B_n(theta,E_1)=A_n(theta)+2E_1/L_n.

Both A_n and B_n are uniformly bounded above and below by positive
constants on the retained domain. Since T_n'(theta)=1/b_n(T_n(theta))
and b_n(T_n(theta))=epsilon sqrt(A_n(theta)), the additive clock
transport is EXACTLY

    dU_1^n/dy
       =G_(n,1)(y,E)
       =L_n[B_n(epsilon y,E_1)^(-1/2)
                                  -A_n(epsilon y)^(-1/2)],
    dU_perp^n/dy
       =G_(n,perp)(y,E)=E_perp B_n(epsilon y,E_1)^(-1/2).
                                                        (QLP3.1)

The orientation epsilon cancels from the first expression. It is
important to subtract T_n: without this subtraction the arrival-time
transport derivative in E would vanish as L_n tends to infinity.

The first expression is uniformly bounded on each fixed retained E
ball by the mean-value theorem. Its first E derivative is

    partial_(E_1)G_(n,1)=-B_n^(-3/2).

For j>=2,

    partial_(E_j)G_(n,j)=B_n^(-1/2),
    partial_(E_1)G_(n,j)=-(E_j/L_n)B_n^(-3/2),

and the other transverse derivatives are zero. Thus

    det D_E G_n=-B_n^(-(d+2)/2).                    (QLP3.2)

The derivative matrices and their inverses are uniformly bounded on
the fixed E ball; in particular |D_EG_n^T xi|>=c|xi|. Second E
derivatives and the clock-time Lipschitz norm of D_EG_n are uniformly
bounded, since |d_n|<=1 and A_n,B_n stay away from zero. The factors
L_n in G_(n,1) cancel before these estimates; no coefficient derivative
or large uncontrolled time derivative remains.

DMT4, with the time-dependent phase calculation in SDF2, therefore
gives, for the exact killed raw family, uniform high
frequency decay

    sup_e ||R_n^xi(y_0,y)(e,.)||_TV
       <=C exp[-c(y-y_0)|xi|^(sigma/(1+sigma))]     (QLP3.3)

on positive clock intervals. All parameters in this bound are uniform
as L_n tends to infinity. It applies to every initial tagged mixture,
retaining its initial arrival-coordinate phase factor.

## QLP4. Fixed E-confinement pays the physical compactness interface

Fixed E-confinement alone is not initially a bound on V, because E
contains X. The renormalized arrival coordinate supplies that bound.
At a deterministic physical restart time t_0, restrict both initial
tags to the same small phase box, with boundary of zero limiting mass,
as in ASC/XIH. Their initial clock values satisfy

    y_0^n=epsilon[phi_n(t_0)+X_1(t_0)/L_n]
                             =epsilon phi_n(t_0)+O(L_n^-1),
    U_1^n(t_0)=L_n[t_0-T_n(phi_n(t_0)+X_1(t_0)/L_n)],

so U_1^n(t_0) is uniformly bounded. The clock start can depend on the
initial state. Conditional on that state, the same closed Markov E
kernel applies; a subsequent fixed clock plane has elapsed time bounded
below uniformly. Integrating (QLP3.3) over these slightly varying start
times is legitimate. No future survival conditioning is introduced.

While E^n stays in D, G_(n,1) is uniformly bounded, so U_1^n remains
uniformly bounded on the fixed clock interval. Write theta=epsilon y,
s_0=b_n(T_n(theta)), and U=U_1^n at arrival. Then

    t=T_n(theta)+U/L_n,
    X_1=L_n[theta-phi_n(t)]
                       =-s_0 U-d_n U^2/(2L_n),
    V_1=L_n(s_n-s_0)-d_n U
                       =2E_1^n/(s_n+s_0)-d_n U.    (QLP4.1)

The denominator is bounded away from zero on the signed branch.
Hence both X_1 and V_1 are uniformly bounded along confined paths.
The transverse velocities are E_perp and the transverse position
increments are bounded by (QLP3.1). Arrival times stay O(L_n^-1) from
T_n(theta), hence inside the chosen physical time buffers. No extra
phase killing or unproved remote-arrival exclusion is needed.

## QLP5. The actual limiting marginal and tag contradiction

Retain the same actual tagged path limit Q produced by the original
classical realization and marked-channel removal. On the buffered
physical interval J, the transformed physical paths converge in J1 to

    E_1(t)=b(t)V_1(t)-dX_1(t),
    E_perp(t)=V_perp(t).                              (QLP5.1)

For bounded convergent paths this follows directly from (QLP2.1);
the signed s branch stays in the quadratic region for all large n.
The limiting clock y=epsilon phi(t) is deterministic and strictly
increasing. The arrival-coordinate limit is

    U_1(t)=-X_1(t)/b(t),
    U_perp(t)=X_perp(t).                              (QLP5.2)

To pass killing, choose a generic radius for D, outside the null set
of radii at which the running maximum of the distance of E from the
chosen center has an atom, for almost every retained clock plane.
Fubini permits one radius for both tags. The actual limiting velocity
has no jump at any deterministic physical time. On strict surviving
prefixes, J1 convergence gives survival and convergence of arrivals.
Conversely, prelimit survival supplies the uniform bounds (QLP4.1),
so its arrival time tends to the deterministic limiting arrival time;
a limit path which strictly exceeded the chosen radius at an earlier
time would force prelimit exit. The excluded equality of the running
maximum with the radius is exactly the remaining boundary case.

Thus, for almost every clock plane, the prelimit killed U measures
converge to the SPECIFIC confined marginal of Q in (QLP5.2). Uniform
Fourier decay (QLP3.3) passes to that marginal and gives a smooth
spatial density for each initial tag after the invertible linear
spatial change in (QLP5.2). No Markov property of Q is claimed.

Both tag branches have full support on the same nonempty open spatial
ball while confined. This uses the original actual velocity tube
lemma, after the same known-time phase-box restart: choose a short
buffered interval and velocity curves with a strict E-domain margin,
then vary their integrated spatial endpoint in a small ball. The map
(X,V)->(U,E) at fixed time is invertible, with b(t) bounded away from
zero. The original tube constants apply to Q itself; transformed
Markov uniqueness is not used in this support step.

LSP's binary spatial label still separates the two confined marginals
for almost every physical time, hence for almost every clock plane.
But two smooth nonnegative densities with full support in the same
open ball have open dense positivity sets there, which intersect in
an open set. They cannot be mutually singular. This is the same final
contradiction as ASC, now with the full large-parameter quadratic
alternative paid.

## QLP6. Result and precise scope

The bounded-(a,q) alternative is paid by the smooth positive-clock
argument (in all dimensions using its vector arrival transport), with
DMT retaining the transformed truncation drift at every order.
Every unbounded (a,q) sequence is covered by QLP1--5. Consequently the
QPH compactness contradiction has no unhandled rescaled-parameter
alternative for the coefficient class

    kappa(x_1+a t+(q/2)t^2, v+q t e_1, w).

All original class-preserving extensions, raw realizations, finite
marked-channel removals and the exact classical-to-LSP interface must
remain those of the saved QPH/ASC proofs, with the autonomous
accelerated-velocity extension explicitly paid in QPU2. This note supplies the new
large-parameter Fourier, confinement and limit arguments; it does
not replace those interfaces by a weak-solution approximation.

In particular a separate physical-time or ORIGINAL longitudinal-velocity
argument in kappa is NOT allowed. Either would remain hidden in the
transformed receiver kernel and destroy the asserted Markov closure.
The complete accelerated velocity is allowed because it is determined
by the retained clock and transformed velocity.
The general arbitrary-(t,x,v) target remains unresolved.
