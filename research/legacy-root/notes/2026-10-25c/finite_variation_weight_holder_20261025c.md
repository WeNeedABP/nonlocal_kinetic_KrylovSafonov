# Invariant weights with finitely many time switches: a uniform variation budget

Date: 2026-10-25. Author: `/root/radial_physical_entropy`.
Status: complete proper-subclass candidate; independent review requested.

The useful extension beyond TRW is that the Holder constant below depends
on total variation, not on the number of switches, their separation, or
the largest derivative on an individual time interval. The full target
still has no assumed invariant weight and remains unresolved.

## FVW1. Additional hypothesis and conclusion

Use the exact target and sigma=2s. As in TRW1, assume global phase-space
extensions of K and q with

    lambda nu<=K<=Lambda nu, K increment-even, 1<=q<=kappa,
    integral q(t,x,v)L_(t,x)phi(v)dv=0
                   for every compact smooth phi, a.e. (t,x). (FVW1.1)

Fix a finite partition 0=t_0<t_1<...<t_N=1. On each open interval
I_j=(t_(j-1),t_j), assume B_j=Tq is essentially bounded. The one-sided
traces of q at t_j are defined along free transport, as in TRW3; after
returning to physical variables define

    b_j=||B_j||_(L-infinity(I_j x R_x^d x R_v^d)),
    J_j=||q(t_j+)-q(t_j-)||_(L-infinity_(x,v)),
    V_q=sum_j b_j |I_j|+sum_(j=1)^(N-1) J_j<=M.        (FVW1.2)

Then the exact target-shaped interior Holder estimate holds with constants
depending only on d,s,lambda,Lambda,kappa,M. In particular they are uniform
in N and in the positive lengths |I_j|.

This statement permits actual jumps in q. It does not assert a theorem for
an arbitrary BV weight with a singular-continuous derivative, or for a
weight whose total variation is infinite. For example, one may use

    q(t,x,v)=q_j(x-tv,v), t in I_j,

with arbitrary measurable q_j in [1,kappa] and the displayed jump budget,
provided the fiberwise invariance in FVW1.1 holds. A family of examples is
L=q^(-1)L_0 with any globally balanced, increment-even stable L_0, including
the genuinely radius-dependent kernels of BSC. This is not a new assertion
about the already established arbitrary scalar/angular target subclass.

## FVW2. Regularized comparison and the global energy budget

Let G be a compact classical nonnegative truncation as in TRW3 and H0>=0
its L2 source bound. On each I_j solve, for epsilon>0 and first in B_n in
velocity with zero exterior values,

    q T F_epsilon=q L F_epsilon+qH0
                         +epsilon div_x(q grad_x F_epsilon),
    F_epsilon(a)=G(a).                                  (FVW2.1)

Use the TRW3 variational construction on each interval and concatenate
the UNWEIGHTED solution continuously in L2 at each partition time.
Here is the trace justification at the regularized level. In free-flow
coordinates the solution lies in L2_t V, its weighted derivative lies
in L2_t V', and the positive mass Q(t) is Lipschitz on H. The audited TRW
mass chain gives continuity of the weighted squared norm. Its equation
gives weak H continuity of Qu, hence of u because Q and Q^(-1) are
operator-norm continuous on that interval. These two facts imply strong
H continuity up to each endpoint. The terminal u is therefore legitimate
initial data for the next interval. A jump of Q does not introduce a jump
of u in this construction.

On an interval, E(t)=integral q F_epsilon^2 satisfies the same estimate as
TRW3, with its lower-order coefficient b_j. At a switch,

    E(t_j+)<=E(t_j-)+J_j ||F_epsilon(t_j)||_2^2
             <=(1+J_j)E(t_j-)<=exp(J_j)E(t_j-).          (FVW2.2)

Applying the elementary integrating-factor energy estimate on each
interval and multiplying the switch factors gives

    sup_t||F_epsilon(t)||_2^2
       +||F_epsilon||_(L2 H_v^s)^2
       +epsilon||grad_x F_epsilon||_2^2
       <=C exp(CM)[||G(a)||_2^2+||H0||_2^2] =: C_M A.   (FVW2.3)

The harmless contribution from the finite total time is in C. No factor
depending on N is inserted: the interval Gronwall exponents add and
product_j(1+J_j)<=exp(sum_j J_j). The same energy calculation applied
to a positive part proves F_epsilon>=0 on each interval and across the
continuous unweighted matching.

