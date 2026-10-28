# Fourier smoothing of a physical clock on a positive velocity slab

Date: 2026-10-28. Author: `/root/coupling`.
Status: auxiliary killed-law theorem, audit requested. This is not a
claim of the repository's full Holder estimate, nor yet a uniform
autonomous-coefficient Holder theorem near zero velocity.
Dependency: NDF in `coupling_nonlocal_doblin_fourier.md`.

## PVC1. Precise clock law

Let J=(m,M) with 0<m<M<infinity. Let W_y be a consistent strong Markov
velocity family, with y as its time coordinate, killed at exit from J.
Before killing its jump density ell(y,v,w) is increment-even and obeys

    lambda_0 |w|^(-1-sigma) <= ell(y,v,w)
                          <= Lambda_0 |w|^(-1-sigma),
    0<sigma<2,                                      (PVC1.1)

with zero symmetric-truncation drift and no continuous martingale part.
Define the additive clock

    T_b-T_a=integral_a^b f(W_y)dy,     f(v)=1/v,

up to killing. Its complex killed terminal-velocity measure is

    R^xi_(a,b)(v,A)
      =E_(a,v)[exp(-i xi integral_a^b 1/W_y dy)
                         1_(W_b in A, tau_J>b)].

There are C,c,xi_0>0 depending only on m,M,sigma,lambda_0,Lambda_0 such
that for every |xi|>=xi_0,

    sup_(v in J) ||R^xi_(a,b)(v,.)||_TV
             <= C exp[-c(b-a)|xi|^(sigma/(1+sigma))].       (PVC1.2)

Consequently the subprobability distribution of T_b on {tau_J>b} has
a C-infinity density for every b>a. The conclusion is stable under
arbitrary probability mixtures of the initial clock value T_a and
velocity, provided subsequent evolution uses this same family. The
mixture's extra factor exp(-i xi T_a) has modulus one.

For estimates involving exit, retain the exit jump and freeze velocity
afterwards. This stopped process still satisfies the stable upper bound
and zero symmetric-truncation drift needed for NDF2. The reset and tube
proofs use the stable lower bound only before exit. Thus no existence of
an extended Markov family outside J is required.

## PVC2. Uniform loss near a slab boundary

Fix a large constant R>1 and a small scale r. Suppose the starting v
lies within Rr of the lower boundary m. The upper-bound estimate NDF2
gives, for h_0=kappa_0 r^sigma and kappa_0 small,

    P(sup_(0<=y<=h_0)|W_(a+y)-v|>=r)<=1/4.              (PVC2.1)

Use a finite marked receiver channel into
U=(m-2Rr,m-Rr), enabled when the pre-jump velocity belongs to
J intersect (v-r,v+r). Every such receiver increment has magnitude at
most (3R+1)r. Thus the constant receiver density

    q=lambda_0 ((3R+1)r)^(-1-sigma) 1_U(u)du

is dominated by the actual kernel. Its total rate is
Q=c_R lambda_0 r^(-sigma)>0, and every selected jump exits J.

Write p=P(tau_J<=a+h_0). If p>=1/4, the desired uniform killing is
already proved. If p<1/4, at each earlier clock time the probability of
being alive and having stayed within distance r of the start is at
least one half by (PVC2.1). No selected jump can already have occurred
on this event, since its receiver lies outside J. First-selected-jump
compensation then gives p>=Qh_0/2. Hence in either case

    P(tau_J<=a+h_0)>=delta_boundary
                         :=min(1/4,c_R lambda_0 kappa_0/2)>0. (PVC2.2)

The reflected receiver interval above M proves the same statement near
the upper boundary. It follows that every Fourier kernel over a longer
block has TV at most 1-delta_boundary for these starting velocities.

## PVC3. Interior opposite-clock phases

It suffices to consider xi>0, since negative frequencies give complex
conjugate measures. Set r=xi^(-1/(1+sigma)). For a starting velocity v
at distance at least Rr from both boundaries, use the normalized clock
variable z=(y-a)/r^sigma and L0=1+pi. Put

    ell_0(z)=min(z,1,L0-z),
    gamma_1(a+r^sigma z)=v,
    gamma_2(a+r^sigma z)=v-r v^2 ell_0(z).

In rescaled velocity the second curve has Lipschitz constant at most
M^2. Its excursion has size at most M^2 r. For rM<=1/2 its central
phase difference is exactly

    xi r^sigma integral_0^L0
           [1/(v-rv^2 ell_0(z))-1/v]dz
       = integral_0^L0 ell_0(z)/(1-rv ell_0(z))dz
       = pi+error_r,
    |error_r|<=2r M L0.                                (PVC3.1)

The rescaled kernel still satisfies (PVC1.1). NDF4 therefore gives two
actual tube submeasures, each of structural mass at least m0>0, staying
within eta r of these curves. Their terminal velocities lie within
eta r of v. On J, f has Lipschitz constant at most m^(-2), so the phase
error from replacing each actual tube path by its center is at most

    m^(-2) eta L0.                                    (PVC3.2)

