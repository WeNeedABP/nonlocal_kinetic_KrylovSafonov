# An exact transport spike for bounded velocity-coherence entropy

Date: 2026-10-25. Author: `/root/uniform_switching`. Status: author-checked
auxiliary obstruction. This rules out an instantaneous pressure-only bound
for APC's signed transport term. It does not rule out a time-integrated
interaction estimate, nor does it refute the target.

Use a one-dimensional spatial circle of length 2pi initially, and three
velocity groups centered at v_1=-1, v_2=0, v_3=1. Within each group choose
the same fixed smooth symmetric probability bump of sufficiently small
radius. Choose APC's plateau bump and r_* sufficiently small that its
pair test is exactly one within a group and exactly zero between groups.
This remains true at the fixed initial mass and all radii in a neighborhood
of its adaptive radius. Thus r partial_r J=0 at the initial law.

Let m_0=1/(2pi), fix small epsilon>0, and put

    p_1(x)=1/4+epsilon cos(nx),
    p_2(x)=1/2+epsilon sin(nx),
    p_3(x)=1/4-epsilon[cos(nx)+sin(nx)].

All probabilities are positive when epsilon is sufficiently small,
independently of n. Give velocity group i the spatial density m_0 p_i(x).
The total mass density is the constant m_0, the total probability is one,
and all velocity moments and the instantaneous pressure integral
int(m+m^2)S dx are bounded uniformly in n. The phase density is smooth.

At the initial time,

    J=sum_i p_i^2,
    b=-p_1+p_3,
    E=int m J dx.

The physical transport derivative of E is exactly

    T_n=m_0 int_0^(2pi) J b_x dx=(1/2)n epsilon^2.    (NTS1)

To verify the first equality, the group masses initially satisfy
partial_t(m_0p_i)=-v_i partial_x(m_0p_i); the fixed symmetric within-group
velocity bumps have the stated means. For F(f_1,f_2,f_3)=sum f_i^2/sum f_i,
its derivative at constant mass is 2p_i-J. Hence

    E'_transport=-m_0 int sum_i v_i(2p_i-J)p_i' dx
                 =m_0 int J b_x dx,

because each integral of p_i p_i' vanishes. Direct trigonometric integration
gives

    int J b_x dx=2pi n epsilon^2(3p_(2,mean)-1)
                 =pi n epsilon^2.

The adaptive-radius derivative adds no term, since r partial_r J=0.
Changing sin(nx) to -sin(nx), with the corresponding p_3 change, reverses
the sign. Thus both signs occur with arbitrarily large magnitude while
the endpoint E remains between zero and one and the pressure stays bounded.

The circle is only a convenient exact calculation. On the real line multiply
all group densities by a fixed smooth positive mass envelope with a long
flat interior, and place the oscillations in that interior with a fixed
smooth cutoff. The leading integral is a nonzero constant times n; envelope
and cutoff derivatives have a bound independent of n. The same instantaneous
obstruction therefore exists for compactly supported real-space initial data.

One can use the constant admissible stable kernel, killed at its first jump
larger than one, as in APC. Its initial collision contribution to E is
bounded independently of n: the pair test has fixed velocity scale, bounded
second derivatives, and bounded tails, while the initial mass is fixed on
the oscillatory interior. The bounded killing contribution also has a
uniform bound. Hence genuine actual-law initial derivatives retain the
transport spike. No coefficient irregularity is required for this example.

For APC's explicitly spatially convolved law, take delta_n=n^(-2). On the
circle, convolution multiplies both sine and cosine amplitudes by the same
real Fourier factor hat rho(n delta_n), which tends to one. Formula NTS1
then has epsilon replaced by epsilon hat rho(1/n), and still grows linearly
in n. The real-space envelope version has the same leading behavior.

This excludes an inequality of the form

    T_delta(t)<=C[1+int(m+m^2)S dx]

at each time for arbitrary smooth laws, with a universal C. It says nothing
against a bound for the signed time integral of T_delta: the rapidly
oscillating free-transport evolution can reverse the spike on a time scale
of order 1/n. The missing APC closure must use that temporal cancellation
or an additional interaction functional; an instantaneous pressure bound
cannot provide it.
