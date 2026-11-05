# Critical Gaussian clusters and two different logarithmic endpoints

Date: 2026-10-25. Author: `/root/phase_selection/audit_pas`.
Status: complete auxiliary derivations, self-checked; separate review
requested. This note was requested by `/root` during review of KGP.
It proves an exact density criterion and a static insufficiency example,
not the required actual-law endpoint bound.

The current KGP source is frozen at
`638789a49bc9d8d0431ebd8d33423ed245689302`; its separate audit is
`fixed_population_kinetic_green_audit_20261025c.md`. Its allowable inverse
power p is below the critical dimension below. None of the conclusions
here upgrades that subcritical estimate without a genuinely new bound.

## CLE1. Critical logarithmic normalization is an exact L^N criterion

Let N>=2, d>=1, m=d(N-1), and I be a finite time interval. Let mu_t be
a weakly measurable family of nonnegative spatial measures with mass at
most M<infinity. They may in particular be the spatial marginals of
actual killed subprobability laws. For a sample x_1,...,x_N write

    A=sum_i|x_i-xbar|²,
    I_r=integral_I integral (r²+A)^(-m/2)mu_t^(tensor N)(dx)dt,
    F(l)=integral_I ||g_(1/sqrt(2l))*mu_t||_N^Ndt, l>0,

where g_s is the normalized d-dimensional Gaussian of covariance s²I.
Then the following exact identity, including the extended infinite value,
holds:

    lim_(r downarrow0) I_r/log(1/r)
       =2 C_(N,d) lim_(l to infinity) F(l),
    C_(N,d)=N^(d/2)pi^(m/2)/Gamma(m/2).                 (CLE1.1)

Moreover, lim F(l) is finite if and only if the spacetime measure
dt mu_t(dx) has an L^N(I times R^d) density rho, in which case

    lim F(l)=integral_I integral rho(t,x)^N dxdt.        (CLE1.2)

In particular, a structural uniform upper bound for the critically
renormalized I_r/log(1/r), as r decreases to zero, WOULD give an L^N
spacetime density bound and hence uniform integrability. This endpoint
would genuinely meet the spatial dimension threshold.

Proof. The Laplace formula and exact Gaussian completion of the square are

    (r²+A)^(-m/2)
      =Gamma(m/2)^(-1) integral_0^infinity
                    l^(m/2-1)e^(-lr²)e^(-lA)dl,

    integral e^(-lA)mu^(tensor N)(dx)
      =N^(d/2)(pi/l)^(m/2)||g_(1/sqrt(2l))*mu||_N^N.

Tonelli therefore gives

    I_r=C_(N,d) integral_0^infinity e^(-lr²)F(l) dl/l.  (CLE1.3)

Gaussian convolution is an L^N contraction and Gaussian variances add,
so F(l) is nondecreasing in l. Young's inequality gives
F(l)<=C |I| M^N l^(m/2), in particular making the integral over 0<l<1
bounded independently of r. Also

    integral_1^infinity e^(-lr²)dl/l=2log(1/r)+O(1).

This last estimate follows by splitting at l=r^(-2); the error below
that point is bounded by integral_0^1(1-e^(-u))du/u, and the tail is
integral_1^infinity e^(-u)du/u. If F has finite limit, squeeze its high-l
values between that limit and an arbitrarily close lower value. If its
limit is infinite, fix any L, use F(l)>=F(L) for l>=L, and then send
L to infinity. These arguments prove CLE1.1 in both cases.

If F is uniformly bounded, the spatial Gaussian mollifications are
bounded in the reflexive space L^N(I times R^d). A weakly convergent
subsequence converges as measures to dt mu_t(dx), since spatial
approximate identities converge against compact continuous test
functions and the masses are uniformly bounded. Thus this measure has
an L^N density rho. Conversely, if such rho exists, spatial Gaussian
approximation converges strongly in spacetime L^N, giving CLE1.2.
This also identifies the finite limit, rather than merely bounding it.

