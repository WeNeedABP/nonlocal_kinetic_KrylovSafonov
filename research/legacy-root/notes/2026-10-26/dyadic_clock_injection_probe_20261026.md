# Why a positive-time cone current alone does not prevent instantaneous focusing

Date: 2026-10-26. Author: `/root/clock_variance`.
Status: exact auxiliary construction, author checked. This is NOT an
increment-even kinetic law, and it does NOT have source-free momentum.
Its role is to delimit the singular-current source-locality investigation.

## DCI1. A common merging flow from a continuously distributed launch clock

Let the launch clock s be uniform on [0,1]. For n>=1 put

    P_n(s)=2^(-n) floor(2^n s).

For x in [a_n,b_n]=[2^(-n-1),2^(-n)], set
theta=(x-a_n)/a_n and define

    F_x(s)=2x+(1-theta)P_(n+1)(s)+theta P_n(s).        (DCI1.1)

The definitions agree at adjacent stage endpoints. Since
P_n-P_(n+1) is either 0 or -a_n, each path x->F_x(s) has derivative
either 2 or 1 inside a stage. Moreover |P_n(s)-s|<=2^(-n), so its
continuous extension to x=0 satisfies F_0(s)=s. Consequently

    x<=F_x(s)-s<=2x,    1<=partial_x F_x(s)<=2
                                                        (DCI1.2)

at almost every x, and the path is strictly increasing in x.

For every x>0, F_x(s) is constant on each of finitely many dyadic
subintervals of [0,1]. Its pushforward of launch-clock Lebesgue measure
is therefore atomic. If two launch labels have the same point at an
interior stage, they have the same two dyadic truncations and hence the
same subsequent trajectory. At a merging stage endpoint their next
coarser truncations agree, again giving the same future. Thus the family
defines a consistent common merging flow on its reachable states.
Its slope is a Borel function there (piecewise affine on countably many
curves); extend that slope arbitrarily in [1,2] elsewhere.

In physical coordinates t=F_x(s), inversion gives a prescribed path
x=x(t;s) with speed b(t,x)=dx/dt in [1/2,1]. It starts at (s,0).
The construction is an actual deterministic prescribed Borel flow on
its reachable set, not merely a measure identity.

## DCI2. A wholly singular positive-time current

On 0<x<1/2 define the current

    J=integral_0^1 integral_0^(1/2)
            (partial_x F_x(s),1) delta_(F_x(s),x) dx ds.

Its time component is a positive measure nu. Since physical dt equals
partial_x F_x(s)dx, this is the ordinary occupation of the displayed
paths, and J=(1,b)nu with b in [1/2,1].

The current is concentrated on a countable union of affine curve pieces,
one finite family for each dyadic stage. Therefore nu is singular with
respect to two-dimensional Lebesgue measure, throughout the open strip.
For a smooth test psi, the ordinary pathwise chain rule gives

    <div J,psi>
       =integral_0^1 [psi(s,0)-psi(F_(1/2)(s),1/2)]ds. (DCI2.1)

In particular div J=0 in the open strip, and its incoming boundary
clock source is exactly Lebesgue measure on [0,1] at x=0.
The time component is positive and speeds are uniformly transverse,
yet the entire occupation immediately after injection is singular.

This strengthens the generic warning supplied by a singular terminal
hitting map: a merely common cone-bounded Borel flow can concentrate
continuously distributed clocks at EVERY positive spatial age.

## DCI3. Why this does not settle the kinetic singular-current question

The derivative partial_x F changes at dyadic mergers. Accordingly the
physical velocity b changes along paths, and the momentum current
(1,b)b nu is not divergence free. Higher score currents have additional
merger sources. These sources are supported on countably many stage
levels, which have zero occupation measure. Thus the construction does
not satisfy the CCR hypotheses of source-free momentum and all smooth
velocity-score sources absolutely continuous with respect to nu with
the actual stable-generator bounds.

It supplies no counterexample to the target, to the complete CCR
renormalization premise, or to a source-specific theorem that retains
those missing conditions. It rules out using only positive time
orientation, common cone fields, continuous launch clocks and finite
current mass to infer an absolutely continuous occupation component.

A related analytic distinction is worth preserving. With div J=0, the
operator D=partial_t+b partial_x on smooth compactly supported functions
is closable in L2(nu): integration by parts against a smooth test proves
this directly. A distributional identity div(fJ)=g nu places f in the
maximal adjoint domain. It does not, by itself, put f in the closure of
the smooth domain, where elementary product/chain rules could be passed.
Identifying those domains or proving the required special locality for
the actual velocity-score algebra is an additional mathematical task.
