# Terminal spatial concentration from a ballistic phase coordinate

Date: 2026-10-26. Author: `/root/entropy_flux`.
Status: auxiliary dynamic law construction, self-checked; independent
audit pending. No PDE color or target counterexample is constructed.

This tests the exact autonomy step in ASO. For general t/x-dependent
kernels even the receiving SPATIAL law at one fixed clock can concentrate
on tiny sets. Two velocity-cone populations under the SAME kernel can
have vanishing terminal spatial overlap. This does not settle their
space-time occupation overlap, because a single terminal clock has zero
Lebesgue time measure.

## KTP1. An explicit admissible kinetic law

Use IM2/BEO's finite-shell kernels b_N(z,w), periodic in z with period
2pi, even in w, and between fixed lambda_0 and Lambda_0. Their circle
invariant probabilities mu_N and sets E_N satisfy

    H(E_N)->0, mu_N(E_N)->1,
    ||Q_s(z,.)-mu_N||_TV<=2 exp(-gamma s),           (KTP1.1)

uniformly in N and initial z, for a fixed gamma>0. Here Q is the explicit
finite-shell phase semigroup and H is normalized circle Haar measure.

Fix T>0 and a microperiod epsilon_N>0. In backward kinetic time r,
X'=-U, define the terminal ballistic coordinate

    Y_r=X_r-(T-r)U_r.

On 0<=r<T use the full original kernel

    K_N(r,x,u,u+w)
      =b_N((x-(T-r)u)/epsilon_N,(T-r)w/epsilon_N)
                                            |w|^(-1-sigma). (KTP1.2)

At r=T assign the constant baseline coefficient a_0. The kernel is
measurable, increment-even and has the SAME fixed ellipticity bounds.
It may be extended by the baseline outside the displayed time interval.

There is an explicit actual process for each finite N and epsilon_N.
If n_N is the largest finite shell frequency, then for

    |w|<r_min:=epsilon_N/(n_N T)

every shell indicator vanishes, uniformly in r,x,u. Use the additive
symmetric baseline with density a_0 1_(|w|<r_min)|w|^(-1-sigma), and
interlace finite proposed jumps outside r_min with density
Lambda_0|w|^(-1-sigma), accepting with probability b_N/Lambda_0.
The proposed rate is finite for this individual N and epsilon_N. The
transport coordinate is the integral of the resulting cadlag velocity.
This construction requires no convergence of a raw rough-process family.

## KTP2. Its terminal position phase has an exact mixing clock

For a smooth periodic phase test phi, the derivative of
phi((x-(T-r)u)/epsilon_N) from r and kinetic transport cancels exactly.
A velocity jump w changes the phase by -(T-r)w/epsilon_N. Change
variables z=-(T-r)w/epsilon_N in its full jump integral. Increment
evenness of b_N then gives the phase generator

    epsilon_N^(-sigma)(T-r)^sigma L_N phi.          (KTP2.1)

Thus Y_r/epsilon_N modulo 2pi has the original IM2 semigroup at the
deterministic clock

    A_(a,r)=epsilon_N^(-sigma)
                integral_a^r (T-s)^sigma ds,       (KTP2.2)

when launched at any clock a<T and any initial phase. The time-changed
circle martingale problem is unique by the same finite-shell additive
baseline/interlacing construction. This identifies its law, not merely
its first few moments.

Cadlag velocity paths are bounded on each finite time interval. Hence
(T-r)U_r tends to zero and Y_T=X_T. Consequently, uniformly over all
initial states and all launch times 0<=a<=T/2,

    P(X_T/epsilon_N mod2pi not in E_N)
      <=1-mu_N(E_N)
        +2 exp[-gamma epsilon_N^(-sigma)
                          (T/2)^(sigma+1)/(sigma+1)].         (KTP2.3)

Choose epsilon_N sufficiently small that the right side, denoted eta_N,
tends to zero. Bounded launch-time/velocity densities are allowed: the
estimate is uniform before integrating the initial or injection law.

If receivers are killed on leaving a fixed bounded velocity cone, the
alive terminal mass outside the same phase set is still at most eta_N.
The usual even-kernel maximal estimate makes their survival probability
at least 1-C T when the initial velocities have a fixed margin inside
that cone. For a fixed small T this is a positive structural mass.

On any fixed bounded spatial interval I,

    |{x in I:x/epsilon_N mod2pi in E_N}|
                     <=|I| H(E_N)+4pi epsilon_N ->0.         (KTP2.4)

For bounded initial positions, the alive receivers have terminal
positions in such an I. Thus their fixed-clock spatial laws have no
uniform Lebesgue absolute-continuity modulus. No bounded receiving
velocity density is used or asserted.

## KTP3. Two cones can have vanishing terminal spatial overlap

Let J_+ and J_- be disjoint bounded velocity intervals, one positive and
one negative. Give each population a fixed bounded initial density in
position and a smooth velocity density supported a fixed positive
distance from its cone boundary. Use the SAME time-dependent kernel for
both populations, as follows.

Choose a circle shift theta_N with

    mu_N(E_N-theta_N)<=H(E_N).                       (KTP3.1)

Such a shift exists because averaging the left side over theta_N gives
H(E_N). For u in J_+ use KTP1.2. For u in J_- replace its coefficient
by b_N((x-(T-r)u)/epsilon_N-theta_N,(T-r)w/epsilon_N).
Outside these cones use the constant baseline. All these pieces have
the same original ellipticity and increment evenness.

Kill each population at its first velocity exit from its own cone.
Until that exit its law agrees with the auxiliary law that uses its
chosen phase branch at every velocity. Therefore KTP2.3 applies to its
alive mass: for

    A_N={x:x/epsilon_N mod2pi in E_N},

the two killed terminal spatial measures nu_+ and nu_- obey

    nu_+(A_N^c)<=eta_N,
    nu_-(A_N)<=H(E_N)+eta_N.                         (KTP3.2)

Both total masses are at least 1-C T, uniformly in N, by the full
original even-kernel maximal estimate. Yet their maximal common
submeasure has mass

    ||nu_+ wedge nu_-||
       <=nu_+(A_N^c)+nu_-(A_N)
       <=H(E_N)+2eta_N ->0.                          (KTP3.3)

The same construction allows bounded launches throughout a fixed early
time interval, since KTP2.3 is uniform in a<=T/2; normalization of that
finite injection mass only changes fixed constants. This is a genuine
same-kernel dynamic obstruction to a generic FIXED-CLOCK spatial overlap
bound. It does not use unequal kernels for the two populations.

## KTP4. Scope for the solution-colored route

KTP pinpoints why ASO's fixed-clock density proof cannot simply discard
autonomy: a time/position-dependent coefficient can encode a phase in
the deterministic ballistic prediction of terminal position. All
microscopic jumps and full ellipticity are retained in this construction.

SRE needs overlap after integration over a physical time interval,
possibly on a complete source record. KTP3 supplies no vanishing bound
for that measure, nor does it impose the low/high initial solution-color
budgets. In particular it neither refutes SRE nor proves that every
solution-specific receiving-overlap method fails. Extending the phase
construction to a positive fraction of a time window, or proving that
the original solution energy prevents such a separation, is a concrete
next question.