The logarithm uses the fixed unit spatial scale. Replacing that scale
by any fixed positive structural radius changes only an O(1) additive
term in the denominator and leaves the limit unchanged.

## CLE2. Actual one-time transfer survives critical normalization

The critical regularized functional

    mu -> integral (r²+A)^(-m/2)mu^(tensor N)(dx)

is convex on finite nonnegative measures, by the same positive
Laplace-Gaussian representation used in KGP5. Dividing by the positive
constant log(1/r), for 0<r<1, preserves convexity.

Consequently, in the actual LTA setting with identical own-coordinate
rules, iid initial raw states, and identical own-coordinate killing,
conditional-clock Jensen at each deterministic time gives

    I_r(mu^kill)
      <=E integral_I 1_(t<min_i tau_i)(r²+A_t)^(-m/2)dt. (CLE2.1)

Here mu^kill denotes the raw one-coordinate sublaw, spatially projected;
centering occurs only in A_t. No division by survival probability and
no independence at a joint stopping time is used. This is exactly the
valid transfer mechanism of the audited KGP theorem, and works equally
at the critical exponent for every fixed r>0.

Thus a bound of the right side by C log(1/r), uniform in the actual
approximation parameter and respecting the desired velocity killing,
would imply an actual projected L^N occupation bound by CLE1. The
transfer step is not the obstruction at this endpoint. Such a joint
critical estimate is NOT proved here; the available KGP/GPA bounds
do not supply it.

## CLE3. A fixed log-damped critical moment is a weaker statement

A different proposal is to weaken the singular kernel once and for all,
for example at small R=sqrt(A) by

    R^(-m)[log(1/R)]^(-gamma),       gamma>1.          (CLE3.1)

This makes the critical diagonal integrable for smooth spatial densities.
It is not the same as bounding a family of regularized critical energies
by C log(1/r). Finiteness of CLE3.1 does not imply absolute continuity or
uniform integrability, even with compactly supported spatial laws and
bounded velocity support.

An explicit positive-mixture version, if convexity is desired, is

    W_gamma(A)=Gamma(m/2)^(-1) integral_1^infinity
       l^(m/2-1)[log(e+l)]^(-gamma)e^(-lA)dl.        (CLE3.2)

This is comparable to CLE3.1 for small positive A, with constants
depending on m,gamma. One proves the comparison by putting u=lA and
splitting u into bounded and dyadic ranges; the exponential controls the
large-u ranges, while l^(m/2-1) controls the lower endpoint. Its energy
is a positive Gaussian mixture and therefore remains convex on measures.
That convexity does not repair the loss of information from the
integrable logarithmic scale weight.

## CLE4. A null Cantor support with finite log-damped critical energy

In one spatial dimension define

    L_k=1/log(k+e),    ell_k=2^(-k)L_k,       k>=0.

Begin with [0,1], since ell_0=1. At each step replace every interval of
length ell_(k-1) by its two endpoint subintervals of length ell_k. The
ratio ell_k/ell_(k-1) is strictly less than 1/2. Give every level-k
interval mass 2^(-k). The resulting nonatomic Bernoulli Cantor law nu
has support of Lebesgue measure zero: the total length of the level-k
cover is 2^k ell_k=L_k, which tends to zero.

It satisfies the uniform ball estimate, for sufficiently small r,

    sup_x nu([x-r,x+r])
       <=C r log log(e^e/r).                         (CLE4.1)

Indeed choose k with ell_k<=r<ell_(k-1). An interval of length 2r
meets at most four level-(k-1) intervals, each of length ell_(k-1),
so its mass is at most 8 times 2^(-k). This is at most
8r log(k+e). The inequality r<ell_(k-1)<=2^(-(k-1)) gives
k<=1+log(1/r)/log 2, proving CLE4.1 after adjusting a constant.

