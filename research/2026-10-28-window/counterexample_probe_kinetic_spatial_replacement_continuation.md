# Conditional continuation: spatial terminal fields for additive kinetic laws

Date: 2026-10-28. Author: `/root/counterexample_probe`, with independent
geometric reconstruction communicated by `/root`.
Status at freeze: **CONDITIONAL / NOT A COMPLETED AUDITED THEOREM**.
The velocity-only AMV and AAP results remain complete and audited.
This note preserves the concrete calculation reached while testing
their full kinetic extension. It is not an unrestricted-target claim.

## KSP1. Candidate exact scope

Consider a real additive kinetic law

    dV_t=dL_t,       dX_t=V_t dt,

where L has deterministic measurable time-dependent, increment-even
Levy density k(t,w)|w|^(-d-sigma), lambda<=k<=Lambda. The initial phase
law is supported in one fixed compact set. Let g-i be smooth and
supported in another fixed compact phase set, with i constant, and let

    U(t,x,v)=E[g(X_T,V_T)|(X_t,V_t)=(x,v)].

The proposed analogue of AAP, on a fixed positive horizon T, is

    E int_0^T |(L_ref,t-L_k(t))U(t,X_t,V_t)|dt
      <=C_[T,compacts,p] [e+alpha^(-1/2)e^(1/p)H^(1-1/p)],

where e=E|g(X_T,V_T)-i| and H=[g]_(C^alpha), with 1<p<2 fixed.
At e=O(alpha), H=O(1), p=4/3 this would give O(alpha^(1/4)).
An arbitrary predictable even reference row bounded above by a stable
multiple may be treatable by the positive second-difference envelope;
a scalar reference is the minimal candidate. The actual coefficient
must remain deterministic and state-independent.

No periodic velocity identification is used here: the phase space is
R^(2d), and the transport shear is a genuine Lebesgue-measure-preserving
linear map. This avoids the invalid assumption that x'=v is a flow on
a torus obtained by independently identifying v modulo a lattice.

## KSP2. Exact shear and dyadic normalization

For remaining time s=T-t write

    A_s(x,v)=(x+s v,v).

The additive kinetic transition has the form

    P_(t,T)g=A_s^*(C_(t,T)g),

where C is convolution with the phase increment law and its Fourier
multiplier is

    exp[-int_0^s psi_(T-r)(eta+r xi)dr].

The choice r=T-u is the remaining time carried by the velocity jump
at physical time u; reversing the deterministic time labels does not
change the lower stable estimates. A current velocity increment w,
after pulling back the shear, acts in phase direction (s w,w):

    delta_v^2 A_s^*F=A_s^* delta_(s w,w)^2 F.          (KSP2.1)

Use a smooth anisotropic dyadic partition with normalized frequency
variables

    xi'=2^(-(1+sigma)j)xi,     eta'=2^(-j)eta,

supported in a fixed annulus c<=|xi'|+|eta'|<=C. The normalized time
is tau=s 2^(j sigma). The homogeneous physical dimension is
Q=d(2+sigma). Under this normalization, the current collision
direction becomes 2^j(tau w,w) in the normalized physical variables.

For tau<=1, no noise smoothing is needed to estimate one block. The
smooth enlarged block kernel has L1 norm O(1), and its second derivative
in direction (s w,w) has L1 norm at most
C 2^(2j)(1+tau)^2|w|^2. Convolving by the actual increment law is an
Lp contraction. Integrating the minimum of that bound and the L1 norm
against the stable measure gives an operator bound C 2^(j sigma).
Its integral over s<=2^(-j sigma) is uniformly bounded.

## KSP3. Long-time frequency-patch geometry

For tau>=1 put a=eta', b=tau xi' and D=(|a|^2+|b|^2)^(1/2).
On the fixed annulus D is bounded below by a positive constant and
above by C tau. Choose c_1=1/4, c_2=3/4. Elementary invertibility of
(a,b)->(a+c_1 b,a+c_2 b) gives

    max_l |a+c_l b| >= c D.                          (KSP3.1)

A smooth partition into two slightly enlarged patches can therefore
be made using the ratios |a+c_l b|^2/D^2. On patch l, choose one fixed
small fractional interval

    I_l'=[(c_l-epsilon)tau,(c_l+epsilon)tau]

with epsilon structural and sufficiently small. Then throughout that
interval

    |eta'+r'xi'|>=c' D.                              (KSP3.2)