Trim both tube submeasures to mass m0/2 as in NDF5. Continue them for
h=kappa (rho r)^sigma while killing velocity outside B_(3rho r)(v),
where eta<rho. The actual finite reset construction NDF3 gives a common
terminal-velocity measure of mass at least theta_*>0. This uses no
regularity of ell, no endpoint density, and no local-diffusion Harnack
theorem. The common continuation changes the phase relative to its
central value xi h/v by at most

    xi m^(-2)(3rho r)h
             =3 m^(-2) kappa rho^(1+sigma).                (PVC3.3)

Choose rho, then eta, so that the sum of (PVC3.2) and (PVC3.3) is at
most epsilon<1/8. Choose r_0>0 so small that 2r_0 M L0<1/8. Finally
choose R larger than M^2+eta+3rho+1 and, if necessary, decrease r_0 so
that 2Rr_0<M-m. These choices ensure all retained tube and common-
continuation paths remain inside J.

Trimming by the Radon--Nikodym densities of the common velocity measure
gives two portions F_i with the same terminal-velocity marginal Theta,
of mass at least theta_*. Their central phases differ from opposite
phases by error_r. Consequently, for block length

    L r^sigma,    L=L0+kappa rho^sigma,

the full killed complex measure has total variation at most

    1-[2-2epsilon-|error_r|]Theta(R)
               <=1-delta_interior,                      (PVC3.4)

where delta_interior>0 is structural. This estimate is valid even
though the full killed measure has mass less than one; its unretained
positive mass is at most 1-2Theta(R).

## PVC4. Block iteration and density

Decrease kappa_0 in PVC2 if necessary so that h_0<=Lr^sigma. For every
v in J, either PVC2 or PVC3 therefore gives the same uniform block
contraction 1-delta, with delta=min(delta_boundary,delta_interior)>0,
whenever r<=r_0. The killed complex kernels compose, since both the
velocity law and the additive clock use a common Markov continuation.
Iterating complete blocks and bounding the remainder by one proves
(PVC1.2), with xi_0=r_0^(-1-sigma).

For fixed b-a>0, all powers of |xi| are integrable against the resulting
Fourier bound on {|xi|>=xi_0}; on the remaining compact frequency set
the characteristic function has magnitude at most one. Fourier inversion
therefore gives the stated C-infinity density, with every derivative
bounded uniformly over starting values and initial mixtures. This also
passes to weak limits of these killed clock distributions whenever the
law convergence identifying the killed measures is separately supplied.

## PVC5. Relation to autonomous original kinetic coefficients

Suppose in dimension one the original strong Markov kinetic law has

    dX_t=V_t dt,
    jump density k(X_t,V_(t-),w),

with no explicit physical-time dependence and the original stable bounds.
Start at a fixed spatial plane X=a with V in J, and stop at exit of V
from J. Since m<=V<=M before exit, X is strictly increasing and its
inverse physical time T_y is bi-Lipschitz. Set W_y=V_(T_y). The ordinary
time-change formula for compensators, or direct predictable substitution
dt=dy/W_y, gives the clock-time jump kernel

    ell(y,v,w)=k(y,v,w)/v.

It obeys (PVC1.1) with lambda_0=lambda/M and Lambda_0=Lambda/m. Also
T'_y=1/W_y almost everywhere. The velocity process W is Markov in the
spatial clock because the original coefficient has no physical-time
argument; conditioning on different initial physical times does not
change its future transition family. The time-changed process may have
state-dependent infinite activity even when the original realization
used an additive small-jump baseline. PVC only needs its actual Markov
property and the displayed full stable bounds, not a new interlacing
representation after time change.

Thus PVC1 applies to arrival physical times at a later spatial plane,
retaining only paths whose velocities have stayed inside J. For a
time-dependent original coefficient k(t,x,v,w), the transformed kernel
depends on the additive physical clock T_y, and the common continuation
used in PVC3 is no longer available.

## PVC6. Exact limits of this auxiliary result

The constants depend on the slab m,M and deteriorate as m decreases
to zero. No velocity-zero crossing estimate is proved. Galilean
rescaling of an autonomous coefficient generally introduces time
dependence: k(x0+r^(1+sigma)x+r^sigma t v0,v0+rv,w).
Consequently autonomy alone must not be declared a scaling-closed class
for the repository's sharp-failure compactness argument.

A proper-class Holder conclusion would additionally require a legal
entrance/exit and tagged-law limit construction for the spatial clock,
overlap of the two retained arrival-time densities, and control of the
near-zero-velocity regime with appropriate uniform constants. None of
these interface obligations is asserted here. This note supplies the
actual nonlinear-transport Fourier cancellation only.