For d dimensions take nu_d=nu^(tensor d). It is supported on a compact
Lebesgue-null set and obeys

    sup_x nu_d(B(x,r))
        <=C r^d[log log(e^e/r)]^d.

For N iid samples, A<=r² implies every sample is within distance 2r
of the first sample. Therefore

    P(sqrt(A)<=r)
        <=C r^m[log log(e^e/r)]^m,    m=d(N-1).      (CLE4.2)

Let f(r)=r^(-m)[log(1/r)]^(-gamma) on a sufficiently small interval
where it is decreasing. Layer cake or integration by parts bounds its
expectation using CLE4.2 by a constant plus

    C integral_0^(r0)
        r^(-1)[log(1/r)]^(-gamma)
                      [log log(e^e/r)]^m dr.

With t=log(1/r), this is bounded by

    C integral_(t0)^infinity t^(-gamma)(log t)^m dt,

which is finite for every gamma>1. The same holds for W_gamma by the
comparison in CLE3. The spatial law is nevertheless singular. Keeping
it constant in an abstract time parameter gives the same conclusion
for the time-integrated energy. Multiplying it by any compactly
supported bounded velocity probability law keeps velocities bounded
without changing this projected calculation.

This is only a static logical insufficiency example. It is not asserted
to be an actual kinetic law, an LTA approximation, or a law obeying the
original stable generator. It shows why finite log-damped critical
moments alone cannot be substituted for the normalized endpoint CLE1.

## CLE5. Slow logarithmic changes do not fix KGP's radial sign

There is also a precise limitation of the collision proof used by KGP.
Put n=N-1. At a frozen direction theta with equal interpolation slopes,
choose a centered configuration Y_i=u_i theta, sum_i u_i=0. The
interpolation covariance acts as a scalar multiple of the identity on
the n-dimensional centered scalar coordinates u. For a radial function
R^(-p), its heat drift is proportional to

    Delta_n R^(-p)=p(p+2-n)R^(-p-2).               (CLE5.1)

At the critical spatial exponent p=m=d(N-1), this coefficient is
m[m+2-(N-1)]>0. The directional rank here is N-1, not d(N-1).
This is already an equal-slope test; coefficient contrast is not needed
to detect the failure of a nonpositive drift at every frozen direction.

For a slowly weakened critical power
f(R)=R^(-m)[log(1/R)]^(-gamma), direct differentiation, with
t=log(1/R), gives

    Delta_n f(R)=R^(-m-2)t^(-gamma)
       [m(m+2-n)+gamma(n-2m-2)/t
                              +gamma(gamma+1)/t²].    (CLE5.2)

The leading coefficient stays strictly positive as R decreases to zero.
Neither this logarithmic factor nor division by a scalar log(1/r)
restores the per-direction superharmonic sign. For regularized powers
the same sign is visible where R² is much larger than
r²+kappa h^b. Averaging isotropic equal-slope covariances over directions
does not remove the endpoint issue either: the full centered Laplacian
has dimension m and Delta_m R^(-m)=2m R^(-m-2)>0.

This calculation rules out only retaining KGP's mechanism that every
frozen directional heat interpolation has nonpositive increment and
discarding all unused q scales. It does not rule out a different
Gaussian-cluster potential, cancellation among scales, a heat-kernel
construction, or an actual-law argument with additional information.
In particular the constant-coefficient kinetic process can have strong
density regularization despite this failure of the chosen radial sign.

## Precise outcome

The logarithmically normalized critical regularized energy is a useful
and exact endpoint target: it retains the actual one-time convex transfer
and would give projected L^N occupation control. A fixed integrable
log-damping of the critical singularity is strictly weaker and can hold
for a singular compact spatial law. Slow logarithmic modifications do
not repair the current radial collision sign. Obtaining the actual
joint critical logarithmic bound with the needed killing conventions
remains an open step, separate from all three statements proved here.
