# The absolute packet majorant is an actual positive-Fourier law

Date: 2026-11-01. Author/auditor: `/root/direct_route/audit_ock`.
Status: **PASS** for the reduction; exact truncated energy and peak
identities below. A compatible-word full upper bound remains open.

The pending upper-bound problem is spatial occupation with kinetic
transport and time integration retained. The phase-space energy identity
below is an obstruction diagnostic only; no full-phase L2 or affine
velocity-trace estimate is sought or asserted.

## PPM1. Actual-kernel reduction

Let the original coefficient satisfy the dense-packet assumptions

    k(t,z,w)=a0+integral exp(i(n.x+m.v)) Gamma_(t,w)(dn dm),
    ||Gamma_(t,w)||_TV<=epsilon<a0,

with the Hermitian frequency symmetry, evenness in w, and measurable
kernel convention of BCS/ODP. Its variation measure mu_(t,w)=|Gamma_(t,w)|
is nonnegative, even in w, and symmetric under (n,m)->(-n,-m). The last
assertion follows directly from Hermitian symmetry and invariance of
total variation under reflection and complex conjugation.

Define ONE coefficient

    k_*(t,z,w)=a0-integral cos(n.x+m.v) mu_(t,w)(dn dm). (PPM1)

Its Fourier perturbation is exactly -mu_(t,w), since the sine part of
the symmetric measure vanishes. In particular it has the same total
variation bound epsilon, is real and increment-even, and satisfies
a0-epsilon<=k_*<=a0+epsilon. The finite-band interlacing construction
and truncation passage in BCS3 apply, so it is an actual admissible
coefficient, not merely a formal frequency-space envelope.

Let A denote the positive integral operator obtained from T by replacing
Gamma by mu. Its norm on bounded Fourier functions is at most
q=epsilon/a0<1. Start the k_* law at the phase origin. Its free term

    F0^*(t,xi,eta)=exp[-a0 c_(d,sigma)
                              integral_0^t |eta+r xi|^sigma dr]

is nonnegative. The exact Fourier equation is f_*=F0^*+A f_*, so

    f_* = sum_(r>=0) A^r F0^* >=0.                   (PPM2)

The series converges uniformly, by the same hazard contraction as BCS2.
Because it is also the characteristic of the actual law, f_* is positive
definite as a function of the full phase frequency, in addition to being
pointwise real and nonnegative.

For ANY initial phase probability in the original coefficient, its free
characteristic has modulus at most F0^*. Each signed complex word is
bounded by the corresponding A word. Absolute convergence therefore gives

    |f(t,xi,eta)|<=f_*(t,xi,eta).                      (PPM3)

Consequently a uniform spatial Fourier L2 or H^beta occupation bound for
the actual k_* family would imply that bound for every original coefficient
and every initial probability in the Fourier-variation class. The same
positive coefficient controls all frequencies and times simultaneously.
No terminal-frequency-dependent coefficient is selected.

## PPM2. What positivity adds, and what it does not

The coefficient has its global phase minimum at the origin:

    k_*(t,z,w)-k_*(t,0,w)
       =integral [1-cos(n.x+m.v)]mu_(t,w)(dn dm)>=0.

This identifies a concrete subclass for the upper-bound problem. It does
not make individual A^r F0^* into probability characteristics. Indeed for
r>=1 they vanish at the zero full-phase frequency, while generally being
nonzero elsewhere; a positive-definite function with value zero at the
origin would vanish identically.

Pointwise nonnegativity AND positive definiteness alone do not imply
absolute continuity. An elementary example is obtained from the base-five
Cantor probability

    eta=Law(sum_(j>=1) E_j 5^(-j)),
    P(E_j=0)=P(E_j=1)=1/2,

and nu=eta*reflected_eta. Then nuhat=|etahat|^2>=0. Its support uses base-five
digits -1,0,1 and is covered by 3^N intervals of length C5^(-N); hence it
has Lebesgue measure zero. The measure nu is non-atomic and singular.
This is only a countertest to an abstract implication, not a realization
of PPM1's Duhamel equation.

