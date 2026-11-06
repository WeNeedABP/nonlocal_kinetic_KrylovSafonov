# A cubic-gradient obstruction for nonlinear spatial smoothing

Date: 2026-10-25. Author: `/root`. Status: complete auxiliary calculation,
self-checked; separate review requested. This concerns a proposed smoothing
method, not the truth of the kinetic Holder estimate.

## NCO1. The exact vector-field commutator

For a smooth positive phase density f(x,v), put m=int f dv, j=int vf dv,
and define the physical free-transport and auxiliary vector fields

    T(f)=-v f_x,              H(f)=partial_x(m^(-1) f_x).

All identities can be read on the spatial torus, with smooth bounded
velocity support and m bounded away from zero. Differentiating H gives

    DH(f)[g]=partial_x(m^(-1)g_x-m^(-2)(int g dv)f_x).

Since int T(f)dv=-j_x and DT(f)[g]=-v g_x, subtraction proves

    C(f):=DH(f)[T(f)]-DT(f)[H(f)]
         =partial_x[m^(-2)(j_x-v m_x)f_x].             (NCO1)

In particular int C(f)dv=0: inside the divergence the velocity integral
is m^(-2)(j_x m_x-m_x j_x). This cancellation preserves the mass
continuity equation but does not make the full phase commutator vanish.

The attraction of H is genuine. For any twice differentiable degree-one
convex functional Psi of a velocity measure, its spatially integrated
auxiliary derivative is

    (d/ds) int Psi(f) dx
       =-int m^(-1) D2Psi(f)[f_x,f_x] dx.

The mass weight can turn a transport Young cost mS into the previously
paid pressure m^2 S. NCO2 shows why paying this part is not sufficient.

## NCO2. An exact positive commutator at bounded pressure

Initially take the two velocity labels 0 and 1, with

    f_0(x)=1-p(x),       f_1(x)=p(x),       m=1, j=p.

The following is an algebraic probability-density example for the
smoothing vector fields, not an actual singular solution of the original
stable equation. Use the convex perspective

    Psi(f_0,f_1)=f_1^2/(f_0+f_1).

Then D2Psi(f)[f_x,f_x]=2(p_x)^2. At m=1, NCO1 reads
C_i=partial_x(p_x (f_i)_x). Integration by parts therefore gives

    int DPsi(f)[C(f)] dx = -2 int (p_x)^3 dx.          (NCO2)

There is no missing derivative of the coefficient in this formula: that
coefficient remains inside the divergence before the integration by parts.

Use normalized integration over the torus R/(2 pi Z), and set

    p_k(x)=1/2+epsilon[sin(kx)+a sin(2kx)],
    epsilon=1/8,          a=-1/4,          k=1,2,... .

The probabilities are uniformly separated from zero and one since
epsilon(1+|a|)=5/32. Elementary Fourier integration yields

    mean (cos x+2a cos 2x)^2 = 1/2+2a^2,
    mean (cos x+2a cos 2x)^3 = 3a/2.

Consequently the positive commutator contribution, auxiliary Fisher
quantity, and quadratic pressure are respectively

    C_k = -3a epsilon^3 k^3 = (3/4)epsilon^3 k^3,
    I_k = 2epsilon^2 k^2(1/2+2a^2) = (5/4)epsilon^2 k^2,
    P_k = mean p_k(1-p_k)
        =1/4-(epsilon^2/2)(1+a^2).

Thus C_k/I_k=(3/5)epsilon k tends to infinity, whereas P_k is a
positive constant independent of k. For every fixed finite A,B,

    C_k <= A I_k+B(1+P_k)

fails for sufficiently large k. The choice a=+1/4 reverses the
commutator sign while leaving Fisher and pressure unchanged.

The rational Fourier products are independently executable in
`check_cubic_commutator_20261025b.py`; the exact run is saved in
`cubic_commutator_exact_output_20261025b.json`. The universal-in-k conclusion
comes from the displayed exact formulas, not a finite numerical search.

## NCO3. Smooth velocity realization

Choose nonnegative smooth probability bumps g_0,g_1 with disjoint compact
supports, centered at velocities 0 and 1, with respective exact means 0
and 1. Put f=(1-p)g_0+p g_1 and choose a smooth bounded velocity feature
chi equal to 0 on the support of g_0 and 1 on that of g_1. The functional

    Psi(f)=(int chi f dv)^2/(int f dv)

is a smooth convex perspective on this family. At m=1, the commutator
coefficient in NCO1 is j_x=p_x and is independent of v. The mass and
chi-feature coordinates of C are therefore exactly the two-label
coordinates used above. The same cubic formula follows. Finite bump
variances add only a bounded, k-independent term to pressure. No atomic
velocity singularity is responsible for the obstruction.

## Scope and next obligation

REFUTED: an instantaneous universal bound for this nonlinear-smoothing
commutator entropy by its own quadratic Fisher quantity plus pressure and
mass. The example uses smooth uniformly positive mass and arbitrarily
small fixed posterior oscillations.

UNRESOLVED: cancellation after integrating physical time and auxiliary
smoothing, a different transported smoothing vector field, or a functional
whose specific Hessian cancels the cubic term. NCO2 does not refute any of
these, and it does not refute APC's signed time-integrated AT_theta or the
original Holder estimate. An actual-law argument must use more than this
instantaneous Fisher/pressure absorption.
