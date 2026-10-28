# A smooth selector outside every bounded-period radial window class

Date: 2026-10-28. Author: `/root/reset_trace`. Status: exact diagnostic,
with no PDE counterexample claim. This replaces the periodic sign example
in SRO when testing the stronger LPE/LPW class developed later in the run.

## NPS1. A nonperiodic smooth test with arbitrarily long sign blocks

Use 0<=chi<=1, radial and smooth, equal to one on B_(1/8) and zero
outside B_(1/4). Near zero, and for v!=0, set

    f(v)=chi(v) exp(-1/|v|^2) sin(log(log(1/|v|))),
    f(0)=0,       g(v)=1+f(v).                         (NPS1.1)

The logarithms are well defined wherever chi is nonzero. As in SRO,
the flat exponential dominates every derivative of the other factors,
so g is bounded, strictly positive and C-infinity, with all derivatives
of f zero at the origin. Its Hessian is globally bounded.

Write t=log(1/r). At base v=0 and 0<r<1/8,

    delta_(r theta)g(0)=2 exp(-1/r^2) sin(log t).

Thus the exact minimizing Pucci selector is constant lambda or Lambda
on successive intervals

    exp(n pi)<t<exp((n+1)pi),                          (NPS1.2)

alternating between the two values. Their lengths tend to infinity.
The sign of t relative to the physical q=log r is immaterial: periodicity
and all logarithmic window lengths are preserved by q=-t.

## NPS2. A long two-color window defeats every bounded period

Fix P0<infinity and a window length L>4P0. Choose a sufficiently late
boundary t_n=exp(n pi) so that both adjacent intervals in NPS1.2 have
length at least L/2. On

    E=[t_n-L/2,t_n+L/2],

the selector has one constant lambda half and one constant Lambda half.
The whole window lies in r<1/8. Let A(theta,t) be ANY measurable
P-periodic radial reference, 0<P<=P0. No bound on its values is needed
for the following lower estimate.

For fixed theta put F_lambda(t)=(lambda-A(theta,t))^2 and
F_Lambda(t)=(Lambda-A(theta,t))^2. Each nonnegative periodic function
integrated over an interval of length L/2 contains floor(L/(2P))
complete periods. A full period has the same integral at every phase.
Consequently

    int_E |k_min(0,exp(-t)theta)-A(theta,t)|^2 dt
      >= floor(L/(2P)) int_0^P
             [(lambda-A)^2+(Lambda-A)^2]dt
      >= (Lambda-lambda)^2/2 * floor(L/(2P)) P
      >= (Lambda-lambda)^2/4 * (L-2P0).              (NPS2.1)

This is slightly stronger than the L-4P0 bound needed here. Integrating
in theta gives the same lower bound times |S^(d-1)|. The angular case
P=0 satisfies the bound directly by minimizing a two-point square sum.
Thus the estimate is uniform over the period, its phase, and arbitrary
angular/phase reference complexity.

For every fixed B,P0, windows sufficiently long have approximation cost
greater than B for EVERY allowed period and reference. In particular
no finite global logarithmic-square remainder is possible for any
bounded period. This is an obstruction to automatic class membership,
not a statement about the actual theorem's chosen L_* for a particular
tuple (B,P0). The precise consequence is that no uniform fixed B controls
arbitrarily long windows of this selector.

## NPS3. The obstruction survives almost-everywhere base conventions

Fix one of the finite windows E in NPS2. On its increment annulus,
centered differences are continuous in the base. Their value at zero
is nonzero except on the single sign-boundary sphere, a logarithmic
null set. Dominated convergence therefore gives

    ||k_min(v,.)-k_min(0,.)||_(L2(E times S))->0
                                      as v->0.        (NPS3.1)

Distance in a normed space to ANY nonempty set is 1-Lipschitz, whether
or not the set is closed. Apply this to the union of the periodic
reference classes for all P in [0,P0]. The strict lower bound on the
optimized distance persists in an open neighborhood of v=0. Hence a
fixed-window strict budget violation holds on a positive-measure set
of base velocities, and on positive phase measure when the test is
extended independently of t,x. No claim relies on an exceptional base
point surviving coefficient representative repair.

## NPS4. Even a common arbitrary deterministic radial correction can be excluded

For this optional strengthening, add to g a smooth nonnegative bump

    h(v)=psi(v-v_*) |v-v_*|^2,

where |v_*|=1, 0<=psi<=1, psi=1 near zero, and its support is a small
ball disjoint from B_(1/4). This changes nothing at bases/receivers in
NPS1--3. Near v_* and for sufficiently small increments, the new test
has centered difference 2|w|^2, so its minimizing selector is identically
lambda. Choose the window E late enough that all its increments lie
in this quadratic patch for a fixed open neighborhood of v_*.

Suppose two rows admitted a decomposition on E

    k_i(w)=D(w)+A_i(theta,log|w|)+r_i(w),  i=1,2,

with one common arbitrary D, one common P<=P0, periodic A_i, and
||r_i||_L2(E times S)^2<=B. Their difference then lies within 2 sqrt(B)
of a P-periodic function because D cancels. The difference between
the ideal row near zero and the constant-lambda row has the same
periodic approximation lower bound as NPS2 (subtracting lambda merely
translates the reference). Thus, if

    (Lambda-lambda)^2 |S^(d-1)| (L-2P0)/4 > 4B,        (NPS4.1)

the two-row decomposition is impossible. By NPS3, retain a strict
margin and choose row 2 in an open neighborhood of zero; row 1 may
be chosen in the quadratic-patch open set. This proves the same failure
under almost-everywhere base conventions. A deterministic D(t,w) shared
by all phase bases is excluded by applying the argument at a good fixed
time. No constraint on D's radial regularity was used.

This strengthening concerns a common deterministic correction. It does
not exclude a base-dependent arbitrary radial correction, which would
make the class unrestricted and would not be covered by LPE.

## NPS5. The actual remaining problem is weighted by the test

The selector's unweighted radial complexity in NPS1--4 is large, but
its collision contribution on this particular test at tiny increments
is extremely small. These examples therefore do not rule out replacing
the selected kernel by a simpler entropy-controlled one with a small
operator error. Any such replacement must quantify that error in the
one-sided comparison and compare it with the growth threshold of the
new class, as FEC explains. The examples are not supersolutions with
the required normalized source, not actual kinetic counterexamples,
and not a resolution of the unrestricted target.