Split off the common free lambda-stable channel ONLY on this physical
noise-time interval. For the present patch, this is an independent
additive channel; all other noise remains a probability convolution.
Different patches may use different channel splits because the argument
is an operator decomposition, not a proposed coupling sharing all those
splits at once.

The selected channel has Fourier exponent

    E_l(xi',eta')=lambda C_(d,sigma)
                        int_(I_l') |eta'+r'xi'|^sigma dr'.

By (KSP3.2), E_l>=c tau D^sigma>=c tau. On the patch, all frequency
derivatives of any fixed order are bounded by a polynomial in tau:
there is no zero of eta'+r'xi' there, and D is bounded below. The
partition derivatives also have at most polynomial growth in tau.
Multiplying by a fixed enlarged annular cutoff, the selected smooth
multiplier therefore has C^N bounds C_N poly(tau)exp(-c tau).

The intended kernel consequence is, after Fourier integration by parts
and anisotropic scaling,

    ||Q_(s,j,l)||_1<=C exp(-c' tau),
    ||(s grad_x+grad_v)^2 Q_(s,j,l)||_1
                  <=C 2^(2j)(1+tau)^2 exp(-c' tau).   (KSP3.3)

Here polynomial factors are absorbed into the weakened exponential.
The collision-envelope L1 norm would then be bounded by

    C 2^(j sigma)(1+tau)^sigma exp(-c' tau).           (KSP3.4)

The remaining probability convolution and transport shear are Lp
contractions/isometries. Summing the finite patches and integrating
in s would prove

    int_0^T ||collision-envelope(P_(t,T) Delta_j g)||_p dt
                                      <=C ||Delta_j g||_p.       (KSP3.5)

The algebra, normalization, nonvanishing patch geometry, and estimates
above were reconstructed by both this author and `/root`. A complete
frozen proof with every cutoff, finite-overlap convention and kernel
derivative bound has NOT yet undergone an independent full audit.

## KSP4. How the remaining interfaces would compose

If (KSP3.5) is established, the anisotropic smooth square-function
estimate and the same low-pass interpolation as AMV would give

    sum_j ||Delta_j(g-i)||_p
       <=C_p alpha^(-1/2) m^(1/p)H^(1-1/p),
    m=||g-i||_(L1(R^(2d))).

Euclidean C^alpha control supplies the required anisotropic approximation
bound at scales <=1: the x displacement is of order 2^(-(1+sigma)j)
and the v displacement of order 2^(-j). Low frequencies must be handled
separately on the noncompact space, using the compact support and m;
one must not use the torus inequality L1<=Lp on R^(2d).

For positive physical times, the common free kinetic stable factor has
a bounded continuous phase density. Its Fourier integrability follows
from norm equivalence in
int_0^s |eta+r xi|^sigma dr. Strict positivity can be obtained from
full support plus the two-half-interval convolution identity, as in
the previously audited focal restart argument. Uniform stable moments
of the independent remainder and compact initial support then suggest
a uniform lower bound for the actual terminal density on the fixed
terminal compact set. That lower bound would pay m<=C e.

The same free factor gives a uniform actual phase density upper bound
for t>=T/2. Holder against that probability density would transfer the
Lp block estimate to actual late-time expectation. For t<=T/2, Fourier
integrability of the stable lower exponent with the collision factor
|eta+s xi|^sigma gives a bounded kernel, hence an L1-to-Linfinity
estimate paying C m. This is the intended early/late split.

## KSP5. Exact pending obligations and next executable action

Before promotion to a theorem:

1. Write and independently audit the complete smooth two-patch
   construction, the selected-noise factorization with its time labels,
   and the L1 bounds (KSP3.3)--(KSP3.5), including the positive envelope
   needed for adaptive reference rows.
2. Prove the anisotropic upper square-function/tail estimate on the
   noncompact phase space, paying all low frequencies and support
   constants explicitly; do not import the probability-torus norm
   comparison from AMV.
3. Complete uniform actual terminal lower and late-time upper density
   estimates with compact initial and terminal sets, and the early-time
   collision-kernel bound, for deterministic measurable time-dependent
   actual kernels.
4. Reconstruct the actual conditional-expectation martingale and all
   conditioning scopes, then obtain a fresh full composition audit.

The next action is obligation 1; the dyadic patch calculation above is
already concrete enough to write without choosing a new proof method.
Even after all four obligations are paid, the theorem would still be
an additive deterministic-coefficient calibration with compact terminal
support. State-dependent actual kernels and the full ancient two-anchor
profile remain outside its proposed scope. No claim about those cases
is supported by the present note.