## FVW3. Comparing the classical truncation before the limit

Let W=G-F_epsilon. The regularized inequality and positive-part test are
those of TRW4 on each interval. The forcing is
-epsilon div_x(q grad_x G), so Young's inequality yields its total cost
C epsilon||grad_xG||_2^2. At a switch W is continuous as an unweighted
L2 function; its weighted positive-part energy changes by at most the
factor 1+J_j in FVW2.2. Since W(a)=0, the interval estimates concatenate to

    sup_t||(G-F_epsilon)_+(t)||_2^2
           <=C_M epsilon||grad_xG||_2^2.                (FVW3.1)

The gradient on the right is finite for each compact classical truncation;
it need not have a bound in terms of the target norms. Passing first in
the bounded-velocity construction and then epsilon->0 supplies a
nonnegative F>=G with the uniform velocity energy FVW2.3.

## FVW4. The weighted equation has a controlled time-measure source

At the regularized level put g_epsilon=qF_epsilon. Its equation on the
whole time interval is

    T g_epsilon=q L F_epsilon+qH0
          +epsilon div_x(q grad_xF_epsilon)+mu_epsilon,

where the finite Hilbert-valued time measure is

    mu_epsilon=sum_j 1_(I_j) B_j F_epsilon dt
           +sum_(j=1)^(N-1)
                [q(t_j+)-q(t_j-)]F_epsilon(t_j) delta_(t_j).

The continuous unweighted matching supplies the displayed atoms exactly.
Its total variation with values in L2_(x,v) satisfies

    ||mu_epsilon||_M
       <=[sum_j b_j|I_j|+sum_j J_j]
                                sup_t||F_epsilon(t)||_2
       <=M sqrt(C_M A).                                (FVW4.1)

The pointwise weighted sector bound gives
||q L F_epsilon||_(L2 H_v^(-s))<=C||F_epsilon||_(L2 H_v^s).
Remove the velocity boundary and the x viscosity as in TRW4. The viscosity
tends to zero in distributions by its energy factor. Bounded Hilbert-valued
measures have weak-* compactness as the dual of continuous Hilbert-valued
time tests; their variation bound is lower semicontinuous. A subsequence
therefore gives

    g=qF,
    Tg=H dt+mu,
    H=qLF+qH0 in L2_(t,x)H_v^(-s),
    ||mu||_M<=M sqrt(C_M A).                            (FVW4.2)

This passage only needs the bounded measure mu. It does not identify its
atomic coefficients with a product evaluated at a newly chosen weak trace
of F. Thus no unjustified strong trace passage through the viscosity limit
is hidden in the argument. Endpoint L2 traces of g are obtained as in TRW4,
or by testing the measure equation against compact smooth phase functions;
their norms have the same uniform energy bound. The endpoint time a,b may
be chosen among partition times, using the relevant one-sided trace.

## FVW5. Integrability, iteration, and scaling

Apply the measure-source positive-envelope theorem MPG to f=F and g=qF.
Every one of its hypotheses is supplied by FVW2--4; in particular F<=qF
and g is in L-infinity_t L2. Its homogeneous norm obeys N<=C_M sqrt(A).
Hence for a structural p>2 and every fixed finite R,

    ||G||_(Lp((a,b)xR_x^dxB_R))^2<=C_(M,R) A.            (FVW5.1)

For G=(u+phi-1)_+, H0=C delta^(-2)1_(G>0), this is the local estimate
needed in BAH4's numerical iteration. The outgoing corrected barrier and
the subsequent propagation/oscillation proof use no time derivative of q,
so the already audited BAH continuation applies. Comparison was established
before removing viscosity, as required for a rough moving weight.

Under a kinetic rescaling of factor r, the continuous derivative is
B_r=r^sigma B and physical time has differential dt=r^sigma dt'. Thus
its integrated budget over a rescaled interval is exactly the budget over
the corresponding original interval. The jump norms are unchanged.
Restriction to a smaller original interval can only reduce the budget.
The partition remains finite and deterministic in physical time. Thus
the class and M are preserved by the local scalings and compact-cylinder
cover used for the exact target interface. No lower bound on partition
lengths is needed in the global MPG step. Essential norms and Euclidean
Holder conversion are those of BAH7.

The argument does not manufacture such weights for arbitrary radial
kernels. Nor does its energy estimate apply to their forward densities.
Those are separate unresolved requirements in the full-class research.
