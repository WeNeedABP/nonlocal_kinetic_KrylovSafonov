# A negative conditional-entropy trace under exact free kinetic transport

Date: 2026-10-30. Author: /root/age_entropy.
Status: complete explicit counterdiagnostic; independent audit requested.
It disproves a bare one-sided trace inference from conditional-entropy
positivity, monokineticity on a singular carrier, and exact kinetic
transport. It is NOT a stable-lower-bound example, an actual recent-source
counterexample, or a counterexample to the Holder target.

## NCT1. Two finite positive solutions of the SAME kinetic equation

In d=1, on 0<t<1, set

    mu_t = delta_(x=t,v=1)
           +1_(t<x<t+3) dx delta_1(dv)
           +1_(-3<x<3) dx delta_0(dv),
    nu_t = delta_(x=t,v=1)
           +1_(t<x<t+3) dx delta_1(dv).             (NCT1)

These are the exact free transports of their finite initial measures at
t=0. In particular, globally as phase measures with the literal initial
edges retained,

    (partial_t+v partial_x)mu=0,
    (partial_t+v partial_x)nu=0,
    0<=nu<=mu.                                      (NCT2)

Both have bounded velocities and compact support on the displayed
horizon; every required moment and current is finite. They use one
common collision row, namely zero. No forward equation is manufactured
by restricting to a carrier.

Work locally in the open tube

    U={0<t<1, |x-t|<1/2},     S={0<t<1, x=t}.

The distant finite-interval endpoints are outside this tube. On S the
old and new base measures both have the same positive singular mass,
and their conditional velocity probabilities are both delta_1. Thus
the conditional recent-mass-zero ambiguity is ABSENT in this example.
Off S and inside U, the left side has only old velocity zero and no
new population; the right side has old masses one at velocities zero
and one and new mass one at velocity one.

## NCT2. Every common positive velocity observation has the same sign

Take any positive probability density p_R for which its translates by
zero and one are different. This includes both Gaussian and FVO noise.
Write

    p_1(y)=p_R(y-1),       p_0(y)=p_R(y).

No spatial smoothing is used in the following raw-base disintegration.
On S, m=n=p_1 times the singular base mass; hence q=1, r=1 and

    D_R=0,     F_cond,R=0                           (NCT3)

as measures restricted to S. On the left, n=0, so the same two quantities
vanish. On the right,

    m=p_1+p_0,   n=p_1,   q=1/2,
    J=p_1,       K=p_1,                            (NCT4)

where J,K are the actual original-velocity currents, not y times mass.
Thus the positive constant conditional entropy on the right is

    D_R=int p_1 log[2p_1/(p_1+p_0)]dy
        =KL(p_1 || (p_1+p_0)/2),       0<D_R<log 2. (NCT5)

Using the exact conditional flux from CEP/OBE,

    F_R=int p_1 log[2p_1/(p_1+p_0)]dy
                  -int[p_1/(p_1+p_0)-1/2]p_1 dy
        =D_R-c_R,

    c_R=int p_1^2/(p_1+p_0)dy-1/2
        =(1/4)int (p_1-p_0)^2/(p_1+p_0)dy>0.        (NCT6)

The last equality follows by expanding the numerator and using the two
unit masses. Its strict positivity uses only that the translates differ.
The formulas are finite and need no subtraction of infinite KL terms.

## NCT3. The exact divergence has a negative singular trace

Inside U, the conditional-entropy current has the Lebesgue densities

    (D,F_cond)=1_(x>t)(D_R,F_R),                    (NCT7)

and it gives zero mass to S. Nevertheless its distributional divergence
is

    partial_t D+partial_x F_cond
       =(F_R-D_R) delta_(x=t)dt
       =-c_R delta_(x=t)dt.                         (NCT8)

This is a strictly NEGATIVE measure on the very singular carrier where
the current's conditional entropy and flux vanish and where both phase
populations have the same nonzero monokinetic conditional law. It is
also absolutely continuous with bounded density relative to the old
singular base component. The sign calculation uses the exact speed one
of the moving interface; omitting its time derivative would be incorrect.

For Gaussian velocity observation, CEP4 represents the same current
exactly as int(1,y)e_R dy with e_R>=0. Thus even that stronger positive
kinetic-current representation does not force a nonnegative singular
divergence trace. For concentrated observations R down to zero,
c_R tends to 1/2; hence making the CEP finite-variance error small does
not turn this example's negative trace into a negligible quantity.

## NCT4. Interpretation and the precise remaining hypothesis

The moving velocity-one front enters a region occupied by the old
velocity-zero population. The new population's velocity becomes less
informative relative to the old conditional velocity mixture on one
side of this front. That conditional-information transfer has the
negative singular current in (NCT8), even though every original phase
trajectory is a straight free flight and both full kinetic equations
are exact.

The example has no stable lower bound, no infinite small-mark activity,
and no positive actual receiving source; nu is an initial subpopulation,
not the special recent cohort retained from a source on S. Therefore it
does not refute a theorem that uses those further hypotheses. It does
show that such a theorem must use them in an essential estimate: entropy
positivity, the vanishing on S, the common hyperplane, bounded moments,
the exact conditional-flux identity, and the kinetic equations by
themselves do not supply the proposed sign. In particular one cannot
infer the missing trace by restricting the conditional entropy balance
to S or by assigning its pointwise-zero current a zero divergence there.
