# Positive-envelope gain with a finite time-measure source

Date: 2026-10-25. Author: `/root/radial_physical_entropy`.
Status: complete auxiliary candidate; separate review requested.

This extends PEG, rather than asserting any energy estimate for a forward
occupation law. Every L2 and velocity-energy hypothesis below is explicit.

## MPG1. Statement

Use PEG's notation: I=(a,b) is finite, 0<s<1, d>=1, and R<infinity.
Assume

    0<=f<=g,
    f in L2_(t,x) H_v^s,
    g in L-infinity_t L2_(x,v),
    Tg=H dt+mu,

where H is in L2_(t,x) H_v^(-s) and mu is a finite vector measure in time
with values in the Hilbert space L2_(x,v). Write ||mu||_M for its total
variation in that Hilbert space. Assume weak L2 endpoint traces g_a,g_b.
The equality is distributional; atoms in the interior of I are permitted.
Set

    N=||f||_(L2 H_v^s)+||g||_(L-infinity L2)
          +||H||_(L2 H_v^(-s))+||mu||_M+||g_a||_2+||g_b||_2.

Then, with exactly PEG's exponents

    beta=s/[2(1+s)],  p0=2+2beta/d,  m=d+1,
    q_star=2+2s(p0-2)/(m p0+2s),

one has

    ||f||_(Lp(I x R_x^d x B_R))<=C N,
                          2<p<q_star.                   (MPG1.1)

In particular a source H1 in L1_t L2_(x,v) is allowed as part of mu, at
cost ||H1||_(L1 L2), independently of its L2 norm or concentration in time.

## MPG2. Averaging the time measure

Extend g by zero outside I. Its transport source is H1_I plus the finite
Hilbert-valued measure

    nu=mu+g_a delta_a-g_b delta_b.

Fix a smooth compact velocity test phi. Fourier transform in (t,x), with
dual variables (tau,xi). For |xi|>=1 set

    A=|xi|^(s/(1+s)),
    R_(tau,xi)(v)=phi(v)/(A+i(tau+v dot xi)).

The elementary resolvent identity for the averaged moment is the same as
CIW3. Its g and H terms have L2 Fourier decay |xi|^(-1/[2(1+s)]), by the
two estimates proved there. This is stronger than the beta used here.
It remains to check the finite-measure term without assuming a time density.

For any fixed h in L2_(x,v) and any time r, Cauchy--Schwarz in velocity,
followed by Tonelli in tau,v, gives

    integral_R |integral R_(tau,xi)(v)
                      exp(-i r tau) h_hat(xi,v)dv|^2 dtau
       <=||h_hat(xi,.)||_2^2 integral_R ||R_(tau,xi)||_2^2 dtau
       =(pi/A)||phi||_2^2 ||h_hat(xi,.)||_2^2.           (MPG2.1)

Since |xi|^(2 beta)=A, integration in xi proves

    ||1_(|xi|>=1)|xi|^beta integral R_(tau,xi)(v)
                  exp(-i r tau) h_hat(xi,v)dv||_(L2_tau,xi)
       <=sqrt(pi)||phi||_2||h||_2.                     (MPG2.2)

A finite measure with values in a Hilbert space has a Bochner polar
representation nu(dr)=h_r |nu|(dr), with ||h_r||_2=1 almost everywhere
with respect to its variation, apart from a null or zero part. Apply the
Bochner triangle inequality in L2_(tau,xi) to MPG2.2 and integrate in
|nu|. The resulting bound is C||phi||_2||nu||_M. The construction also
defines the resolvent integral distributionally for singular-continuous
or atomic nu; approximation by simple vector measures gives the same
L2 limit. Low frequencies are controlled directly by ||g||_2.

Thus

    ||integral phi(v)g(t,x,v)dv||_(L2_t H_x^beta)
       <=C_phi[||g||_2+||H||_(L2 H_v^(-s))+||nu||_M].    (MPG2.3)

No interchange of a total-variation norm and a spatial Fourier supremum
is used: MPG2.2 first integrates both tau and xi for each Hilbert vector,
then the triangle inequality integrates the time measure.

## MPG3. Positive-envelope conclusion

Apply MPG2.3 to the nonnegative velocity mollifier centered at each
v in B_(R+2). As in PEG2, its C1 norm is at most C epsilon^(-d-1).
After integration in the centers, velocity smoothing and Sobolev
interpolation give

    ||chi S_epsilon g||_(Lp0)<=C epsilon^(-m)N.

Positivity gives S_epsilon f<=S_epsilon g, while

    ||f-S_epsilon f||_2<=C epsilon^s N.

Consequently the identical level-set optimization in PEG3 yields
|{f>2Ny}|<=C y^(-q_star) for y>=1. Combining this with the L2 estimate
at small thresholds proves MPG1.1 by layer cake. In particular the
estimate is homogeneous in all data and in the time-measure norm.

## MPG4. Scope

The result can handle an exact comparison solution multiplied by an
invariant weight that changes abruptly at finitely many deterministic
times: the weighted solution has Hilbert-valued time atoms even when the
unweighted comparison solution remains continuous. It does not imply
that the original arbitrary-kernel forward laws have L2 densities, and
does not supply a clock affinity estimate for PWR. In that problem the
required solution-energy or envelope hypotheses still need to be proved.