## PPM3. An exact forward L2 identity exposes a positive origin potential

Work first with a finite mark band and smooth rapidly decreasing density
rho(x,v), so all terms below are separately justified. For the forward
collision operator L_*^*, changing variables in its incoming term gives

    integral rho L_*^*rho
      =-(1/2) integral k_*(x,v,w)
                         [rho(x,v+w)-rho(x,v)]^2 dx dv nu(dw)
         +(1/2) integral rho(x,v)^2 D_*(x,v)dx dv,      (PPM4)

where

    D_*(x,v)=integral [k_*(x,v-w,w)-k_*(x,v,w)]nu(dw).

The kinetic transport contributes zero to this spatially integrated L2
identity. Evenness in w and the positive Fourier measure give the explicit
potential

    D_*(x,v)=integral nu(dw) integral
                 [1-cos(m.w)]cos(n.x+m.v)mu_(t,w)(dn dm). (PPM5)

Thus D_* itself has a nonnegative Fourier measure, and

    D_*(0,0)=integral nu(dw) integral
                                    [1-cos(m.w)]mu_(t,w)(dn dm)>=0.

It is not controlled by the unweighted per-mark Fourier budget: the latter
allows arbitrary velocity frequencies m depending on w. The positive
potential term in PPM4 is the precise obstruction to importing the free
stable L2 energy identity unchanged. For a density whose Fourier transform
is nonnegative, the Fourier transform of rho^2 is also nonnegative, so the
potential form in PPM4 is nonnegative whenever these pairings are finite.
One still needs to compare it quantitatively with dissipation; it is not
an additional favorable negative term.

## PPM4. The forward peak at phase zero has no uniform free maximum principle

There is a direct admissible test. In one velocity dimension choose a
small fixed w0>0 and define

    k_delta(v,w)=a0-epsilon cos(v/w)
                       for delta<|w|<w0,
    k_delta(v,w)=a0 otherwise.

This is of the form PPM1, with positive variation atoms at velocity
frequencies +/-1/w. It is increment-even, real, and has the same fixed
ellipticity and per-mark variation bounds for every delta>0.

For a fixed positive even Gaussian test density rho(v), the exact adjoint
value at its peak is

    (L_delta^*rho)(0)
       =epsilon(1-cos 1)rho(0)
                          integral_(delta<|w|<w0) nu(dw)+O(1)
       = [2epsilon(1-cos 1)rho(0)/sigma]delta^(-sigma)+O(1),
                                                               (PPM6)

where the O(1) is uniform as delta decreases. Indeed the incoming
coefficient is a0-epsilon cos 1, while the outgoing coefficient is
a0-epsilon; the remaining density difference is O(w^2), integrable against
the stable measure because sigma<2. The baseline contribution is finite.

Thus even at the global density peak, the FORWARD adjoint derivative can
be positive and arbitrarily large with all structural parameters fixed.
The backward Markov maximum principle is unaffected. PPM6 does not prove
that an actual density becomes singular; it rules out a proposed uniform
forward peak estimate obtained simply by evaluating the free equation at
the origin.

## PPM5. Consequence for the summation task

The positive-majorant reduction is valid and may simplify a compatible-word
count, but it does not supply that count. The compatible negative-cosine
family in `direct_second_packet_sharpness_audit.md` already has the sign
in PPM1 and has nonnegative exact Neumann terms. Its subset construction
shows that genuine full-law Sobolev exponent loss must be permitted when
attempting an upper bound; the finite-order exponent cannot simply be
carried unchanged through the infinite sum.

A next upper estimate must retain which earlier frequency packets can be
reached from one already fixed later coefficient. The enlarged suprema in
FOP lose that compatibility and do not produce a valid factorial denominator.
Neither PPM3, the zero-phase identity, nor abstract Fourier positivity closes
this remaining step.
